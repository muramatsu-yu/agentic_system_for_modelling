"""Consolidated disposition of all 226 database-default edges after the 2026-11-11 audit.
Proposal only: no edit is applied. Columns: action, reason class, evidence path.
Usage: python3 -I disposition2.py SIF TRIAGE_TSV > disposition2.tsv
"""
import csv, sys
S = "025c0396-58db-4c89-9821-144a5b7d5880"
R = f"evidence/reports/{S}"

# --- review-based, clusters E/F/MT/G1/G2 (each has a dedicated report) ---
REVIEW_REMOVE = ["SOS1__GRB2","GRB2__EGFR","MAP2K1__RAF1","PLCG1__EGFR","MAPK1__GRB2","MAPK3__GRB2",
  "PIK3CA__HRAS","AKT1__CASP3","ERBB2__AKT1","AKT1__HSP90AA1","STAT3__HSP90AA1","CDKN1B__HSP90AA1",
  "AKT1__PTEN","AKT1__MAPK1","RPS6KB1__MTOR","PTEN__KIF11",
  "PTEN__GRB2","PTEN__SOS1","PTEN__EGFR","HSP90AA1__BCL2","PIK3CA__STAT3","JAK2__GRB2","JAK2__ERBB2",
  "MAPK1__MAPK3","MYC__MAPK1","MYC__STAT3"]
REVIEW_FLIP = {"MAPK3__MAP2K1":"inhibition","RPS6KB1__PIK3CA":"inhibition","MAPK1__CDKN1B":"inhibition"}
REVIEW_KEEP_PERMISSIVE = ["PLCG1__SOS1","JAK2__EGFR","HRAS__SOS1","ERBB2__EGFR","MTOR__AKT1","MYC__HSP90AA1",
  "GRB2__STAT3","MAPK1__JAK2","MAPK3__JAK2","CCND1__STAT3"]
REVIEW_KEEP_SUFFICIENT = ["EGFR__ERBB2","NEK9__NEK7","NEK7__KIF11"]
# supported but indirect through a modelled intermediate -> mechanistic shortcut policy
POLICY_REMOVE_INDIRECT = {"AKT1__STAT3":"supported but indirect via MTOR; duplicates AKT1 -> MTOR -> STAT3"}
RESEARCHER_PENDING = {"BCL2__MYC":"context-dependent: retain only if conditional protein stabilisation is in scope"}
H_RESOLVED = {"PIK3CA__RPS6KB1":"independent of AKT1 but NOT of MTOR; no experiment activates S6K1 with mTOR disabled",
  "AKT1__RPS6KB1":"not independent of MTOR","MAP2K1__STAT3":"not independent of MAPK1/ERK; direct S727 evidence concerns MAP3K1, a different gene",
  "PIK3CA__MTOR":"independence from AKT1 not established"}

rows = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
tri, nref = {}, {}
for r in csv.DictReader(open(sys.argv[2]), delimiter="\t"):
    tri[(r["source"], r["target"])] = r["category"]; nref[(r["source"], r["target"])] = int(r["n_refs"])
dup = {}
for r in csv.DictReader(open("shortcut-policy.tsv"), delimiter="\t"):
    dup[(r["source"], r["target"])] = r["shortest"]

print("source\teffect\ttarget\tn_refs\taction\treason_class\tdetail\tevidence")
for s, e, t in rows:
    k, key = (s, t), f"{s}__{t}"
    cat = tri.get(k, "curated")
    rep = f"{R}/{key}.md"
    if key in REVIEW_FLIP:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tset_effect:{REVIEW_FLIP[key]}\tliterature-derived\tsign corrected by dedicated review\t{rep}")
    elif key in REVIEW_REMOVE:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tremove\treviewed-not-supported\tdedicated review proposes removal\t{rep}")
    elif key in POLICY_REMOVE_INDIRECT:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tremove\tmechanistic-shortcut-policy\t{POLICY_REMOVE_INDIRECT[key]}\t{rep}")
    elif key in RESEARCHER_PENDING:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tPENDING-researcher\treviewed-conditional\t{RESEARCHER_PENDING[key]}\t{rep}")
    elif key in H_RESOLVED:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,'-')}\tremove\tmechanistic-shortcut-policy\t{H_RESOLVED[key]}\t{rep}")
    elif key in REVIEW_KEEP_PERMISSIVE:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tkeep\tdatabase-default+role-note\tAND-gate at rule stage: amplifying/permissive, never sufficient alone\t{rep}")
    elif key in REVIEW_KEEP_SUFFICIENT:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tkeep\tdatabase-default\treviewed and supported\t{rep}")
    elif cat == "flag-reverse-or-implausible" and nref.get(k,-1) == 0:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tremove\tunreferenced-flag-policy\tno linked reference; researcher-authorized removal\t-")
    elif cat == "shortcut":
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tremove\tmechanistic-shortcut-policy\tduplicates {dup.get(k,'?')}\t-")
    elif cat in ("keep-canonical", "keep-feedback-rule-care", "keep-other"):
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tkeep\tdatabase-default\t{cat}\t-")
    else:
        print(f"{s}\t{e}\t{t}\t{nref.get(k,"-")}\tkeep\tcurated-earlier\t{cat}\t-")
