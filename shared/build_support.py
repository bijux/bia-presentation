"""Build a PDF and bind it to the exact local inputs of that successful build."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
DECKS = ("bia-astro", "bia-ro-crate-validator")
FONTS = ("SourceSansPro-Regular.otf", "SourceSansPro-Semibold.otf", "SourceSansPro-RegularIt.otf", "SourceSansPro-SemiboldIt.otf", "FiraSans-Regular.otf", "FiraMono-Regular.otf", "FiraMono-Medium.otf")
INPUT_EXTENSIONS = {".tex", ".sty", ".cls", ".png", ".jpg", ".jpeg", ".pdf", ".svg", ".eps", ".ttf", ".otf"}
NAMESPACE = {"h": "http://www.w3.org/1999/xhtml"}


class VerificationError(RuntimeError):
    """A concrete build or verification condition did not hold."""


def require(condition, message):
    # Unlike assert, these checks remain active with python -O.
    if not condition:
        raise VerificationError(message)


def digest(path):
    require(path.is_file(), f"Missing required file: {path}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_output(*args, cwd=None):
    return subprocess.check_output(args, cwd=cwd, text=True, stderr=subprocess.STDOUT)


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(value, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def preflight(root):
    missing = [name for name in ("xelatex", "latexmk", "pdfinfo", "pdftotext", "pdffonts") if shutil.which(name) is None]
    require(not missing, "Missing commands: " + ", ".join(missing) + ". See shared/README.md for setup.")
    manifest = json.loads((root / "shared/fonts/manifest.json").read_text())
    declared = {row["file"]: row["sha256"] for row in manifest["files"]}
    require(set(declared) == set(FONTS), "Font manifest and declared families differ.")
    for name in FONTS:
        require((root / "shared/fonts" / name).is_file(), f"Missing bundled font shared/fonts/{name}. Restore the supplied fonts; see shared/fonts/README.md.")
        require(digest(root / "shared/fonts" / name) == declared[name], f"Bundled font bytes changed: {name}")
    if shutil.which("kpsewhich"):
        for name in ("beamer.cls", "fontspec.sty", "tikz.sty", "tcolorbox.sty", "fancyvrb.sty", "booktabs.sty"):
            result = subprocess.run(["kpsewhich", name], capture_output=True, text=True)
            require(result.returncode == 0 and bool(result.stdout.strip()), f"Missing TeX package {name}. See shared/README.md for setup.")


def candidate_snapshot(root, deck, source):
    """Snapshot possible local inputs before compiling; retain actual .fls inputs later."""
    candidates = {source.resolve()}
    for base in (root / "shared", root / deck):
        for path in base.rglob("*"):
            if path.is_file() and path.suffix.lower() in INPUT_EXTENSIONS:
                if not {"artifacts", "__pycache__"}.intersection(path.relative_to(root).parts):
                    candidates.add(path.resolve())
    candidates.add((root / "shared/fonts/manifest.json").resolve())
    return {str(path.relative_to(root)): digest(path) for path in candidates}


def recorder_inputs(root, recorder, source):
    require(recorder.is_file(), f"Compiler did not produce dependency recorder: {recorder}")
    found = set()
    for line in recorder.read_text(errors="replace").splitlines():
        if not line.startswith("INPUT "):
            continue
        path = Path(line[6:].strip().strip('"'))
        path = (root / path).resolve() if not path.is_absolute() else path.resolve()
        try:
            relative = path.relative_to(root)
        except ValueError:
            continue  # Standard TeX installation dependencies; toolchain is documented.
        if path == source.resolve() or (path.is_file() and path.suffix.lower() in INPUT_EXTENSIONS and ".git" not in relative.parts):
            require(path == source.resolve() or "artifacts" not in relative.parts,
                    f"Rendering input is in ignored artifacts: {relative}. Move reusable source/assets outside the build cache before compiling.")
            found.add(str(relative))
    require(str(source.resolve().relative_to(root)) in found, "Dependency recorder does not contain the requested source document.")
    return sorted(found)


def inspect_pdf(pdf, workdir):
    """Check page bounds and embedded fonts, not visual comprehension or overlap."""
    workdir.mkdir(parents=True, exist_ok=True)
    bounds = workdir / "text-bounds.html"
    subprocess.run(["pdftotext", "-bbox", str(pdf), str(bounds)], check=True)
    subprocess.run(["pdftotext", "-layout", str(pdf), str(workdir / "slide-text.txt")], check=True)
    pages = ET.parse(bounds).getroot().findall(".//h:page", NAMESPACE)
    require(bool(pages), f"No pages found in {pdf}")
    for number, page in enumerate(pages, 1):
        width, height = (float(page.attrib[key]) for key in ("width", "height"))
        for word in page.findall("h:word", NAMESPACE):
            x0, y0, x1, y1 = (float(word.attrib[key]) for key in ("xMin", "yMin", "xMax", "yMax"))
            require(min(x0, y0) >= -.15 and x1 <= width + .15 and y1 <= height + .15, f"Text outside page {number}: {word.text!r}")
    fonts = run_output("pdffonts", str(pdf))
    (workdir / "fonts.txt").write_text(fonts)
    entries = []
    for line in fonts.splitlines()[2:]:
        if not line.strip():
            continue
        match = re.search(r"\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", line)
        require(match is not None, f"Could not inspect font embedding: {line}")
        require(match.group(1) == "yes" and match.group(3) == "yes", f"Font is not embedded with Unicode mapping: {line}")
        entries.append(line.split()[0])
    require(any("SourceSansPro" in name for name in entries), f"Expected bundled Source Sans Pro font is absent from {pdf.name}")
    text = (workdir / "slide-text.txt").read_text()
    return {"pages": len(pages), "fonts": entries, "all_text_within_page": True,
            "all_fonts_embedded_with_unicode_mappings": True,
            "visual_review_required": "Text bounds do not certify screenshot legibility, shape overlap, footer/body separation or comprehension."}, text


def atomic_bytes(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, staged = tempfile.mkstemp(prefix="." + path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(value)
        os.replace(staged, path)
    finally:
        if os.path.exists(staged):
            os.unlink(staged)


def publish_pair(output, receipt, built, record):
    """Restore the last successful pair if publication raises an exception."""
    previous_pdf = output.read_bytes() if output.exists() else None
    previous_receipt = receipt.read_bytes() if receipt.exists() else None
    try:
        atomic_bytes(output, built.read_bytes())
        atomic_json(receipt, record)
    except BaseException:
        for path, previous in ((output, previous_pdf), (receipt, previous_receipt)):
            if previous is None:
                path.unlink(missing_ok=True)
            else:
                atomic_bytes(path, previous)
        raise


def compile_document(root, deck, source, output, receipt, build_dir):
    root, source = root.resolve(), source.resolve()
    preflight(root)
    require(source.is_file(), f"Missing source: {source}")
    build_dir.mkdir(parents=True, exist_ok=True)
    before = candidate_snapshot(root, deck, source)
    command = ["latexmk", "-xelatex", "-g", "-recorder", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
               f"-jobname={output.stem}", f"-outdir={build_dir.relative_to(root)}", str(source.relative_to(root))]
    log_file = build_dir / "build.log"
    with log_file.open("w") as log:
        result = subprocess.run(command, cwd=root, stdout=log, stderr=subprocess.STDOUT)
    require(result.returncode == 0, f"Build failed for {deck}. See {log_file}. The previous published PDF/receipt was not replaced.")
    built = build_dir / output.name
    log_text = (build_dir / f"{output.stem}.log").read_text(errors="replace")
    warnings = re.findall(r".*(?:Overfull|Underfull|Missing character|Warning).*", log_text)
    errors = [line for line in warnings if re.search(r"Overfull|Missing character|Font shape.*undefined", line)]
    require(not errors, f"Layout/font errors in {deck}: " + " | ".join(errors) + f". See {log_file}.")
    # XeTeX's native font loader does not reliably emit font binaries in .fls.
    # The style explicitly declares this fixed local family set, so bind it too.
    dependencies = sorted(set(recorder_inputs(root, build_dir / f"{output.stem}.fls", source)) |
                          {f"shared/fonts/{name}" for name in FONTS} | {"shared/fonts/manifest.json"})
    inputs = {}
    for name in dependencies:
        require(name in before, f"Rendering input appeared during the build: {name}. Rebuild after editing stops.")
        current = digest(root / name)
        require(current == before[name], f"Rendering input changed during the build: {name}. Rebuild after editing stops.")
        inputs[name] = current
    inspection, _ = inspect_pdf(built, build_dir)
    try:
        revision = run_output("git", "rev-parse", "HEAD", cwd=root).strip() if (root / ".git").exists() else None
    except (subprocess.CalledProcessError, FileNotFoundError):
        revision = None
    record = {
        "schema_version": 1, "deck": deck, "built_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_revision_if_available": revision,
        "identity_basis": "Exact input hashes; Git revision alone does not identify an edited working tree.",
        "source": str(source.relative_to(root)),
        "output": {"file": str(output.relative_to(root)), "sha256": digest(built)},
        "inputs": inputs, "command": command,
        "input_discovery": "Compiler .fls for local source/assets plus the explicitly declared bundled font family files (native XeTeX font loads are not reliably listed in .fls).",
        "tool_versions": {name: run_output(name, "--version").splitlines()[0] for name in ("xelatex", "latexmk")},
        "layout_warnings": warnings, "inspection": inspection,
    }
    publish_pair(output, receipt, built, record)
    return record


def validate_receipt(root, receipt_path):
    require(receipt_path.is_file(), f"Missing build receipt: {receipt_path}. Build the deck first.")
    record = json.loads(receipt_path.read_text())
    require(record.get("schema_version") == 1 and bool(record.get("inputs")), f"Unsupported or empty build receipt: {receipt_path}")
    require(all(f"shared/fonts/{name}" in record['inputs'] for name in FONTS), "Build receipt does not bind the bundled fonts. Rebuild the deck.")
    require(record.get("source") in record["inputs"], "Receipt omits its source entry point.")
    for name, expected in record["inputs"].items():
        path = (root / name).resolve()
        require(path.is_relative_to(root.resolve()), f"Receipt input escapes the repository: {name}")
        require(path.is_file(), f"Stale output: required input is missing: {name}. Rebuild after restoring it.")
        require(digest(path) == expected, f"Stale output: rendering input changed: {name}. Rebuild the deck.")
    output = (root / record["output"]["file"]).resolve()
    require(output.is_relative_to(root.resolve()), "Receipt output escapes the repository.")
    require(output.is_file() and digest(output) == record["output"]["sha256"], f"Stale output: PDF differs from its successful build receipt: {output.name}. Rebuild the deck.")
    return record


def build_deck(root, deck):
    return compile_document(root, deck, root / deck / "source/deck.tex", root / f"{deck}.pdf",
                            root / deck / "verification/build-receipt.json", root / deck / "artifacts/build")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck", choices=("all",) + DECKS, nargs="?", default="all")
    args = parser.parse_args()
    try:
        for deck in DECKS if args.deck == "all" else (args.deck,):
            record = build_deck(ROOT, deck)
            print(f"Built {record['output']['file']}: {record['inspection']['pages']} pages, {len(record['inputs'])} local rendering inputs recorded.")
    except (VerificationError, subprocess.CalledProcessError, OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
