"""Behavioural screening of the FINAL PROPOSED rules (v3).
Proposal screening only: synchronous iteration, not a MaBoSS simulation, not a validator
result. No output here may enter VALIDATION_PLAN."""
import re, importlib.util
spec=importlib.util.spec_from_file_location("m3","make_rules_v3.py"); m3=importlib.util.module_from_spec(spec); spec.loader.exec_module(m3)
rules,nodes,edges=m3.build()
WATCH=["ALK","EML4","HSP90AA1","GRB2","SOS1","KRAS","RAF1","MAP2K1","MAPK1","MAPK3","PIK3CA","AKT1","MTOR","RPS6KB1",
       "STAT3","MYC","CCND1","CDKN1B","BCL2","MCL1","BCL2L11","BAD","CASP3","NEK9","NEK7","KIF11","MT_stabilization"]
def run(clamp,steps=200):
    st={n:0 for n in nodes}; st["HSP90AA1"]=1; st.update(clamp); seen={}; hist=[]
    for k in range(steps):
        key=tuple(st[n] for n in nodes)
        if key in seen: return hist[seen[key]:]
        seen[key]=k; hist.append(dict(st)); new={}
        for n in nodes:
            if n in clamp: new[n]=clamp[n]; continue
            e=re.sub(r"\b([A-Za-z_][A-Za-z0-9_]*)\b", lambda m:str(bool(st[m.group(1)])), rules[n])
            new[n]=int(eval(e.replace("!"," not ").replace("&"," and ").replace("|"," or ")))
        st=new
    return hist[-1:]
def show(tag,clamp):
    cyc=run(clamp)
    on=[n for n in WATCH if all(h[n] for h in cyc)]; off=[n for n in WATCH if not any(h[n] for h in cyc)]
    osc=[n for n in WATCH if n not in on and n not in off]
    print(f"\n{tag}  [{'fixed point' if len(cyc)==1 else f'cycle {len(cyc)}'}]")
    print("   ON :"," ".join(on) or "(none)"); print("   osc:"," ".join(osc) or "(none)"); print("   OFF:"," ".join(off) or "(none)")
print(f"{len(nodes)} nodes, {len(edges)} edges")
V1={"EML4_V3_MT_association":0,"EGF":0,"NRG1":0}
show("V1 untreated baseline",V1)
show("V1 + ALK TKI",{**V1,"ALK":0})
show("V1 + ALK TKI + EGF",{**V1,"EGF":1,"ALK":0})
show("V1 + ALK TKI + NRG1",{**V1,"NRG1":1,"ALK":0})
show("V1 + EGF (untreated)",{**V1,"EGF":1})
show("V1 + HSP90 inhibition",{**V1,"HSP90AA1":0})
show("V3 sibling, untreated",{**V1,"EML4_V3_MT_association":1})
show("V3 sibling + ALK TKI",{**V1,"EML4_V3_MT_association":1,"ALK":0})
