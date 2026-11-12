"""Orchestrator triage of the 226 database-default signed edges remaining in candidate
NeKo session a04af94a-5f64-4857-913d-6d4ca69d2626 (state 11). Categories are an
orchestrator prioritisation for review, not evidence and not curation decisions.
Usage: python3 -I triage.py SIF > triage.tsv"""
import json, sys
B_E = {("SOS1","GRB2"),("GRB2","EGFR"),("MAP2K1","RAF1"),("MAPK3","MAP2K1"),("PLCG1","EGFR"),("PLCG1","SOS1"),
       ("JAK2","EGFR"),("HRAS","SOS1"),("EGFR","ERBB2"),("ERBB2","EGFR"),("MAPK1","GRB2"),("MAPK3","GRB2"),("GRB2","STAT3")}
B_F = {("PIK3CA","HRAS"),("RPS6KB1","PIK3CA"),("MTOR","AKT1"),("RPS6KB1","MTOR"),("AKT1","CASP3"),("ERBB2","AKT1"),
       ("AKT1","HSP90AA1"),("STAT3","HSP90AA1"),("MYC","HSP90AA1"),("CDKN1B","HSP90AA1"),("AKT1","PTEN"),("AKT1","MAPK1"),("MAPK1","CDKN1B")}
B_MT = {("NEK9","NEK7"),("NEK7","KIF11"),("PTEN","KIF11")}
REVERSE = {("PIK3CA","KRAS"),("PIK3CA","SOS1"),("PIK3CA","MAP2K1"),("MAP2K1","PIK3CA"),("PIK3CA","PLCG1"),("PLCG1","PIK3CA"),
           ("RPS6KB1","GRB2"),("JAK2","ERBB2"),("JAK2","GRB2"),("MAPK1","MAPK3"),("PIK3CA","PTEN"),("CASP3","PTEN"),
           ("HSP90AA1","PTEN"),("PTEN","EGFR"),("PTEN","GRB2"),("PTEN","SOS1"),("MYC","ERBB2"),("MYC","MAPK1"),("MYC","STAT3"),
           ("MAPK1","JAK2"),("MAPK3","JAK2"),("CDKN1B","BRAF"),("BRAF","CDKN1B"),("BCL2","MYC"),("BCL2","CCND1"),("PIK3CA","MAPK1"),
           ("PIK3CA","MAPK3"),("AKT1","MAPK3"),("MTOR","BCL2"),("HSP90AA1","BCL2"),("CCND1","STAT3"),("AKT1","STAT3"),("PIK3CA","STAT3")}
LOOP_REAL = {("MAPK1","BRAF"),("MAPK3","BRAF"),("PTEN","PIK3CA"),("PTEN","AKT1"),("CASP3","AKT1"),("CASP3","BAD"),("CASP3","BCL2L11"),
             ("BCL2","BCL2L11"),("BCL2L11","BCL2"),("MCL1","BCL2L11"),("BCL2L11","MCL1"),("BCL2","BAD"),("CASP3","BCL2"),("CASP3","MCL1"),
             ("MAP2K1","SOS1"),("MTOR","STAT3")}
ENTRY = {"EGF","NRG1"}
MIDSTREAM = {"GRB2","SOS1","HRAS","KRAS","NRAS","RAF1","BRAF","MAP2K1","MAPK1","MAPK3","PIK3CA","AKT1","MTOR","RPS6KB1","JAK2","STAT3"}
DIRECT_OK = {("EGF","EGFR"),("NRG1","ERBB3"),("NRG1","ERBB2"),("EGFR","GRB2"),("EGFR","PLCG1"),("EGFR","STAT3"),("EGFR","ERBB3"),
             ("ERBB2","ERBB3"),("ERBB2","GRB2"),("ERBB2","PLCG1"),("ERBB3","PIK3CA"),("ERBB3","GRB2"),("ERBB3","PLCG1"),("ERBB2","PIK3CA"),
             ("EGFR","PIK3CA"),("ERBB2","JAK2"),("ERBB3","JAK2"),("GRB2","SOS1"),("SOS1","HRAS"),("SOS1","KRAS"),("SOS1","NRAS"),
             ("HRAS","RAF1"),("HRAS","BRAF"),("HRAS","PIK3CA"),("KRAS","RAF1"),("KRAS","BRAF"),("KRAS","PIK3CA"),("NRAS","RAF1"),
             ("NRAS","BRAF"),("NRAS","PIK3CA"),("RAF1","MAP2K1"),("BRAF","MAP2K1"),("MAP2K1","MAPK1"),("MAP2K1","MAPK3"),
             ("AKT1","MTOR"),("MTOR","RPS6KB1"),("JAK2","STAT3"),("ALK","STAT3"),("ALK","PLCG1"),("NEK9","NEK7"),("NEK7","KIF11"),
             ("AKT1","BCL2L11"),("AKT1","BRAF"),("AKT1","MCL1"),("RPS6KB1","BAD"),("MAPK1","RPS6KB1"),("MAPK3","RPS6KB1"),
             ("MAPK1","MYC"),("MAPK3","MYC"),("MAPK1","MCL1"),("MAPK3","MCL1"),("MAPK1","BCL2L11"),("MAPK3","BCL2L11"),
             ("MAPK1","BAD"),("MAPK3","BAD"),("MAPK3","CDKN1B"),("STAT3","BCL2"),("STAT3","CCND1"),("STAT3","MYC"),("MYC","CCND1"),
             ("MYC","CDKN1B"),("MYC","BCL2L11"),("CDKN1B","CCND1"),("BAD","CASP3"),("BCL2","CASP3"),("BCL2L11","CASP3"),
             ("HSP90AA1","RAF1"),("JAK2","RAF1"),("MYC","BCL2"),("MAPK1","CCND1"),("MAPK3","CCND1"),("JAK2","MYC"),("JAK2","CDKN1B"),
             ("JAK2","PLCG1"),("GRB2","PLCG1"),("RPS6KB1","MYC"),("MTOR","AKT1")}
prov = None; rows = []
for line in open(sys.argv[1]).read().splitlines():
    if line.startswith("# NeKo provenance:"): prov = json.loads(line[len("# NeKo provenance:"):])
    elif line.startswith("#") or not line.strip(): continue
    else:
        s, e, t = line.split(); rows.append((s, e, t, prov)); prov = None
print("source\teffect\ttarget\tn_refs\tcategory\taction_proposed")
for s, e, t, p in rows:
    if p.get("edits"): continue
    n = len([r for r in (p["original"].get("references") or "").split(";") if r])
    k = (s, t)
    if k in B_E: cat, act = "review-E", "literature review (cluster E: RTK/adaptor/RAS-MAPK reverse, sign, loops)"
    elif k in B_F: cat, act = "review-F", "literature review (cluster F: PI3K/AKT/mTOR, HSP90 inputs, apoptosis sign)"
    elif k in B_MT: cat, act = "review-MT", "literature review (NEK axis cluster with MT_stabilization)"
    elif k in REVERSE: cat, act = "flag-reverse-or-implausible", "flag; low dynamical weight; candidate for removal policy (no per-edge review proposed)"
    elif k in LOOP_REAL: cat, act = "keep-feedback-rule-care", "keep (database-default); feedback/mutual-inhibition needing explicit rule design at MaBoSS stage"
    elif k in DIRECT_OK and k != ("MTOR","AKT1"): cat, act = "keep-canonical", "keep (database-default)"
    elif s in ENTRY or s in {"EGFR","ERBB2","ERBB3","ALK"} and t in MIDSTREAM | {"MYC","CCND1"} or s in MIDSTREAM and t in MIDSTREAM | {"MYC","CCND1","BCL2","MCL1","BAD","BCL2L11","CDKN1B"}:
        cat, act = "shortcut", "shortcut parallel to a modelled path; removal policy candidate (researcher decision)"
    else: cat, act = "keep-other", "keep (database-default); not prioritised"
    print(f"{s}\t{e}\t{t}\t{n}\t{cat}\t{act}")
