"""Indicative structural check (not a validator result): greatest fixed point of the
activator-only OR network with named inputs clamped OFF, i.e. the set of nodes that
positive cycles alone could keep ON. Upper bound; ignores inhibitors and actual rules.
Usage: python3 -I latch.py SIF TRIAGE_TSV"""
import collections, csv, sys
rows = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
tri = {(r["source"], r["target"]): r["category"] for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
nodes = sorted({r[0] for r in rows} | {r[2] for r in rows})
REV_E = {("SOS1","GRB2"),("GRB2","EGFR"),("MAP2K1","RAF1"),("MAPK3","MAP2K1"),("PLCG1","EGFR"),("PLCG1","SOS1"),("JAK2","EGFR"),
         ("MAPK1","GRB2"),("MAPK3","GRB2"),("PIK3CA","HRAS"),("RPS6KB1","PIK3CA"),("AKT1","HSP90AA1"),("STAT3","HSP90AA1"),("MYC","HSP90AA1")}
def gfp(drop, permissive=(), off=("EGF","NRG1","ALK")):
    act = collections.defaultdict(set)
    for s, e, t in rows:
        if e == "stimulation" and (s, t) not in drop and s not in permissive: act[t].add(s)
    on = set(nodes) - set(off)
    while True:
        new = {n for n in on if act[n] & on}
        if new == on: return on, act
        on = new
def reach(act, src):
    succ = collections.defaultdict(set)
    for t, ss in act.items():
        for s in ss: succ[s].add(t)
    seen, todo = {src}, [src]
    while todo:
        for n in succ[todo.pop()]:
            if n not in seen: seen.add(n); todo.append(n)
    return seen
shortcut = {k for k, c in tri.items() if c == "shortcut"}
flag = {k for k, c in tri.items() if c == "flag-reverse-or-implausible"}
scen = [("S0 current candidate", set(), ()),
        ("S1 HSP90 client edges permissive", set(), ("HSP90AA1",)),
        ("S2 S1 + drop shortcuts + flags", shortcut | flag, ("HSP90AA1",)),
        ("S3 S2 + drop review E/F reverse suspects", shortcut | flag | REV_E, ("HSP90AA1",)),
        ("S4 S3 + RAS->SOS1, mTOR->AKT1, EGFR<->ERBB2 not sufficient alone", shortcut | flag | REV_E | {("HRAS","SOS1"),("MTOR","AKT1"),("EGFR","ERBB2"),("ERBB2","EGFR")}, ("HSP90AA1",))]
for name, drop, perm in scen:
    on, act = gfp(drop, perm)
    r = reach(act, "ALK")
    print(f"{name}: edges_kept={sum(1 for s,e,t in rows if (s,t) not in drop)}; self-sustaining with EGF/NRG1/ALK OFF = {len(on)} {sorted(on)}; ALK reaches MAPK1={'MAPK1' in r} AKT1={'AKT1' in r} STAT3={'STAT3' in r}")
