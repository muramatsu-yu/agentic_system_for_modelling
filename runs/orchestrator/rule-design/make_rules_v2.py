"""Revised PROPOSED rule set (v2) — proposal only; not a MaBoSS model, not a simulation.

Round-4 researcher decisions applied:
  * PTEN removed as an explicit node (no declared perturbation needs it); the hard
    PTEN -| PIK3CA / PTEN -| AKT1 negations go with it. AKT1 still switches OFF when
    upstream PI3K signalling is lost, via AKT1 = PIK3CA & HSP90AA1.
  * MAP2K1 -| SOS1 removed (no reference; duplicates MAP2K1 -> MAPK1 -| SOS1).
  * Edges that no rule can use are removed from the topology too, so the retained
    network matches the mechanisms the rules actually use.
  * MYC -> HSP90AA1 retained on its own evidence, with a MYC-independent basal term.
PIP3 was considered and is unnecessary once PTEN is gone: it would be a pass-through.
"""
import json, collections

kept = [tuple(e) for e in json.load(open("target-edges.json"))]
NECESSARY  = {("HSP90AA1", t) for _, t, _ in kept if t in {"EML4","AKT1","EGFR","ERBB2","RAF1"}}
AMPLIFYING = {("HRAS","SOS1"),("PLCG1","SOS1"),("MTOR","AKT1"),("ERBB2","EGFR"),("JAK2","EGFR")}
ATTENUATING= {("GRB2","STAT3"),("CCND1","STAT3"),("MAPK1","JAK2"),("MAPK3","JAK2")}
UNREFERENCED_DUP = {("MAP2K1","SOS1")}
DROP_NODES = {"PTEN"}
# CASP3 -| AKT1 is under review; screened both ways via the flag below.
def build(casp3_inhibits_akt1=False, hsp90_basal=True, drop=()):
    rm = AMPLIFYING | ATTENUATING | UNREFERENCED_DUP | set(drop)
    act, inh = collections.defaultdict(list), collections.defaultdict(list)
    edges = []
    for s, t, e in kept:
        if s in DROP_NODES or t in DROP_NODES: continue
        if (s, t) in rm: continue
        if (s, t) == ("CASP3", "AKT1") and not casp3_inhibits_akt1: continue
        edges.append((s, t, e)); (act if e == "stimulation" else inh)[t].append(s)
    nodes = sorted({e[0] for e in edges} | {e[1] for e in edges})
    rules = {}
    for n in nodes:
        a, i = sorted(act[n]), sorted(inh[n])
        if n == "NEK9": rules[n] = "EML4 & EML4_V3_MT_association"; continue
        if n == "HSP90AA1" and hsp90_basal and a:
            rules[n] = "HSP90AA1 | " + " | ".join(a); continue      # basal, MYC-independent
        if not a and not i: rules[n] = n; continue
        suff = [x for x in a if (x, n) not in NECESSARY]
        need = [x for x in a if (x, n) in NECESSARY]
        parts = []
        if suff: parts.append(("(" + " | ".join(suff) + ")") if len(suff) > 1 else suff[0])
        parts += need
        body = " & ".join(parts)
        if i:
            neg = ("!(" + " | ".join(i) + ")") if len(i) > 1 else f"!{i[0]}"
            body = f"{body} & {neg}" if body else neg
        rules[n] = body
    return rules, nodes, edges
if __name__ == "__main__":
    r, n, e = build()
    print(f"# {len(n)} nodes, {len(e)} edges\n")
    for x in n: print(f"{x} = {r[x]}")
