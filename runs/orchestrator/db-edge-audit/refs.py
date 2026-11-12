"""Print literal triples with OmniPath-linked PMIDs (curated sources first, max 10) for named edges.
Usage: python3 -I refs.py SIF SRC:TGT [SRC:TGT ...]"""
import json, re, sys
CURATED = ("SIGNOR", "SignaLink", "SPIKE", "HPRD", "Reactome", "phosphoELM", "PhosphoSite", "KEGG", "ProtMapper", "InnateDB", "BioGRID", "IntAct")
sif, wanted = sys.argv[1], [tuple(a.split(":")) for a in sys.argv[2:]]
prov = None; edges = {}
for line in open(sif).read().splitlines():
    if line.startswith("# NeKo provenance:"):
        prov = json.loads(line[len("# NeKo provenance:"):])
    elif line.startswith("#") or not line.strip():
        continue
    else:
        s, e, t = line.split(); edges[(s, t)] = (e, prov); prov = None
for s, t in wanted:
    e, p = edges[(s, t)]
    refs = [r for r in (p["original"].get("references") or "").split(";") if r]
    pm = []
    for r in sorted(refs, key=lambda r: (not r.startswith(CURATED), r)):
        m = re.search(r"(\d+)$", r)
        if m and m.group(1) not in pm: pm.append(m.group(1))
    print(f'- ["{s}", "{e}", "{t}"] linked PMIDs ({len(pm)} unique; curated-source first, up to 10 shown): {", ".join(pm[:10]) or "none"}')
