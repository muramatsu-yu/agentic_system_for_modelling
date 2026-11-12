"""Validate footers of audit/manual-node reports and extract proposed sign, directness, Boolean role.
Usage: python3 -I validate_audit.py SUB:SRC:TGT ..."""
import sys, re, hashlib, pathlib
sys.path.insert(0, 'scripts')
import evidence_contract as ec
S = '025c0396-58db-4c89-9821-144a5b7d5880'
base = pathlib.Path('evidence/reports') / S
for a in sys.argv[1:]:
    sub, s, t = a.split(':')
    p = base / sub / f'{s}__{t}.md'
    if not p.exists(): print(f'{s}->{t}\tMISSING'); continue
    c = p.read_text()
    try: f = ec.validate_footer(c, s, t, S); ok = 'ok'
    except Exception as e: f = ec.parse_footer(c); ok = f'INVALID:{e}'
    g = lambda k: (re.search(k + r':\**\s*([^\n]*)', c) or [None, '?'])[1].strip()[:90]
    print(f"{s}->{t}\t{ok}\t{f['verdict']}\t{f['confidence']}\tsign={g('Proposed sign for the model')}\trole={g('Boolean role')}\t{hashlib.sha256(c.encode()).hexdigest()[:12]}")
