"""Derive a PROPOSED Boolean rule set from the approved topology (proposal screening only;
not a MaBoSS model, not a simulation, not a validator result).

Edge classes, each from a dedicated review verdict:
  NECESSARY  -> AND conjunct (true cofactor; absence switches the target off)
  AMPLIFYING -> contributes nothing representable in Boolean; dropped from the rule
  ATTENUATING-> inhibitor that dampens but cannot switch off; dropped from the rule
  otherwise  -> sufficient activator (OR) or hard inhibitor (NOT)
"""
import json, collections
kept = [tuple(e) for e in json.load(open("target-edges.json"))]
NECESSARY = {("HSP90AA1", t) for _, t, _ in kept if t in {"EML4","AKT1","EGFR","ERBB2","RAF1"}}
AMPLIFYING = {("HRAS","SOS1"),("PLCG1","SOS1"),("MTOR","AKT1"),("ERBB2","EGFR"),("JAK2","EGFR"),("MYC","HSP90AA1")}
ATTENUATING = {("GRB2","STAT3"),("CCND1","STAT3"),("MAPK1","JAK2"),("MAPK3","JAK2")}
DROPPED = AMPLIFYING | ATTENUATING
act, inh = collections.defaultdict(list), collections.defaultdict(list)
for s, t, e in kept:
    if (s, t) in DROPPED: continue
    (act if e == "stimulation" else inh)[t].append(s)
nodes = sorted({e[0] for e in kept} | {e[1] for e in kept})
rules = {}
for n in nodes:
    a, i = sorted(act[n]), sorted(inh[n])
    if n == "NEK9":
        rules[n] = "EML4 & EML4_V3_MT_association"; continue
    if not a and not i:
        rules[n] = n; continue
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
if __name__ == "__main__":
    for n in nodes: print(f"{n} = {rules[n]}")
