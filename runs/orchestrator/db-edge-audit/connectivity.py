"""Connectivity consequences of the proposed edit set (structural check, not a validator result).
Reports orphaned nodes and weak-component count after removals/flips.
Usage: python3 -I connectivity.py SIF TRIAGE_TSV
"""
import collections, csv, sys
rows = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
tri = {(r["source"], r["target"]): r["category"] for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}

REMOVE_EF = {("SOS1","GRB2"),("GRB2","EGFR"),("MAP2K1","RAF1"),("PLCG1","EGFR"),("MAPK1","GRB2"),("MAPK3","GRB2"),
    ("PIK3CA","HRAS"),("AKT1","CASP3"),("AKT1","HSP90AA1"),("STAT3","HSP90AA1"),("CDKN1B","HSP90AA1"),
    ("AKT1","PTEN"),("AKT1","MAPK1"),("RPS6KB1","MTOR"),("PTEN","KIF11"),("ERBB2","AKT1")}
REMOVE_G2 = {("MAPK1","MAPK3"),("MYC","MAPK1"),("MYC","STAT3")}          # G2 verdicts
UNREF_FLAG = {k for k, c in tri.items() if c == "flag-reverse-or-implausible"}
# researcher authorized removal of the 18 unreferenced flags only
nref = {(r["source"], r["target"]): int(r["n_refs"]) for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
UNREF18 = {k for k in UNREF_FLAG if nref[k] == 0}
SHORTCUT = {k for k, c in tri.items() if c == "shortcut"}
EXCEPTIONS = {("PIK3CA","RPS6KB1"),("AKT1","RPS6KB1"),("MAP2K1","STAT3"),("PIK3CA","MTOR")}  # batch H pending
drop = REMOVE_EF | REMOVE_G2 | UNREF18 | (SHORTCUT - EXCEPTIONS)

kept = [(s, e, t) for s, e, t in rows if (s, t) not in drop]
nodes = sorted({r[0] for r in rows} | {r[2] for r in rows})
ind = collections.Counter(t for _, _, t in kept)
outd = collections.Counter(s for s, _, _ in kept)
print(f"edges {len(rows)} -> {len(kept)} (dropped {len(drop & {(s,t) for s,_,t in rows})})")
print("no incoming:", [n for n in nodes if ind[n] == 0])
print("no outgoing:", [n for n in nodes if outd[n] == 0])
print("isolated   :", [n for n in nodes if ind[n] == 0 and outd[n] == 0])
adj = collections.defaultdict(set)
for s, _, t in kept: adj[s].add(t); adj[t].add(s)
seen, comps = set(), 0
for n in nodes:
    if n in seen: continue
    comps += 1; stack = [n]; seen.add(n)
    while stack:
        for m in adj[stack.pop()]:
            if m not in seen: seen.add(m); stack.append(m)
print("weak components:", comps)
