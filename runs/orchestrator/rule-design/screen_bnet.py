"""Screen the AS-EXPORTED BNET rules (proposal screening only; not a MaBoSS simulation,
not a validator result). Shows what the model would do if the BNET were used unmodified."""
import re, sys
B="/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/504c7cc8-21d3-471f-898e-28a6c96b4394/Network.bnet"
rules={}
for l in open(B):
    l=l.strip()
    if not l or l.startswith("#") or "," not in l: continue
    n,r=l.split(",",1); rules[n.strip()]=r.strip()
nodes=sorted(rules)
WATCH=["ALK","EML4","HSP90AA1","GRB2","SOS1","RAF1","MAP2K1","MAPK1","PIK3CA","AKT1","MTOR","STAT3","MYC","CCND1","CDKN1B","BCL2","BCL2L11","BAD","CASP3","NEK9","NEK7","MT_stabilization"]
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
V1={"EML4_V3_MT_association":0,"EGF":0,"NRG1":0}
print("=== AS-EXPORTED BNET (all activators OR-combined) ===")
show("V1 untreated",V1)
show("V1 + ALK TKI (ALK clamped OFF)",{**V1,"ALK":0})
show("V1 + HSP90 inhibition",{**V1,"HSP90AA1":0})
