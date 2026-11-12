# Mechanistic shortcut policy applied to the 74 shortcut edges — proposal only

Date: 2026-11-11. Orchestrator-authored. Candidate session unchanged; nothing applied.

Researcher direction (2026-11-11): use a mechanistic policy, not importance. Remove
shortcuts that merely duplicate an explicitly modelled same-sign pathway and would
bypass intermediates, feedbacks, sequestration or perturbations. Retain a shortcut only
where there is evidence of an independent direct mechanism or a genuinely distinct
parallel route. Flag such exceptions for review rather than applying them automatically.

## Structural half of the test

`shortcut_policy.py` → `shortcut-policy.tsv`. For each shortcut `s → t` it searches the
**retained** network (candidate minus the 16 review-based removals, minus the 33 flagged
edges, minus all shortcuts) for a simple path `s → … → t` of length 2–6 whose product of
signs equals the shortcut's sign.

Result: **all 74 shortcuts duplicate an explicitly modelled same-sign path.** None is
structurally load-bearing; removing them disconnects nothing. Examples:

| Shortcut | Modelled same-sign path it duplicates | What the shortcut would bypass |
|---|---|---|
| RAF1 → MAPK1 | RAF1 → MAP2K1 → MAPK1 | MEK1, the MEK-inhibitor perturbation point and the ERK ⊣ MEK1 feedback |
| AKT1 → RPS6KB1 | AKT1 → MTOR → RPS6KB1 | mTOR, the mTOR-inhibitor perturbation point |
| GRB2 → MAPK1 | GRB2 → SOS1 → KRAS → RAF1 → MAP2K1 → MAPK1 | the whole cascade, both ERK feedbacks and the adaptor gate |
| EGFR → SOS1 | EGFR → GRB2 → SOS1 | GRB2, i.e. the adaptor-sequestration gate |
| EGF → ERBB2 | EGF → EGFR → ERBB2 | EGFR; EGF does not bind ERBB2, which has no ligand |
| MAP2K1 ⊣ BAD | MAP2K1 → MAPK1 ⊣ BAD | ERK |

Note that the structural test is necessary but not sufficient: duplication alone does
not prove the direct edge is false, which is why the exceptions below go to review.

## Proposed disposition

- **Remove, 70 edges**: structural duplicates with no plausible independent direct
  mechanism. Most are pathway-summary records: a receptor or an upstream kinase linked
  straight to a distal effector. 41 of the 74 have **no linked reference at all**.
- **Review before deciding, 4 edges** (exception candidates, batch H): a direct
  mechanism parallel to the modelled route is textbook-plausible and the reference count
  is non-trivial.

| Edge | Refs | Why it might be an independent mechanism |
|---|---|---|
| PIK3CA → RPS6KB1 | 20 | PI3K → PDK1 phosphorylates S6K1 T229, a second input alongside mTORC1 T389; possibly genuinely parallel to the modelled PIK3CA → AKT1 → MTOR → RPS6KB1 |
| AKT1 → RPS6KB1 | 15 | canonically via mTORC1/TSC2, but a direct component is sometimes claimed |
| MAP2K1 → STAT3 | 9 | modelled route is MAP2K1 → MAPK1 → STAT3 (S727); a direct MEK1-STAT3 interaction has been reported |
| PIK3CA → MTOR | 1 | PI3K to mTORC1 may be partly AKT-independent; low reference count, included because it is cheap to settle |

These four are dispatched as review batch H. Nothing is removed or retained for them
until their reports exist.

## Effect on the model if the 70 removals are applied

- RTK and ligand inputs must reach RAS through GRB2 → SOS1, so the adaptor route becomes
  the single point of entry. That is what makes an adaptor-sequestration gate meaningful
  at all, and it makes node perturbations (GRB2, SOS1, MEK, mTOR) actually bite.
- The d17 ERK negative feedbacks (MAPK1/3 ⊣ SOS1, ⊣ RAF1, ⊣ MAP2K1) can no longer be
  bypassed by a direct upstream-to-ERK edge.
- Combined with the 16 review-based removals and the 33 flagged edges, the network
  returns to input-dependent behaviour: only BAD, BCL2L11 and CASP3 remain
  self-sustaining with EGF, NRG1 and ALK OFF, which is a plausible apoptosis-commitment
  latch rather than an artefact (`latch2-output.txt`).
- Edge count: 252 → about 129 before the manual nodes are added, subject to batch G and H
  outcomes.

## Caveat

Removing a shortcut asserts that the direct edge adds no mechanism beyond the modelled
path. It does **not** assert the interaction is false. Each removal is recorded with the
duplicated path in `shortcut-policy.tsv` so the decision is reconstructible, and any
edge can be restored if later evidence shows an independent route.

## Application-ordering constraint (structural check, `connectivity.py`)

With the 16 review-based removals, the 3 G2 removals, the 18 unreferenced flagged
edges and the 70 shortcuts all removed, the candidate goes from 252 to about 145 edges
and splits into **two weak components**: the main 34-node network, and an isolated
`NEK9 → NEK7 → KIF11` chain. That is a direct consequence of removing the
mitotic-spindle-specific `PTEN → KIF11`, which was the NEK axis's only remaining link
to the rest of the graph.

This is expected, not an error: the axis reconnects through the manual nodes
(`EML4 → NEK9`, `EML4_V3_MT_association → NEK9`, `NEK7 → MT_stabilization`). But it
means the edge removals and the manual-node additions should be applied **in the same
curation round**, or the intermediate state is a disconnected network that NeKo may
report as a connectivity fault and that must not be exported.

Nodes left without incoming edges after the removals: EGF, NRG1 (ligand inputs, as
intended), PTEN (becomes a pure input: a modelling choice to confirm, since its own
regulation is not modelled) and NEK9 (gains inputs from the manual nodes). KIF11 has no
outgoing edges and remains a leaf unless the EMT/migration readout reads from it.
