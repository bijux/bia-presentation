"""Check presentation sources, PDFs and archived evidence without network access."""
from pathlib import Path
from build_support import validate_receipt
import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
NAMESPACE = {"h": "http://www.w3.org/1999/xhtml"}
EXPECTED_ROOT = {"shared", "bia-astro", "bia-ro-crate-validator", "bia-astro.pdf", "bia-ro-crate-validator.pdf"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def command(*args):
    return subprocess.check_output(args, text=True)


def verify(deck):
    directory = ROOT / deck
    receipt = validate_receipt(ROOT, directory / "verification/build-receipt.json")
    if receipt["output"]["file"] != f"{deck}.pdf":
        raise ValueError("Wrong output identity in build receipt")
    build = directory / "artifacts/build"
    pdf = ROOT / f"{deck}.pdf"
    inventory = json.loads((directory / "pull-requests/inventory.json").read_text())
    expected_pages = inventory.get("slide_count", inventory.get("pages"))
    log = (build / f"{deck}.log").read_text()
    warnings = re.findall(r".*(?:Overfull|Underfull|Missing character|Warning).*", log)
    assert not warnings, (deck, warnings)
    bounds = build / "text-bounds.html"
    subprocess.run(["pdftotext", "-bbox", str(pdf), str(bounds)], check=True)
    subprocess.run(["pdftotext", "-layout", str(pdf), str(build / "slide-text.txt")], check=True)
    pages = ET.parse(bounds).getroot().findall(".//h:page", NAMESPACE)
    assert len(pages) == expected_pages, (deck, len(pages))
    for number, page in enumerate(pages, 1):
        width, height = (float(page.attrib[key]) for key in ("width", "height"))
        for word in page.findall("h:word", NAMESPACE):
            x0, y0, x1, y1 = (float(word.attrib[key]) for key in ("xMin", "yMin", "xMax", "yMax"))
            assert min(x0, y0) >= 0 and x1 <= width + .1 and y1 <= height + .1, (deck, number, word.text)
            assert number == 1 or not (y0 < 231 and y1 > 232), (deck, number, "footer overlap", word.text)
    fonts = command("pdffonts", str(pdf))
    (build / "fonts.txt").write_text(fonts)
    assert all("yes yes yes" in line for line in fonts.splitlines()[2:] if line.strip())
    assert "FiraSans-Regular" in fonts and "SourceSansPro-Regular" in fonts
    urls = command("pdfinfo", "-url", str(pdf))
    (build / "pdf-links.txt").write_text(urls)
    page_links = {}
    for line in urls.splitlines():
        match = re.search(r"^\s*(\d+)\s+Annotation\s+https://github.com/BioImage-Archive/[^/]+/pull/(\d+)", line)
        if match:
            page_links.setdefault(int(match[1]), set()).add(int(match[2]))
    source_files = {"shared/style.tex": digest(ROOT / "shared/style.tex")}
    for source in directory.rglob("*.tex"):
        if "artifacts" in source.relative_to(directory).parts or "history" in source.relative_to(directory).parts:
            continue
        source_files[str(source.relative_to(ROOT))] = digest(source)
    for row in inventory["contributions"]:
        assert 1 <= len(row["slides"]) <= 5
        for page in row["slides"]:
            assert row["number"] in page_links.get(page, set()), (deck, row["number"], page)
        record = json.loads((ROOT / row["research"]).read_text())
        assert record["metadata"]["number"] == row["number"]
        assert (ROOT / row["source_file"]).is_file()
    screenshots = directory / "verification/screenshots.json"
    if screenshots.exists():
        for image in json.loads(screenshots.read_text()):
            assert digest(ROOT / image["file"]) == image["sha256"], image["file"]
    if deck == "bia-astro":
        roster = json.loads((directory / "verification/merged-prs-refresh.json").read_text())
        assert {item["number"] for item in roster} == {item["number"] for item in inventory["contributions"]}
    report = {
        "pdf": pdf.name,
        "sha256": digest(pdf),
        "pages": len(pages),
        "source_files": source_files,
        "layout_warnings": warnings,
        "all_fonts_embedded_with_unicode_mappings": True,
        "all_text_within_page": True,
        "body_text_clear_of_footer": True,
        "pr_links_match_inventory": True,
        "screenshot_hashes_verified": screenshots.exists(),
        "scope": "Presentation output and retained source evidence; no new application tests or live-site claim.",
    }
    (directory / "verification/checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"{deck}: {len(pages)} pages; layout, fonts, links and source evidence verified.")


def verify_history():
    registered = []
    for deck in ("bia-astro", "bia-ro-crate-validator"):
        inventory = json.loads((ROOT / deck / "pull-requests/inventory.json").read_text())
        expected = {row["number"] for row in inventory["contributions"] if row["presentation_role"] == "primary"}
        ledger = json.loads((ROOT / deck / "history/presentation-commits.json").read_text())
        assert {row["pr"] for row in ledger["primary_presentations"]} == expected
        for row in ledger["primary_presentations"]:
            commit = row["presentation_commit"]
            body = command("git", "-C", str(ROOT), "show", "-s", "--format=%B", commit)
            assert f"Upstream-PR: {row['upstream_pr']}" in body
            assert f"Upstream-Head: {row['upstream_head']}" in body
            source = f"{deck}/pull-requests/pr-{row['pr']}/slides.tex"
            subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"{commit}:{source}"], check=True)
            earlier = subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"{commit}^:{source}"], capture_output=True)
            assert earlier.returncode != 0, (deck, row["pr"], "not the first presentation commit")
            registered.append(row)
        for row in ledger["related_material"]:
            owner = next(item for item in ledger["primary_presentations"] if item["pr"] == row["included_with"])
            assert row["presentation_commit"] == owner["presentation_commit"]
            assert any(item["number"] == row["pr"] and item["presentation_role"] == "related" for item in inventory["contributions"])
    assert len(registered) == len({row["presentation_commit"] for row in registered})
    print(f"History: {len(registered)} distinct first-addition commits match the PR inventories.")


if __name__ == "__main__":
    visible = {path.name for path in ROOT.iterdir() if not path.name.startswith(".")}
    assert visible == EXPECTED_ROOT, visible
    for name in ("bia-astro", "bia-ro-crate-validator"):
        verify(name)
    import sys
    if "--history" in sys.argv[1:]:
        verify_history()
