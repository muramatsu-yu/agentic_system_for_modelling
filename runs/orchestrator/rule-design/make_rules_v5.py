"""FINAL PROPOSED rule set (v5) — proposal only; not a MaBoSS model, not a simulation.
Every removal below traces to a dedicated evidence report or an explicit researcher decision.
"""
import json, collections
kept = [tuple(e) for e in json.load(open("target-edges-v5.json"))]

# --- removals beyond the 119 + BCL2->MYC already approved (decision 22) -------------
ALREADY_REMOVED_IN_V4 = {("MYC","HSP90AA1"),("RPS6KB1","PIK3CA")}  # researcher 2026-11-13
EXECUTION_PHASE = {("CASP3","AKT1"),("CASP3","BAD"),("CASP3","BCL2"),("CASP3","MCL1")}  # context-dependent, execution-phase-only
CONTRADICTED    = {("CASP3","BCL2L11"),("MYC","BCL2")}                                   # wrong sign / reverse direction
UNREF_DUPLICATE = {("MAP2K1","SOS1")}                                                    # no reference; duplicates MAP2K1->MAPK1-|SOS1
AMPLIFYING      = {("HRAS","SOS1"),("PLCG1","SOS1"),("MTOR","AKT1"),("ERBB2","EGFR"),("JAK2","EGFR")}
ATTENUATING     = {("GRB2","STAT3"),("CCND1","STAT3"),("MAPK1","JAK2"),("MAPK3","JAK2")}
DROP_NODES      = {"PTEN"}                                                               # researcher: no PTEN node
NEW_REMOVALS = EXECUTION_PHASE | CONTRADICTED | UNREF_DUPLICATE | AMPLIFYING | ATTENUATING
NECESSARY = {("HSP90AA1", t) for _, t, _ in kept if t in {"EML4","AKT1","EGFR","ERBB2","RAF1"}}

def build():
    act, inh, edges = collections.defaultdict(list), collections.defaultdict(list), []
    for s, t, e in kept:
        if s in DROP_NODES or t in DROP_NODES or (s, t) in NEW_REMOVALS: continue
        edges.append((s, t, e)); (act if e == "stimulation" else inh)[t].append(s)
    nodes = sorted({e[0] for e in edges} | {e[1] for e in edges})
    rules = {}
    for n in nodes:
        a, i = sorted(act[n]), sorted(inh[n])
        if n == "NEK9": rules[n] = "EML4 & EML4_V3_MT_association"; continue
        if n == "HSP90AA1": rules[n] = "HSP90AA1 | " + " | ".join(a) if a else n; continue  # basal + MYC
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
    print(f"# FINAL PROPOSED rules v5: {len(n)} nodes, {len(e)} edges\n")
    for x in n: print(f"{x} = {r[x]}")

