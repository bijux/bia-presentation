"""Verify published PDFs against successful-build receipts and slide/evidence maps.

No build logs or Git repository are required for normal source-export checks.
Use --history separately in a checkout containing the original Git history.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys

from build_support import ROOT, DECKS, VerificationError, atomic_json, digest, inspect_pdf, require, run_output, validate_receipt


def verify(deck, root=ROOT):
    directory = root / deck
    receipt_path = directory / 'verification/build-receipt.json'
    receipt = validate_receipt(root, receipt_path)
    require(receipt['deck'] == deck, f'Wrong deck identity in {receipt_path}')
    required = [root / 'shared/style.tex', directory / 'source/deck.tex', directory / 'source/preamble.tex', directory / 'verification/slide-map.json', directory / 'pull-requests/inventory.json']
    if deck == 'bia-astro':
        required.extend(directory / 'verification' / name for name in ('screenshots.json', 'merged-prs-refresh.json'))
    for file in required:
        require(file.is_file(), f'Missing required file: {file.relative_to(root)}')
    require(receipt['output']['file'] == f'{deck}.pdf' and receipt['source'] == f'{deck}/source/deck.tex', 'Unexpected receipt entry/output identity')
    pdf = root / receipt['output']['file']
    work = directory / 'artifacts/verification'
    inspection, text = inspect_pdf(pdf, work)
    require(any('FiraSans-Regular' in name for name in inspection['fonts']), f'{deck}: expected regular Fira Sans headings are absent')
    text_pages = text.split('\f')
    if text_pages and not text_pages[-1].strip():
        text_pages.pop()
    slide_map = json.loads((directory / 'verification/slide-map.json').read_text())
    slides = slide_map['slides'] if isinstance(slide_map, dict) else slide_map
    require(len(slides) == inspection['pages'], f'{deck}: slide-map has {len(slides)} pages, PDF has {inspection["pages"]}. Update the map or rebuild.')
    ids = [row['id'] for row in slides]
    require(len(ids) == len(set(ids)), f'{deck}: duplicate stable slide IDs')
    require(sum(row['role'] == 'main' for row in slides) == slide_map['main_count'], f'{deck}: main-slide count differs from its map')
    inventory = json.loads((directory / 'pull-requests/inventory.json').read_text())
    require(inventory['pages'] == len(slides), f'{deck}: inventory page count differs from slide map')
    require(inventory['summary_page'] == next(i for i, row in enumerate(slides, 1) if row['id'] == 'summary'), f'{deck}: inventory summary page is stale')
    reference_count = sum(row['role'] == 'appendix' for row in slides)
    require(reference_count == slide_map['backup_count'], f'{deck}: reference count differs from slide map')
    reference_number = 0
    for number, row in enumerate(slides, 1):
        if row['role'] == 'appendix':
            reference_number += 1
            counter = re.search(r'Appendix\s+(\d+)\s*/\s*(\d+)', text_pages[number - 1])
            require(counter is not None and tuple(map(int, counter.groups())) == (reference_number, reference_count), f'{deck} page {number}: reference counter is wrong')
    inventory_numbers = {row['number'] for row in inventory['contributions']}
    mapped = {int(pr) for row in slides for pr in row.get('prs', [])}
    require(mapped == inventory_numbers, f'{deck}: PR coverage differs from inventory; missing={sorted(inventory_numbers-mapped)}, unexpected={sorted(mapped-inventory_numbers)}')
    urls = run_output('pdfinfo', '-url', str(pdf))
    (work / 'pdf-links.txt').write_text(urls)
    page_links = {}
    for line in urls.splitlines():
        match = re.search(r'^\s*(\d+)\s+Annotation\s+https://github.com/BioImage-Archive/[^/]+/pull/(\d+)', line)
        if match:
            page_links.setdefault(int(match[1]), set()).add(int(match[2]))
    destinations = run_output('pdfinfo', '-dests', str(pdf))
    anchors = {}
    for line in destinations.splitlines():
        match = re.match(r'\s*(\d+)\s+\[[^]]*\]\s+"([^"]+)"', line)
        if match:
            anchors[match.group(2)] = int(match.group(1))
    for number, row in enumerate(slides, 1):
        require(anchors.get(row['id']) == number, f"{deck}: anchor {row['id']} is not on page {number}")
        for pr in row.get('prs', []):
            require(int(pr) in page_links.get(number, set()), f"{deck} page {number}: mapped PR #{pr} has no source link")
    for row in inventory['contributions']:
        expected_pages = [i for i, slide in enumerate(slides, 1) if row['number'] in slide.get('prs', [])]
        require(row['slides'] == expected_pages, f'{deck}: inventory pages are stale for PR #{row["number"]}')
        for key, role in (('main_slides', 'main'), ('reference_slides', 'appendix')):
            expected_ids = [slide['id'] for slide in slides if slide['role'] == role and row['number'] in slide.get('prs', [])]
            require(row[key] == expected_ids, f'{deck}: inventory {key} are stale for PR #{row["number"]}')
        research = root / row['research']
        record = json.loads(research.read_text())
        require(record['metadata']['number'] == row['number'], f'PR number mismatch in {research}')
        require((root / row['source_file']).is_file(), f'Missing retained PR source: {row["source_file"]}')
    screenshot_file = directory / 'verification/screenshots.json'
    if screenshot_file.exists():
        for image in json.loads(screenshot_file.read_text()):
            require(digest(root / image['file']) == image['sha256'], f'Retained screenshot has changed: {image["file"]}')
    if deck == 'bia-astro':
        roster = json.loads((directory / 'verification/merged-prs-refresh.json').read_text())
        require({item['number'] for item in roster} == inventory_numbers, 'Astro source roster differs from inventory')
    examples = directory / 'verification/context-examples.json'
    if examples.is_file():
        for name, expected in json.loads(examples.read_text())['inputs'].items():
            require(digest(root / name) == expected, f'Teaching example differs from its saved check: {name}')
    report = {
        'checked_at_utc': datetime.now(timezone.utc).isoformat(),
        'pdf': pdf.name, 'sha256': digest(pdf), 'build_receipt_sha256': digest(receipt_path),
        'slide_map_sha256': digest(directory / 'verification/slide-map.json'),
        'source_and_output_match_successful_build': True,
        'included_local_inputs_checked': len(receipt['inputs']),
        'slides': [{'page': i, **row} for i, row in enumerate(slides, 1)],
        'reference_counters_match_slide_map': True, 'inventory_page_references_match_slide_map': True,
        'pr_links_match_slide_map': True, 'complete_pr_coverage': sorted(mapped),
        'retained_screenshot_hashes_verified': screenshot_file.exists(),
        **inspection,
        'scope': 'Current presentation PDF and included source/assets; retained source evidence. No new upstream application tests, current merge-state check or live-site certification.',
    }
    atomic_json(directory / 'verification/checks.json', report)
    print(f'{deck}: {inspection["pages"]} pages; current inputs, embedded fonts, stable IDs, source links and PR coverage verified.')
    return report


def verify_history(root=ROOT):
    require((root / '.git').exists(), '--history requires the original Git checkout. Omit it for a source-only ZIP export.')
    registered = []
    for deck in DECKS:
        inventory = json.loads((root / deck / 'pull-requests/inventory.json').read_text())
        expected = {row['number'] for row in inventory['contributions'] if row['presentation_role'] == 'primary'}
        ledger = json.loads((root / deck / 'history/presentation-commits.json').read_text())
        require({row['pr'] for row in ledger['primary_presentations']} == expected, f'{deck}: first-addition ledger differs from PR inventory')
        for row in ledger['primary_presentations']:
            commit = row['presentation_commit']
            body = run_output('git', 'show', '-s', '--format=%B', commit, cwd=root)
            require(f"Upstream-PR: {row['upstream_pr']}" in body and f"Upstream-Head: {row['upstream_head']}" in body, f'Missing source trailers at historical commit {commit}')
            source = f"{deck}/pull-requests/pr-{row['pr']}/slides.tex"
            subprocess.run(['git', '-C', str(root), 'cat-file', '-e', f'{commit}:{source}'], check=True)
            earlier = subprocess.run(['git', '-C', str(root), 'cat-file', '-e', f'{commit}^:{source}'], capture_output=True)
            require(earlier.returncode != 0, f'{commit} is not the first addition of {source}')
            registered.append(row)
        for row in ledger['related_material']:
            owner = next(item for item in ledger['primary_presentations'] if item['pr'] == row['included_with'])
            require(row['presentation_commit'] == owner['presentation_commit'], f'{deck}: related work ledger mismatch')
            require(any(item['number'] == row['pr'] and item['presentation_role'] == 'related' for item in inventory['contributions']), f'{deck}: related work attribution mismatch')
    require(len(registered) == len({row['presentation_commit'] for row in registered}), 'First-addition commits are not distinct')
    print(f'History: {len(registered)} distinct first-addition commits match retained PR inventories.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('deck', choices=DECKS, nargs='?')
    parser.add_argument('--deck', choices=DECKS, dest='named_deck')
    parser.add_argument('--history', action='store_true')
    args = parser.parse_args()
    require(not (args.deck and args.named_deck and args.deck != args.named_deck), 'Choose one deck selector')
    visible = {p.name for p in ROOT.iterdir() if not p.name.startswith('.')}
    require(visible == {'shared', *DECKS, *(name + '.pdf' for name in DECKS)}, 'Root layout must retain the three requested directories and two PDFs')
    chosen = args.deck or args.named_deck
    for name in (chosen,) if chosen else DECKS:
        verify(name)
    if args.history:
        verify_history()


if __name__ == '__main__':
    try:
        main()
    except (VerificationError, subprocess.CalledProcessError, OSError, ValueError, KeyError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        raise SystemExit(1)
