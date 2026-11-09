"""Compile one PR's presentation pages without changing the assembled PDFs."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def preview(deck, number):
    unit = ROOT / deck / "pull-requests" / f"pr-{number}"
    preamble = ROOT / deck / "source/preamble.tex"
    source = unit / "slides.tex"
    if not source.exists() or not preamble.exists():
        raise ValueError(f"No presentation source for {deck} PR #{number}")
    record = json.loads((unit / "source.json").read_text())
    assert record["metadata"]["number"] == number
    output = ROOT / deck / "artifacts/pr-previews" / f"pr-{number}"
    output.mkdir(parents=True, exist_ok=True)
    harness = output / "presentation.tex"
    harness.write_text(
        "\\input{" + str(preamble.relative_to(ROOT)) + "}\n"
        "\\begin{document}\n"
        "\\input{" + str(source.relative_to(ROOT)) + "}\n"
        "\\end{document}\n"
    )
    with (output / "build.log").open("w") as log:
        subprocess.run(
            ["latexmk", "-xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
             f"-outdir={output}", str(harness)], cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, check=True,
        )
    warnings = re.findall(r".*(?:Overfull|Underfull|Missing character|Warning).*", (output / "presentation.log").read_text())
    assert not warnings, (deck, number, warnings)
    info = subprocess.check_output(["pdfinfo", str(output / "presentation.pdf")], text=True)
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.MULTILINE).group(1))
    assert 1 <= pages <= 5
    receipt = {
        "deck": deck, "pr": number, "pages": pages,
        "inputs": {str(p.relative_to(ROOT)): sha256(p) for p in [source, preamble, ROOT / "shared/style.tex"]},
        "pdf_sha256": sha256(output / "presentation.pdf"), "layout_warnings": warnings,
    }
    (output / "checks.json").write_text(json.dumps(receipt, indent=2) + "\n")
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck", choices=["bia-astro", "bia-ro-crate-validator"])
    parser.add_argument("pr", type=int)
    options = parser.parse_args()
    result = preview(options.deck, options.pr)
    print(f"{result['deck']} PR #{result['pr']}: {result['pages']} pages checked.")
