"""Compose the per-edge disposition table from triage.tsv, reviewed reports and decisions d15/d16.
Read-only analysis; writes disposition.tsv and prints a structural summary.
Usage: python3 disposition.py <Network.sif>"""
import sys, collections, hashlib
SIF = sys.argv[1]; D = 'runs/orchestrator/edge-curation/'
R = 'evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/'
APPLY = {  # literature-derived signs, routine under d15/d16
 ('ALK','GRB2'):'stimulation', ('PIK3CA','AKT1'):'stimulation', ('AKT1','CDKN1B'):'inhibition', ('AKT1','MYC'):'stimulation',
 ('MAPK1','EGFR'):'inhibition', ('MAPK3','EGFR'):'inhibition', ('BRAF','RAF1'):'stimulation',
 ('AKT1','BAD'):'inhibition', ('BAD','BCL2'):'inhibition', ('BRAF','BAD'):'inhibition', ('RAF1','BAD'):'inhibition',
 ('MAPK1','BCL2'):'stimulation', ('MAPK3','BCL2'):'stimulation',
 ('HSP90AA1','AKT1'):'stimulation', ('HSP90AA1','ERBB2'):'stimulation', ('HSP90AA1','EGFR'):'stimulation',
 ('EGFR','JAK2'):'stimulation', ('ERBB2','STAT3'):'stimulation',
 # d17 (researcher, escalated core feedbacks)
 ('MAPK1','SOS1'):'inhibition', ('MAPK3','SOS1'):'inhibition', ('MAPK1','RAF1'):'inhibition', ('MAPK3','RAF1'):'inhibition',
 ('MAPK1','MAP2K1'):'inhibition', ('AKT1','RAF1'):'inhibition'}
REMOVE_REVIEWED = ['RAF1>BRAF','AKT1>BCL2','MCL1>BAD','MCL1>BCL2','RAF1>BCL2','ALK>HSP90AA1','EGF>EML4','STAT3>ALK',
 'AKT1>EGFR','AKT1>PLCG1','EGF>ERBB3','JAK2>MAPK1','JAK2>MAPK3','MAPK1>STAT3','MAPK3>STAT3','NRG1>EGFR','RAF1>MYC',
 'NEK7>EML4','NEK7>RPS6KB1']  # last two: d17
ESCALATE = {}  # all escalations resolved by d17
LIGAND_IN = ['GRB2>EGF','MAPK1>EGF','MAPK3>EGF','EGFR>EGF']  # signed, removed under d16(2)
edges = {}; ref = None
raw = open(SIF,'rb').read()
for l in raw.decode().splitlines():
    if l.startswith('# Reference PMID:'): ref = l.split(':',1)[1].strip()
    elif l.startswith('#') or not l.strip(): continue
    else: s,e,t = l.split('\t'); edges[(s,t)] = e
tri = {}
for l in open(D+'triage.tsv'):
    if l.startswith(('#','source')): continue
    f = l.split('\t'); tri[(f[0],f[2])] = f[3]
rows = []
def P(x): return tuple(x.split('>'))
for k,v in APPLY.items(): rows.append((k, edges[k], 'set_effect:'+v, 'literature-derived', R+f'{k[0]}__{k[1]}.md'))
for x in REMOVE_REVIEWED: rows.append((P(x), edges[P(x)], 'remove', 'reviewed-not-supported', R+f'{x.replace(">","__")}.md'))
for k,v in ESCALATE.items(): rows.append((k, edges[k], 'PENDING-RESEARCHER(proposed '+v+')', 'escalated', R+f'{k[0]}__{k[1]}.md'))
for x in LIGAND_IN: rows.append((P(x), edges[P(x)], 'remove', 'd16-ligand-regulation', '-'))
for k,c in tri.items():
    if c.startswith('REMOVE'): rows.append((k, edges[k], 'remove', 'd16-'+c, '-'))
keys = [r[0] for r in rows]; assert len(keys) == len(set(keys)), 'duplicate'
amb = {k for k,e in edges.items() if e in ('undefined','bimodal')}
assert amb <= set(keys), amb - set(keys)
with open(D+'disposition.tsv','w') as f:
    f.write(f'# base SIF sha256 {hashlib.sha256(raw).hexdigest()}\nsource\tdb_effect\ttarget\taction\tprovenance_or_reason\tevidence\n')
    for (s,t),e,a,p,ev in sorted(rows, key=lambda r:(r[2],r[0])): f.write(f'{s}\t{e}\t{t}\t{a}\t{p}\t{ev}\n')
c = collections.Counter(r[2].split(':')[0].split('(')[0] for r in rows); print(c)
# resulting network (escalated kept as proposed for the structural check)
new = {k:e for k,e in edges.items()}
for k,e,a,p,ev in rows:
    if a == 'remove': del new[k]
    elif a.startswith('set_effect'): new[k] = a.split(':')[1]
    else: new[k] = a.split('proposed ')[1].rstrip(')')
print('edges', len(edges), '->', len(new), Counter := collections.Counter(new.values()))
nodes = {n for k in edges for n in k}; live = {n for k in new for n in k}
print('nodes lost (isolated):', sorted(nodes - live))
ind = collections.Counter(t for s,t in new); outd = collections.Counter(s for s,t in new)
print('no inputs:', sorted(n for n in live if ind[n]==0)); print('no outputs:', sorted(n for n in live if outd[n]==0))
for n in ['ALK','EML4','EGF','NRG1','HSP90AA1']: print(n, 'in:', sorted((s,e) for (s,t),e in new.items() if t==n))
