# Edge curation of the 37-seed base — orchestrator summary

Date: 2026-11-11. Orchestrator-authored. Base topology: NeKo session
`025c0396-58db-4c89-9821-144a5b7d5880` (max_len=1, 37 nodes, 326 edges; identical
under backend 2.5.2), SIF sha256
`8b84b3330a1051fbcf6c718290af0a08490e9df69b048b76e68ad026efca9783`.
Applied in candidate NeKo session `a04af94a-5f64-4857-913d-6d4ca69d2626` (network
`83ebb101-d410-4c48-b70c-2440f800a23f`, state 11); exported SIF verified equal to the
expected edge set (`candidate-a04af94a/`). Candidate only: not reviewed, not approved.

## Governance

- d15: delegated routine curation with escalation triggers (researcher, 2026-11-11).
- d16: remove 53 database edges with no curated causal record by policy; remove
  ligand-regulation edges into EGF/NRG1; keep supported intracellular feedback to RTKs;
  decide ALK/EML4 incoming edges from evidence.
- d17: apply six core negative feedbacks; remove NEK7→EML4 and NEK7→RPS6KB1.
- d18: H2/A10 as manual-literature HSP90AA1→EML4 and EML4→ALK; HSP90AA1→ALK not
  used; MYC→EML4 deferred candidate.

## Files

| File | Content |
|---|---|
| `triage.py` / `triage.tsv` | category for each of the 95 sign-ambiguous edges |
| `task-*.txt` | exact bounded review tasks (clusters A–D) |
| `validate_reports.py` / `report-validation.tsv` | footer validation of the 4 earlier + 39 new edge reports (all `ok`); the 4 candidate reports were validated separately (all `ok`) |
| `disposition.py` / `disposition.tsv` | per-edge action, provenance/reason, evidence path |
| `d15.json` … `d18.json` | decision inputs recorded with state.py |
| `curation-edits.json`, `task-curator-01.txt` | exact edit list and curator task |
| `candidate-a04af94a/` | SIF/lineage/session_meta copies + hashes of all server artifacts |
| `reports.sha256`, `reviewer-transcripts.sha256` | 43 new reports; 5 reviewer transcripts (not recorded by the hook) |
| `recorder-payload-*.json`, `source-transcript-*.sha256` | manual re-record of the curator invocation |

## Disposition (95 ambiguous + 4 signed ligand-regulation edges + signed STAT3→ALK = 100)

| Action | n |
|---|---|
| add, manual-literature (d18) | 2 |
| `set_effect`, literature-derived | 24 |
| remove, reviewed and not supported | 19 |
| remove, d16 policy (53 no-curated-record + 4 ligand regulation) | 57 |

Resulting candidate: 37 nodes, 252 edges (191 stimulation, 61 inhibition), 0
sign-ambiguous, one component. EML4's database edges (wild-type EML4 regulation)
are gone; it connects only through HSP90AA1→EML4→ALK. Inputs without regulators:
EGF, NRG1; NEK9 has no inputs (pending MT_stabilization); KIF11 has no outputs.

## Reports written this session (evidence/reports/025c0396-…/)

Cluster A (MAPK/RAF): AKT1__RAF1, BRAF__RAF1, RAF1__BRAF, MAPK1__EGFR, MAPK3__EGFR,
MAPK1__MAP2K1, MAPK1__RAF1, MAPK3__RAF1, MAPK1__SOS1, MAPK3__SOS1.
Cluster B (apoptosis): AKT1__BAD, AKT1__BCL2, BAD__BCL2, BRAF__BAD, MAPK1__BCL2,
MAPK3__BCL2, MCL1__BAD, MCL1__BCL2, RAF1__BAD, RAF1__BCL2.
Cluster C (STAT3/receptor): AKT1__EGFR, AKT1__PLCG1, EGF__ERBB3, EGFR__JAK2,
ERBB2__STAT3, JAK2__MAPK1, JAK2__MAPK3, MAPK1__STAT3, MAPK3__STAT3, NRG1__EGFR,
RAF1__MYC.
Cluster D (HSP90/fusion): ALK__HSP90AA1, EGF__EML4, HSP90AA1__AKT1, HSP90AA1__EGFR,
HSP90AA1__ERBB2, NEK7__EML4, NEK7__RPS6KB1, STAT3__ALK, candidates/HSP90AA1__ALK.
All abstract-level except where a report states otherwise.

## Open items

1. Resolved by d18 (candidates/HSP90AA1__EML4.md, EML4__ALK.md, MYC__EML4.md).
2. Manual nodes Condensate_assembly / MT_stabilization: edges, candidate reports,
   edited SIF + CHANGES.md (decision 12) not started.
3. Signed database edges (231) were not reviewed (decision 5, database-default). The
   triage surfaced implausible signed records (e.g. GRB2→EGF, EGFR→EGF, MAP2K1→RAF1,
   NRG1→MAP2K1); only the ligand-regulation ones are removed under d16.
4. ALK_TKI is not a gene and is not in the network; how the TKI perturbation is
   represented is unresolved (MODEL_SPEC Inputs).
