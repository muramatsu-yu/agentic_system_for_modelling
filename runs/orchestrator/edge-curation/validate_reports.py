"""Validate edge-report footers for the edge-curation queue and print a summary table.
Usage: python3 validate_reports.py <triage.tsv> <reports_dir>"""
import sys, re, hashlib, pathlib
sys.path.insert(0, 'scripts')
import evidence_contract as ec
tri, d = sys.argv[1], pathlib.Path(sys.argv[2])
S = '025c0396-58db-4c89-9821-144a5b7d5880'
rows = [l.rstrip('\n').split('\t') for l in open(tri) if not l.startswith(('#', 'source'))]
targets = [(r[0], r[2], r[3]) for r in rows if r[3].startswith(('REVIEW', 'APPLY'))]
targets += [('STAT3', 'ALK', 'REVIEW-D-hsp90-fusion')]
for s, t, cat in targets:
    p = d / f'{s}__{t}.md'
    if not p.exists():
        print(f'{s}->{t}\t{cat}\tMISSING'); continue
    c = p.read_text()
    try:
        f = ec.validate_footer(c, s, t, S); ok = 'ok'
    except Exception as e:
        f = ec.parse_footer(c); ok = f'INVALID:{e}'
    m = re.search(r'Proposed sign for the model:\**\s*([^\n.;]*)', c)
    dm = re.search(r'Directness:\**\s*([^\n]*)', c)
    print(f"{s}->{t}\t{cat}\t{ok}\t{f['verdict']}\t{f['interaction_type']}\t{f['confidence']}\tproposed={m.group(1).strip() if m else '?'}\tdirect={(dm.group(1).strip()[:60]) if dm else '?'}\t{hashlib.sha256(c.encode()).hexdigest()[:12]}")
