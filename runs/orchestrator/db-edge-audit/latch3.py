"""Indicative structural check (not a validator result, not a simulation) of the full
proposed edit set: greatest fixed point of the activator-only OR network with EGF, NRG1
and ALK clamped OFF, treating reviewer-flagged permissive edges as not sufficient alone.
Usage: python3 -I latch3.py DISPOSITION_TSV
"""
import collections, csv, sys
keep, flip = {}, {}
for r in csv.DictReader(open(sys.argv[1]), delimiter="\t"):
    k = (r["source"], r["target"])
    if r["action"].startswith("set_effect"):
        keep[k] = r["action"].split(":")[1]; flip[k] = True
    elif r["action"] == "keep":
        keep[k] = r["effect"]
    elif r["action"].startswith("PENDING"):
        keep[k] = r["effect"]          # pending edges kept for the conservative case
PERMISSIVE = {("HRAS","SOS1"),("MTOR","AKT1"),("ERBB2","EGFR"),("JAK2","EGFR"),("PLCG1","SOS1"),("MYC","HSP90AA1")}
HSP90 = {k for k in keep if k[0] == "HSP90AA1"}
nodes = sorted({k[0] for k in keep} | {k[1] for k in keep})
def gfp(nonsuff, off=("EGF","NRG1","ALK")):
    act = collections.defaultdict(set)
    for (s, t), e in keep.items():
        if e == "stimulation" and (s, t) not in nonsuff: act[t].add(s)
    on = set(nodes) - set(off)
    while True:
        new = {n for n in on if act[n] & on}
        if new == on: return on
        on = new
for label, ns in [("all activators sufficient", set()), ("permissive + HSP90 client edges AND-gated", PERMISSIVE | HSP90)]:
    on = gfp(ns)
    print(f"{label}: kept edges={len(keep)}; self-sustaining with EGF/NRG1/ALK OFF = {len(on)} {sorted(on)}")
