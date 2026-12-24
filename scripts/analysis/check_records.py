"""Offline consistency checks for the 2026-12-24 snapshot and repository links."""
import csv
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data/2026-12-24'


def table(name):
    with (DATA / (name + '.csv')).open() as f:
        rows = list(csv.DictReader(f))
    result = {r['id']: r for r in rows}
    assert len(result) == len(rows), name
    return result


def main():
    entries = json.loads((DATA / 'runs.json').read_text())
    runs = {r['id']: r for r in entries}
    raw, edits, derived = map(table, ['raw', 'edits', 'derived'])
    assert len(entries) == len(runs) == len(raw) == 18 and raw.keys() == runs.keys()
    assert edits.keys() == derived.keys() and len(edits) == 67
    for r in [*raw.values(), *derived.values()]:
        assert re.fullmatch('[0-9a-f]{64}', r['sha256'])
    for key, r in runs.items():
        p = r['request']
        assert p['caption']['description'].strip()
        assert int(raw[key]['frames']) == round(48000*p['seconds'])
        assert r['method'] == ('extend_audio' if r['parent'] else 'generate_audio')
        if r['parent']:
            assert r['parent'] == 'T0' and 'source_state' not in p
        last = 0
        for s in p.get('sections', []):
            assert last <= s['start'] < s['end'] <= p['seconds']
            last = s['end']
    for k, e in edits.items():
        assert e['frames'] == derived[k]['frames']
        assert 0 <= int(e['start_frame']) <= int(raw[e['source']]['frames']) - int(e['frames'])
    for name in ['period', 'tones']:
        for k, row in table(name).items():
            assert raw[k]['sha256'] == row['sha256']
    for a, b in [('T1','T7'), ('T6','T8')]:
        assert runs[a]['request'] == runs[b]['request']
    for f in ROOT.rglob('*.md'):
        for href in re.findall(r'\]\(([^)]+)\)', f.read_text()):
            if '://' not in href:
                assert (f.parent / href.split('#')[0]).exists(), (f, href)
    print('OK: 18 requests, 67 edits, analysis IDs, controls and local links')


if __name__ == '__main__':
    main()
