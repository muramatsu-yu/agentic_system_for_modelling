# Topology stage, round 4 — durable stage summary for review

Date: 2026-11-12. Orchestrator-authored. **Candidate, not accepted, not exported.**

## Stage and claimed conclusion

Stage: `topology`. Claim under review (reworded 2026-11-12 after scientific review
finding F4): the EML4-ALK variant 1 signalling topology in
NeKo session `81cb64aa-9188-4aa3-b5ce-8257ac6c2209`, network
`2874b546-5701-494c-b398-1213866608fd`, **state 1** (38 nodes, 117 edges) is a
**bounded-review** topology for the declared scope, produced under the decision-5
important-reactions policy. Roughly **32 of 117 edges carry a dedicated evidence report
(literature-derived) or manual-literature provenance; roughly 85 rest on OmniPath
annotation alone (database-default)**. It is NOT an edge-by-edge literature-curated
network, and must not be cited as one.

## How this state was produced

| Step | Detail |
|---|---|
| Parent | `a04af94a-5f64-4857-913d-6d4ca69d2626` state 11 (37 nodes, 252 edges), SIF sha256 `df9222ca…` |
| Import | `create_network(list_of_initial_genes=[], sif_file=runs/orchestrator/topology-round4/eml4alk-v1-round4.sif, parent_manifest=…/a04af94a/Network.sif.lineage.json, derived_from=…/a04af94a/Network.sif)`; no seeds, no connection completion. Imported SIF sha256 `94b78e0d424dbeeae7a6a8ab01ddbd5107d62a47922db997b4def8c77d35edb4`, manual-input record `CHANGES.md` |
| Import content | 138 edge removals plus the 2 manual non-gene nodes `EML4_V3_MT_association` and `MT_stabilization` → 38 nodes, 116 edges at state 0 |
| Edits | One atomic `edit_interactions` batch of 4 at state 0 → state 1: `set_effect` MAPK3→MAP2K1, RPS6KB1→PIK3CA, MAPK1→CDKN1B all to inhibition (literature-derived); `add` EML4→NEK9 stimulation (manual-literature) |
| Export | `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/81cb64aa-9188-4aa3-b5ce-8257ac6c2209/Network.sif`, sha256 `dc221133910444cd03046fc51478d64089fe766b2f0f2fae3e6ce5f4c46148c0` |

## Verification performed by the orchestrator

- `verify_topology.py` against `runs/orchestrator/rule-design/target-edges-v3.json`:
  `intended 117; actual 117; missing 0; unexpected 0; sign-mismatched 0; RESULT: MATCH`, exit 0.
- Sign distribution: 82 stimulation, 35 inhibition, **0 bimodal, 0 undefined**.
- Connectivity: **1 weak component**. No incoming: `EGF`, `NRG1`,
  `EML4_V3_MT_association` (the three intended inputs). No outgoing: `CASP3`, `CCND1`,
  `KIF11`, `MT_stabilization`, `PLCG1`.
- Provenance after import: 117/117 edges carry a provenance block; 112 `resource`,
  3 `manual`, 2 `import`; 32 edges retain their recorded edit records from earlier
  rounds; only the 2 genuinely new non-gene edges read `references: "SIF file"`.

## Governance

Decisions 1-25 in `DECISIONS.md`. Round 3 (19-23) withdrew the condensate node,
fixed the NEK axis as `NEK9 = EML4 & EML4_V3_MT_association`, made ALK TKI an `ALK`
OFF mutation, applied the 119-removal/3-flip audit and deferred PDPK1. Round 4 (24-25)
removed PTEN and the caspase-3 execution-phase back-edges, removed contradicted and
rule-inert edges, retained `MYC → HSP90AA1` with a basal term, and authorized this
hybrid application route with mandatory verification.

Evidence: 83 edge/candidate reports written in rounds 3-4, of 140 files in
`evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/`. Each of the 83 was footer-validated
against `scripts/evidence_contract.py` when written (`report-validation-*.tsv`); the
older 57 were validated in earlier rounds. Hashes in `runs/orchestrator/db-edge-audit/reports.sha256`
and `runs/orchestrator/manual-nodes-review/reports.sha256`.

## Known limitations carried forward (ASSUMPTIONS.md)

Condensation and adaptor sequestration considered but not represented; PTEN not
represented; no execution-phase caspase feedback (scope choice, not a biological
claim); all-or-none EGF/NRG1 rescue; baseline oscillation in ERK/PI3K-AKT/mTOR;
`HSP90AA1 = HSP90AA1 | MYC` self-term denotes basal abundance, not autoregulation;
AKT-independent PI3K/PDK1→S6K1 route absent.

## Not done

No BNET export, no `export_neko_handoff`, no MaBoSS session, no rules written, no
readouts defined, no simulation. `VALIDATION_CRITERIA.yaml` is still the empty
template and VC1 needs rewording against the current node set before evaluation.
