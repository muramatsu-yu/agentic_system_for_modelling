# Lightweight audit of the database-signed edges — orchestrator summary (proposal only)

Date: 2026-11-11. Orchestrator-authored. Candidate NeKo session
`a04af94a-5f64-4857-913d-6d4ca69d2626` (state 11, 252 edges) is **unchanged**. Nothing
here is applied; every action listed below needs researcher authorization (decision 15
escalation: these touch the main ALK-RAS/MAPK and PI3K/AKT logic).

## Count

The base network had 231 signed edges. Of these, 5 were already removed under d16 (4
ligand-regulation edges plus STAT3→ALK). That leaves **226** database-default edges in
the candidate; the other 26 are curated (24 literature-derived signs, 2
manual-literature).

## Method

1. Structural triage of all 226 edges (`triage.py` → `triage.tsv`). This is an
   orchestrator prioritisation, not evidence:
   - 74 keep-canonical
   - 16 keep-feedback (real feedback or mutual inhibition; needs explicit rule design)
   - 74 shortcut (an indirect edge running parallel to a modelled path)
   - 33 flag-reverse-or-implausible (18 with no linked reference)
   - 29 sent to literature review
2. Indicative latch check (`latch.py`, `latch2.py`; outputs `latch-output.txt`,
   `latch2-output.txt`). It computes the greatest fixed point of the activator-only OR
   network with EGF, NRG1 and ALK clamped OFF, i.e. which nodes positive loops alone
   could keep ON. It is an upper bound that ignores inhibitors and real rules. It is not
   a validator result and not a simulation.
3. Literature review of 29 edges in three clusters: E (`task-E.txt`), F (`task-F.txt`)
   and the NEK-axis edges in `../manual-nodes-review/task-mt.txt`. Two concurrent
   reviewers, abstract-level, linked-PMID samples of at most 10. All 29 reports pass
   `scripts/evidence_contract.py` (`report-validation-E.tsv`, `report-validation-F.tsv`,
   `../manual-nodes-review/report-validation.tsv`).

## Main structural finding

In the current candidate, **32 of 37 nodes can sustain themselves with EGF, NRG1 and
ALK all OFF**. Under default OR logic, ALK TKI could therefore fail to switch off
ERK/AKT for an artefactual reason, and VC1 would fail for the wrong reason. The latch
comes from:
- (a) the HSP90AA1 hub: client edges HSP90AA1 → AKT1/EGFR/ERBB2/RAF1 plus database
  edges back into HSP90AA1;
- (b) reverse/binding records (SOS1→GRB2, GRB2→EGFR, PIK3CA→RAS/SOS1/MAP2K1/PLCG1,
  RPS6KB1→GRB2, JAK2→ERBB2, ...);
- (c) real positive loops that are amplifying only (RAS→SOS1, mTORC2→AKT1, ERBB2→EGFR,
  JAK2→EGFR).

| Scenario | Edges | Self-sustaining nodes |
|---|---|---|
| Current candidate | 252 | 32 |
| Evidence-based edits only (below) | 236 | 30 |
| + permissive edges and HSP90 client edges not sufficient alone (rule design) | 236 | 27 |
| + removal of the 33 flagged edges (shortcuts kept) | 203 | 3 (BAD, BCL2L11, CASP3: apoptosis commitment latch, plausible) |
| + shortcut removal as well | 129 | 3 |

Conclusion: input dependence is restored by the review-based edits, the 33 flag
removals and AND/permissive rule design at the Boolean stage. Removing shortcuts is
**not** needed for that. It is a separate question of Boolean semantics.

## Literature verdicts (29 edges)

Proposed removals, 16:

| Edge (db sign) | Verdict | Reason |
|---|---|---|
| SOS1 → GRB2 | insufficient | binding record; causal edge is GRB2→SOS1 |
| GRB2 → EGFR | contradicted | adaptor binding, not activation |
| MAP2K1 → RAF1 | insufficient | binding/scaffold; canonical RAF1→MAP2K1 |
| PLCG1 → EGFR | contradicted | DAG/PKC T654 feedback is inhibitory/attenuating |
| MAPK1 → GRB2, MAPK3 → GRB2 | insufficient | ERK feedback already carried by MAPK1/3 ⊣ SOS1 |
| PIK3CA → HRAS | contradicted (high) | reverse of canonical HRAS→PIK3CA |
| AKT1 → CASP3 | contradicted (high) | reverse: caspase-3 cleaves AKT1 |
| ERBB2 ⊣ AKT1 | contradicted (high) | true sign is activation, indirect via ERBB3/PI3K; ERBB2→PIK3CA already exists, so remove rather than flip |
| AKT1 → HSP90AA1 | contradicted | client binding read in reverse |
| STAT3 → HSP90AA1 | insufficient | mainly reverse/binding |
| CDKN1B ⊣ HSP90AA1 | insufficient | no reference; none found |
| AKT1 ⊣ PTEN | insufficient | the one direct study shows stabilisation; net sign unresolved |
| AKT1 → MAPK1 | context-dependent (low) | myeloid GPCR context only |
| RPS6KB1 ⊣ MTOR | context-dependent (low) | only S6K1→rictor T1135, with conflicting effect; MTOR node is merged |
| PTEN → KIF11 | context-dependent | mitotic-spindle-specific; would drive Eg5 in V1 independently of NEK7 |

Proposed sign flips, 3:
- MAPK3 → MAP2K1 becomes inhibition, matching MAPK1 ⊣ MAP2K1 (ERK feedback on MEK1 T292).
- RPS6KB1 → PIK3CA becomes inhibition (S6K1 ⊣ IRS1 feedback).
- MAPK1 → CDKN1B becomes inhibition, matching MAPK3 ⊣ CDKN1B.

Keep, with a Boolean-role note for the rule stage, 10:
- **Amplifying/permissive, never sufficient alone:** HRAS → SOS1 (high), MTOR → AKT1
  (mTORC2), ERBB2 → EGFR, JAK2 → EGFR, PLCG1 → SOS1 (low, optional), MYC → HSP90AA1.
- **Attenuating only:** GRB2 ⊣ STAT3.
- **Sufficient once EGFR is ligand-activated:** EGFR → ERBB2.
- **Keep:** NEK9 → NEK7 (high), NEK7 → KIF11 (high).

HSP90AA1 client edges (→ EML4, AKT1, EGFR, ERBB2, RAF1) should be **permissive (AND)**
in the rules. HSP90 is an abundant chaperone. With its activating inputs removed except
MYC → HSP90AA1, HSP90AA1 is close to a constant input, and HSP90-inhibitor perturbation
stays simulable as HSP90AA1 OFF.

## Items needing a researcher decision

1. Apply the 16 removals and 3 flips (review-based, `literature-derived` provenance for
   flips).
2. The 33 flagged edges (18 unreferenced): remove by policy, analogous to d16
   REMOVE-R/REMOVE-U, or send to review (three more batches). They carry most of the
   residual latching. Some are plausible biology with low weight, e.g. CCND1 ⊣ STAT3.
   Removal of those is a model-scope choice, not a claim that they are false.
3. The 74 shortcuts: keep or remove by policy (precedent: d16 REMOVE-T). Removing them
   means EGF/RTK routes must go through GRB2/SOS1/RAS, so sequestration by
   Condensate_assembly, the d17 ERK feedbacks and node perturbations (e.g. MEK OFF)
   cannot be bypassed. Keeping them leaves direct paths such as EGF→HRAS, EGFR→MAPK1
   and NRG1→PIK3CA (several unreferenced) that bypass the condensate gate. If
   Condensate_assembly is adopted with the proposed rules, EGFR/ERBB2/ERBB3 → SOS1
   should be kept as rule-relevant membrane-recruitment terms rather than treated as
   shortcuts.
4. Rule-design note (Boolean stage, not topology): permissive and amplifying edges must
   be AND-gated. Default OR rules on this topology latch.

## Errata recorded (reviewer self-report, cluster F)

- Search-screening counts are overstated in RPS6KB1__PIK3CA, ERBB2__AKT1,
  STAT3__HSP90AA1, MYC__HSP90AA1 and MAPK1__CDKN1B: 1–2 of the hits stated as screened
  were not. Verdicts, signs and cited PMIDs are unaffected, because unscreened hits were
  not used. No .r2 revision was created; re-review on request only.
- One search (AKT1 → HSP90AA1) used a wildcard term, against the PubMed tool rule. It
  was accepted and returned 7 hits, all screened.
- Cluster E: two writes were initially rejected by the guard because the prose
  mentioned excluded PMIDs; they were rewritten and passed. The MAP2K1 → RAF1 search
  returned 154 hits, of which 15 were inspected. All E reviews are abstract-level.
