"""Read-only triage of sign-ambiguous edges in the max_len=1 base SIF (session 025c0396).
Usage: python3 triage.py <Network.sif> > triage.tsv. Category assignment is the
orchestrator's explicit list below; this script only joins it to SIF metadata."""
import sys, hashlib
CAT = {}
def put(cat, edges):
    for e in edges.split(','):
        s, t = e.strip().split('>'); CAT[(s, t)] = cat
put('APPLY-REVIEWED', 'ALK>GRB2,PIK3CA>AKT1,AKT1>CDKN1B,AKT1>MYC')
put('REVIEW-A-mapk-feedback', 'MAPK1>RAF1,MAPK3>RAF1,MAPK1>MAP2K1,MAPK1>SOS1,MAPK3>SOS1,MAPK1>EGFR,MAPK3>EGFR,AKT1>RAF1,BRAF>RAF1,RAF1>BRAF')
put('REVIEW-B-apoptosis', 'AKT1>BAD,AKT1>BCL2,RAF1>BAD,BRAF>BAD,BAD>BCL2,MCL1>BAD,MCL1>BCL2,MAPK1>BCL2,MAPK3>BCL2,RAF1>BCL2')
put('REVIEW-C-stat3-receptor', 'MAPK1>STAT3,MAPK3>STAT3,ERBB2>STAT3,EGFR>JAK2,JAK2>MAPK1,JAK2>MAPK3,AKT1>EGFR,AKT1>PLCG1,EGF>ERBB3,NRG1>EGFR,RAF1>MYC')
put('REVIEW-D-hsp90-fusion', 'HSP90AA1>AKT1,HSP90AA1>EGFR,HSP90AA1>ERBB2,ALK>HSP90AA1,NEK7>EML4,EGF>EML4,NEK7>RPS6KB1')
put('REMOVE-R-reverse-binding-duplicate', 'BRAF>HRAS,RAF1>HRAS,RAF1>KRAS,RAF1>NRAS,MAP2K1>BRAF,ERBB2>EGF,ERBB2>NRG1,ERBB3>NRG1,STAT3>JAK2,STAT3>EGFR,NEK7>NEK9,RPS6KB1>MAPK1,MAPK3>MAPK1,RAF1>HSP90AA1,BAD>AKT1,MAP2K1>EGFR')
put('REMOVE-B-reverse-of-reviewed-pair', 'EGFR>HSP90AA1,ERBB2>HSP90AA1,ERBB3>EGF,EGFR>NRG1')
put('REMOVE-U-unreferenced', 'JAK2>BRAF,MAPK1>ERBB2,MTOR>MYC')
put('REMOVE-T-sparse-textmined-shortcut', 'CCND1>AKT1,EGF>AKT1,EGF>BAD,EGF>RAF1,EGFR>BCL2,EGFR>CDKN1B,EGFR>MCL1,ERBB3>MYC,GRB2>RAF1,HRAS>MAPK3,HRAS>STAT3,KRAS>MYC,KRAS>RPS6KB1,KRAS>STAT3,NRAS>RPS6KB1,MAP2K1>JAK2,MAPK1>AKT1,MTOR>MAPK1,MTOR>PTEN,MYC>AKT1,NRG1>AKT1,NRG1>MYC,PLCG1>STAT3,PTEN>BAD,BRAF>EGFR,MAP2K1>HRAS,MAP2K1>MYC,MAPK1>HSP90AA1,MAPK3>ERBB2,MTOR>CDKN1B')
path = sys.argv[1]
data = open(path, 'rb').read()
print('# source', path, 'sha256', hashlib.sha256(data).hexdigest())
edges = {}; ref = None
for l in data.decode().splitlines():
    if l.startswith('# Reference PMID:'): ref = l.split(':', 1)[1].strip()
    elif l.startswith('#') or not l.strip(): continue
    else:
        s, e, t = l.split('\t'); edges[(s, t)] = (e, ref)
amb = {k: v for k, v in edges.items() if v[0] in ('undefined', 'bimodal')}
missing = set(amb) - set(CAT); extra = set(CAT) - set(amb)
assert not missing and not extra, (missing, extra)
print('source\teffect\ttarget\tcategory\treverse_edge\tn_pmids\tsources\treferences')
for (s, t), (e, r) in sorted(amb.items(), key=lambda kv: (CAT[kv[0]], kv[0])):
    refs = [] if r in (None, 'nan') else r.split('; ')
    src = sorted({x.split(':')[0] for x in refs}); pm = sorted({x.split(':')[1] for x in refs})
    rev = edges.get((t, s), ('-',))[0]
    print(f'{s}\t{e}\t{t}\t{CAT[(s, t)]}\t{rev}\t{len(pm)}\t{",".join(src)}\t{",".join(pm)}')
