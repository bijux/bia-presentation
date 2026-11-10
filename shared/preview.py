"""Build retained PR reference slides without changing either assembled PDF."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

from build_support import ROOT, DECKS, VerificationError, compile_document, require, validate_receipt


def preview(deck, number):
    unit = ROOT / deck / 'pull-requests' / f'pr-{number}'
    preamble = ROOT / deck / 'source/preamble.tex'
    source = unit / 'slides.tex'
    require(source.is_file() and preamble.is_file(), f'No retained slide source for {deck} PR #{number}')
    record = json.loads((unit / 'source.json').read_text())
    require(record['metadata']['number'] == number, 'PR source identity mismatch')
    output_dir = ROOT / deck / 'artifacts/pr-previews' / f'pr-{number}'
    output_dir.mkdir(parents=True, exist_ok=True)
    harness = output_dir / 'presentation.tex'
    compatibility = r'''
\providecommand{\PR}[3]{\sectionmeta{#2 / PR #1}{Merged · #3}{Muted}{\prlink{#1}\enspace / BIA-astro}}
\providecommand{\merged}[3]{\sectionmeta{#2 / PR #1}{Merged · #3}{Muted}{\prlink{#1}\enspace / BIA RO-Crate validator}}
\providecommand{\reviewcontext}{\sectionmeta{Preserving meaning / PR 20}{Open · in review}{Amber}{\prlink{20}\enspace / context changes only}}
'''
    harness.write_text('\\input{' + str(preamble.relative_to(ROOT)) + '}\n' + compatibility + '\\begin{document}\n\\input{' + str(source.relative_to(ROOT)) + '}\n\\end{document}\n')
    receipt_path = output_dir / 'build-receipt.json'
    receipt = compile_document(ROOT, deck, harness, output_dir / 'presentation.pdf', receipt_path, output_dir / 'build')
    validate_receipt(ROOT, receipt_path)
    print(f'{deck} PR #{number}: {receipt["inspection"]["pages"]} retained reference pages; all included source/assets recorded. {output_dir / "presentation.pdf"}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('deck', choices=DECKS)
    parser.add_argument('pr', type=int)
    args = parser.parse_args()
    try:
        preview(args.deck, args.pr)
    except (VerificationError, subprocess.CalledProcessError, OSError, ValueError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        raise SystemExit(1)
