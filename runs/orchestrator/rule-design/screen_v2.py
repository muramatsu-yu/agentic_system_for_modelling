"""Screening of the v2 PROPOSED rules (proposal screening only; not a MaBoSS simulation,
not a validator result). Synchronous iteration from an all-OFF non-input start."""
import re, importlib.util, sys
spec=importlib.util.spec_from_file_location("m2","make_rules_v2.py"); m2=importlib.util.module_from_spec(spec); spec.loader.exec_module(m2)
WATCH=["ALK","EML4","HSP90AA1","GRB2","SOS1","KRAS","RAF1","MAP2K1","MAPK1","MAPK3","PIK3CA","AKT1","MTOR","RPS6KB1",
       "STAT3","MYC","CCND1","CDKN1B","BCL2","MCL1","BCL2L11","BAD","CASP3","NEK9","MT_stabilization"]
def run(rules,nodes,clamp,steps=120):
    st={n:0 for n in nodes}
    for n in ("HSP90AA1",):                      # basal chaperone present at t0
        if n in st and n not in clamp: st[n]=1
    st.update(clamp); seen={}; hist=[]
    for k in range(steps):
        key=tuple(st[n] for n in nodes)
        if key in seen: return hist[seen[key]:]
        seen[key]=k; hist.append(dict(st))
        new={}
        for n in nodes:
            if n in clamp: new[n]=clamp[n]; continue
            e=re.sub(r"\b([A-Za-z_][A-Za-z0-9_]*)\b", lambda m:str(bool(st[m.group(1)])), rules[n])
            new[n]=int(eval(e.replace("!"," not ").replace("&"," and ").replace("|"," or ")))
        st=new
    return hist[-1:]
def show(tag,rules,nodes,clamp):
    cyc=run(rules,nodes,clamp)
    on=[n for n in WATCH if n in nodes and all(h[n] for h in cyc)]
    off=[n for n in WATCH if n in nodes and not any(h[n] for h in cyc)]
    osc=[n for n in WATCH if n in nodes and n not in on and n not in off]
    print(f"\n{tag}  [{'fixed point' if len(cyc)==1 else f'cycle {len(cyc)}'}]")
    print("   ON :", " ".join(on) or "(none)")
    print("   osc:", " ".join(osc) or "(none)")
    print("   OFF:", " ".join(off) or "(none)")
for casp in (False, True):
    for basal in (True, False):
        rules,nodes,edges=m2.build(casp3_inhibits_akt1=casp, hsp90_basal=basal)
        print("\n"+"="*78)
        print(f"CASP3-|AKT1 {'KEPT' if casp else 'REMOVED'} | HSP90AA1 {'basal + MYC' if basal else 'MYC-driven only'} | {len(nodes)} nodes {len(edges)} edges")
        base={"EML4_V3_MT_association":0,"EGF":0,"NRG1":0}
        show("untreated baseline",rules,nodes,base)
        show("ALK TKI (ALK OFF)",rules,nodes,{**base,"ALK":0})
        show("ALK TKI + EGF",rules,nodes,{**base,"EGF":1,"ALK":0})
