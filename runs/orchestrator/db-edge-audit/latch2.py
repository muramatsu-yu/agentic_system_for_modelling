"""Indicative structural check of the evidence-based audit proposal (not a validator result).
Activator-only OR network; inputs EGF/NRG1/ALK clamped OFF; 'permissive' edges are not
counted as sufficient activators. Usage: python3 -I latch2.py SIF TRIAGE_TSV"""
import collections, csv, sys
rows = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
tri = {(r["source"], r["target"]): r["category"] for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
REMOVE = {("SOS1","GRB2"),("GRB2","EGFR"),("MAP2K1","RAF1"),("PLCG1","EGFR"),("MAPK1","GRB2"),("MAPK3","GRB2"),
          ("PIK3CA","HRAS"),("AKT1","CASP3"),("AKT1","HSP90AA1"),("STAT3","HSP90AA1"),("CDKN1B","HSP90AA1"),
          ("AKT1","PTEN"),("AKT1","MAPK1"),("RPS6KB1","MTOR"),("PTEN","KIF11"),("ERBB2","AKT1")}
FLIP_TO_INH = {("MAPK3","MAP2K1"),("RPS6KB1","PIK3CA"),("MAPK1","CDKN1B")}
PERMISSIVE = {("HRAS","SOS1"),("MTOR","AKT1"),("ERBB2","EGFR"),("JAK2","EGFR"),("PLCG1","SOS1"),("MYC","HSP90AA1")}
HSP90_CLIENT = {(s, t) for s, e, t in rows if s == "HSP90AA1"}
nodes = sorted({r[0] for r in rows} | {r[2] for r in rows})
def gfp(drop, nonsuff, off=("EGF","NRG1","ALK")):
    act = collections.defaultdict(set)
    for s, e, t in rows:
        if e == "stimulation" and (s, t) not in drop and (s, t) not in nonsuff and (s, t) not in FLIP_TO_INH: act[t].add(s)
    on = set(nodes) - set(off)
    while True:
        new = {n for n in on if act[n] & on}
        if new == on: return on
        on = new
sc = {k for k, c in tri.items() if c == "shortcut"}
fl = {k for k, c in tri.items() if c == "flag-reverse-or-implausible"}
for name, drop, ns in [("P1 evidence edits only, all activators sufficient", REMOVE, set()),
                       ("P2 P1 + reviewer 'permissive' edges + HSP90 client edges not sufficient", REMOVE, PERMISSIVE | HSP90_CLIENT),
                       ("P3 P2 + shortcut and flag removal", REMOVE | sc | fl, PERMISSIVE | HSP90_CLIENT)]:
    on = gfp(drop, ns)
    print(f"{name}: edges={sum(1 for s,e,t in rows if (s,t) not in drop)}; self-sustaining with EGF/NRG1/ALK OFF = {len(on)} {sorted(on)}")
on = gfp(REMOVE | fl, PERMISSIVE | HSP90_CLIENT)
print(f"P2b P2 + flag removal only (shortcuts kept): edges={sum(1 for s,e,t in rows if (s,t) not in REMOVE|fl)}; self-sustaining = {len(on)} {sorted(on)}")
flz = {k for k in fl if k in {(r[0],r[2]) for r in rows}}
