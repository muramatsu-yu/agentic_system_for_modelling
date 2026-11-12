# Manual nodes, ALK TKI representation — orchestrator synthesis (proposal only)

Date: 2026-11-11. Orchestrator-authored. Candidate NeKo session
`a04af94a-5f64-4857-913d-6d4ca69d2626` (state 11) is **unchanged**; nothing below has
been applied. Every item is a proposal awaiting researcher decision. Reports were
written under the base session `025c0396-58db-4c89-9821-144a5b7d5880` (consistent
with the earlier candidate reports). All footers pass `scripts/evidence_contract.py`.

Researcher request (2026-11-11): re-derive the biology of `Condensate_assembly` and
`MT_stabilization` rather than treat earlier suggestions as fixed; treat ALK TKI as an
external perturbation; lightweight audit of database-signed edges (see
`runs/orchestrator/db-edge-audit/SUMMARY.md`).

Tasks: `task-condensate.txt` (sha256 77cba35b…), `task-mt.txt` (sha256 ed30e0b9…).

## 1. Condensate_assembly

Reports (`evidence/reports/025c0396-…/candidates/`), full text read for 33848463,
34661367, 39488530:

| Edge | Verdict | Conf. | Role in rule |
|---|---|---|---|
| EML4 → Condensate_assembly | supported | high | necessary (trimerisation; not sufficient) |
| ALK → Condensate_assembly | context-dependent | medium | necessary: active kinase *conformation*, not catalysis per se |
| GRB2 → Condensate_assembly | supported | medium | reinforcing / partly necessary (GRB2 knockdown impairs granules; SH2 mutant fails to rescue) |
| SOS1 → Condensate_assembly | contradicted | medium | not a prerequisite (SOS1 knockdown does not impair granules) |
| Condensate_assembly → GRB2 | supported | high | recruitment + sequestration from RTKs |
| Condensate_assembly → SOS1 | supported | high | recruitment; membrane-independent RAS activation |

Rule comparison (reviewer synthesis, checked by the orchestrator against the reports):

- R4 `EML4` only: contradicted. Kinase-dead K589M/D1270N fusions largely fail to form
  foci (33848463, 34661367).
- R2 `EML4 & ALK & GRB2 & SOS1`: SOS1 conjunct contradicted (33848463).
- R1 `EML4 & ALK`, adaptors as pure clients: understates GRB2 knockdown/rescue data.
- R3 `EML4 & ALK` nucleation with GRB2 reinforcing: best supported.
- **Orchestrator correction:** the R3 form `EML4 & (ALK | Condensate_assembly & GRB2)`
  offered in the task would make a Condensate↔GRB2 positive loop that maintains
  granules after ALK inhibition. That contradicts dissolution by
  ceritinib/lorlatinib/crizotinib (34661367) and adaptor release on ALK inhibition
  (39488530). The defensible implementation of "GRB2 reinforces" is an AND
  contribution: `Condensate_assembly = EML4 & ALK & GRB2`. Because GRB2 is active
  whenever ALK is, this behaves like R1 except under in-silico GRB2 knockdown, where
  it reproduces 33848463. GRB2 docking itself depends on ALK phosphorylation, so the
  GRB2 term partly double-counts the ALK term. That is accepted as the price of
  knockdown fidelity.

Sequestration (39488530): GRB2/SOS1 stay in puncta and do not move to EGFR on EGF. The
block sits below receptor phosphorylation and above RAS, and is not ERK feedback. ALK
inhibition releases the adapters in about 17 min, restores EGFR–GRB2/SOS1
co-precipitation and raises EGF sensitivity about 10-fold. That drives paracrine ERK
pulses and drug tolerance.

Proposed topology (manual-literature, one report each, already written):

| Edge | Sign | Meaning in the rule |
|---|---|---|
| EML4 → Condensate_assembly | + | necessary |
| ALK → Condensate_assembly | + | necessary (active conformation) |
| GRB2 → Condensate_assembly | + | necessary/reinforcing AND term (optional; inert unless GRB2 is perturbed) |
| Condensate_assembly ⊣ GRB2 | − | sequestration: gates only the RTK-driven GRB2 terms |
| Condensate_assembly → SOS1 | + | granule platform for ALK-driven SOS1/RAS activation (keeps H1 testable) |

SOS1 → Condensate_assembly is not proposed.

Illustrative rules for the Boolean stage (not decided here):
`Condensate_assembly = EML4 & ALK & GRB2`;
`GRB2 = ALK | ((EGFR | ERBB2 | ERBB3) & !Condensate_assembly)`;
`SOS1 = GRB2 & (Condensate_assembly | EGFR | ERBB2 | ERBB3) & !(MAPK1 | MAPK3)`.
With these rules, knocking out Condensate_assembly removes ALK→RAS (H1 testable).
ALK OFF dissolves the granule and ungates RTK→GRB2, so RTK resensitisation emerges
without a drug node. Two consequences follow:
- Sequestration only changes Boolean behaviour where ALK-driven and RTK-driven inputs
  are distinguished.
- RTK→RAS routes must pass through GRB2/SOS1. The database shortcuts
  EGF/EGFR/ERBB2/ERBB3/JAK2/GRB2 → HRAS/KRAS/NRAS and the RTK → MAPK/MTOR shortcuts
  would bypass the gate (see db-edge-audit). Under this rule set, the
  EGFR/ERBB2/ERBB3 → SOS1 edges become rule-relevant (membrane recruitment), not
  shortcuts.

Caveats: in cancer cells TKIs shrink assemblies rather than fully dissolving them.
Alectinib increases foci even in kinase-dead protein. V1 foci are solid-like, and V1
signalling was insensitive to hexanediol (34661367), which weakens a strict
assembly→MAPK coupling for V1. PI3K and PLCγ components are present in foci, but PI3K
product stayed membrane-localised (33848463). No granule → PLCG1/PIK3CA edge is
proposed.

## 2. MT_stabilization and the NEK9/NEK7/Eg5 axis

Reports: candidates EML4__NEK9, EML4__MT_stabilization, NEK7__MT_stabilization,
KIF11__MT_stabilization, MT_stabilization__NEK9; canonical NEK9__NEK7, NEK7__KIF11,
PTEN__KIF11. Full text was read for 38458397 and 39682703. The PMC7240300 body came back
empty, so O'Regan 2020 (32184261) is abstract-only.

| Edge | Verdict | Conf. | Proposal |
|---|---|---|---|
| EML4 → NEK9 | context-dependent (V3-specific) | high | V3 only; **absent in V1** |
| NEK9 → NEK7 (db) | supported | high | keep (generic) |
| NEK7 → KIF11 (db) | supported | high | keep (generic; Eg5 S1033) |
| NEK7 → MT_stabilization | context-dependent | medium | add (+); present-but-inactive in V1. The stabilisation claim is abstract-level (32184261) |
| KIF11 → MT_stabilization | insufficient evidence | low | do not add (Eg5 drives morphology; its role in stabilisation is untested) |
| EML4 → MT_stabilization | context-dependent | medium | do not add (redundant) |
| MT_stabilization → NEK9 | contradicted | medium | **do not add**: earlier proposal had the direction reversed |
| PTEN → KIF11 (db) | context-dependent | medium | remove: mitotic-spindle-specific (27492783); it would activate Eg5 in V1 independently of NEK7 |

Causal chain: EML4(V3, microtubule-bound; needs trimerisation domain + basic region,
25740311) → NEK9 (recruitment) → NEK7 → Eg5-S1033 → mesenchymal morphology/migration,
with MT_stabilization downstream of NEK7. The researcher's direction is correct.
- V3-specific steps: fusion microtubule association and NEK9/NEK7/Eg5 recruitment. V1
  does not associate with interphase microtubules (38458397, 35656694) and does not
  relocalise to them even under ceritinib/lorlatinib (34661367).
- Generic steps: NEK9→NEK7→Eg5. Eg5-S1033D lengthens V1 cells (38458397).
- The axis is independent of ALK activity (32184261, 39682703).
- Open negative feedback: NEK6/7 phosphorylate EML4 S144/S146 and reduce its
  microtubule affinity (31409757); phosphomimetic V3 loses its phenotypes (39682703).
  Not proposed for V1.

V1 switch. In the two-node design EML4 is ON in V1 because it drives ALK, so an
EML4 → NEK9 edge would wrongly activate the axis. Options:
- (a) Recommended: no upstream edge in V1. NEK9 is a source node with an explicitly
  approved initial state OFF. NEK9→NEK7→KIF11 and NEK7→MT_stabilization stay wired but
  inactive, so Eg5-S1033D-like or NEK7-activation perturbations remain simulable. A V3
  sibling would add EML4 → NEK9, which is a topology difference rather than an input
  value; that conflicts mildly with the commensurability rationale of decision 8/A7.
- (b) A V3-structure input node (e.g. `EML4_MT_association`), OFF in V1 and ON in V3,
  → NEK9. This keeps siblings differing by an input value only, but it needs a new
  manual node and a new decision.
- (c) Defer the whole axis. This is defensible because VC1 does not test it, but it
  drops the decision-3 rationale (explaining V1's low migration by an inactive pathway
  rather than an absent one).

Decision 8 defined MT_stabilization as "EML4 microtubule association". The evidence
splits that into an upstream V3 property (association) and a downstream cell state
(stabilisation). The node definition needs amending to "microtubule stabilisation
(cell state downstream of NEK7)".

## 3. ALK TKI representation (no drug node)

- Recommended: `simulate_mutation(["ALK"], OFF)` at the MaBoSS stage. ALK represents
  catalytic/active-conformation kinase activity. With
  `Condensate_assembly = EML4 & ALK & GRB2`, ALK OFF also dissolves the granule and
  releases GRB2/SOS1 to RTKs, as reported for ceritinib/lorlatinib/crizotinib
  (34661367, 39488530). EML4 ON with ALK OFF is physically valid under TKI (drug-bound
  intact polypeptide), so A10 is not violated.
- Partial inhibition: lower ALK `up` rate via `update_maboss_parameters(rates=...)`.
  The value is a hypothesis requiring approval. It changes the fraction of time ALK is
  active; it is not a dose.
- Rule-specific inhibition (alectinib-type: catalysis blocked, foci kept or increased)
  cannot be represented while one ALK node carries both catalysis and conformation.
  Implementations would be a separate MaBoSS session with a researcher-approved
  `change_maboss_rule` variant (e.g. ALK-catalytic targets OFF, Condensate_assembly
  kept), or splitting ALK, which is a topology change. The current MCP surface exposes
  node clamps, coefficient-only rate edits and validated rule changes. It has no
  documented tool for MaBoSS external `$` variables, and none should be hand-edited.
  Not needed for VC1; recommend deferral.
- Consequence: MODEL_SPEC Inputs lists `ALK_TKI` as an input node. That entry would
  become "perturbation: ALK OFF", which needs a decision.
