"""Screening check of the PROPOSED rule set (not a MaBoSS simulation, not a validator result).
Synchronous iteration from an all-OFF non-input start, inputs clamped per condition.
Reports the settled state or the oscillating set."""
import re, importlib.util, sys
spec = importlib.util.spec_from_file_location("mr", "make_rules.py")
mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
rules, nodes = mr.rules, mr.nodes

def run(clamp, steps=60):
    st = {n: 0 for n in nodes}; st.update(clamp)
    seen = {}
    for k in range(steps):
        key = tuple(st[n] for n in nodes)
        if key in seen: return st, seen[key], k      # cycle from seen[key] to k
        seen[key] = k
        new = {}
        for n in nodes:
            if n in clamp: new[n] = clamp[n]; continue
            expr = rules[n]
            e = re.sub(r"\b([A-Za-z_][A-Za-z0-9_]*)\b", lambda m: str(bool(st[m.group(1)])), expr)
            new[n] = int(eval(e.replace("!", " not ").replace("&", " and ").replace("|", " or ")))
        st = new
    return st, None, steps

ON = {"HSP90AA1": 1, "PTEN": 1, "EML4_V3_MT_association": 0}
conds = {
 "baseline untreated (EGF=0,NRG1=0)":        {**ON, "EGF": 0, "NRG1": 0},
 "ALK TKI (ALK clamped OFF)":                {**ON, "EGF": 0, "NRG1": 0, "ALK": 0},
 "ALK TKI + EGF":                            {**ON, "EGF": 1, "NRG1": 0, "ALK": 0},
 "ALK TKI + NRG1":                           {**ON, "EGF": 0, "NRG1": 1, "ALK": 0},
 "HSP90 inhibition (HSP90AA1 OFF)":          {**ON, "HSP90AA1": 0, "EGF": 0, "NRG1": 0},
 "V3 sibling (EML4_V3_MT_association ON)":   {**ON, "EML4_V3_MT_association": 1, "EGF": 0, "NRG1": 0},
}
watch = ["ALK","EML4","GRB2","SOS1","KRAS","RAF1","MAP2K1","MAPK1","MAPK3","PIK3CA","AKT1","MTOR","STAT3",
         "MYC","CCND1","CDKN1B","BCL2","BCL2L11","CASP3","NEK9","NEK7","KIF11","MT_stabilization"]
for name, c in conds.items():
    st, start, end = run(c)
    tag = "fixed point" if start is not None and end - start == 1 else (f"cycle length {end-start}" if start is not None else "not settled")
    print(f"\n{name}: {tag}")
    print("   ON:", " ".join(n for n in watch if st[n]) or "(none)")
    print("  OFF:", " ".join(n for n in watch if not st[n]) or "(none)")
