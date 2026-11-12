# Consolidated disposition of the 252 candidate edges — proposal only

Date: 2026-11-11. Orchestrator-authored. Candidate NeKo session
`a04af94a-5f64-4857-913d-6d4ca69d2626` (state 11) is **unchanged**. Nothing applied.
Machine-readable table: `disposition2.tsv` (one row per edge, with reason class and
evidence path). Generator: `disposition2.py`.

## Totals

| Action | n | Notes |
|---|---|---|
| keep | 129 | 26 previously curated, 93 database-default, 10 database-default with a permissive-role note |
| remove | 119 | 75 mechanistic-shortcut, 26 reviewed-not-supported, 18 unreferenced-flag |
| `set_effect` to inhibition | 3 | MAPK3 → MAP2K1, RPS6KB1 → PIK3CA, MAPK1 → CDKN1B |
| pending researcher | 1 | BCL2 → MYC |

Resulting edge count about 133, from 252. Every one of the 26 previously curated edges
(24 literature-derived signs, 2 manual-literature) is preserved.

## Review rounds behind this table

| Batch | Edges | Theme | Reports |
|---|---|---|---|
| E | 13 | RTK / adaptor / RAS-MAPK reverse and sign suspects | 13 |
| F | 13 | PI3K/AKT/mTOR, HSP90 inputs, apoptosis | 13 |
| MT | 3 db + 5 candidates | NEK9/NEK7/Eg5 axis | 8 |
| G1 | 8 | PTEN, chaperone, STAT3 inputs (referenced flags) | 8 |
| G2 | 7 | ERK paralogs, transcription-factor feedback (referenced flags) | 7 |
| H | 4 | shortcut exception candidates (independence test) | 4 |
| condensate | 6 candidates | manual node re-derivation | 6 |

59 reports in total, all passing `scripts/evidence_contract.py`
(`report-validation-*.tsv`). All are abstract-level except the condensate and MT
candidate reviews, where full text was read.

## Batch H outcome and the limitation it exposes

All four exception candidates failed the independence test and are proposed for
removal. One result deserves recording as a **known modelling limitation** rather than
being buried:

> `PIK3CA → RPS6KB1` is independent of **AKT1** (PI3K/PDK1 phosphorylates S6K1 Thr229)
> but **not** of **MTOR** (Thr389 remains required; no reviewed experiment activates S6K1
> with mTOR disabled). The modelled path is `PIK3CA → AKT1 → MTOR → RPS6KB1`, and
> `PIK3CA → MTOR` was separately judged insufficient. So after these removals the model
> forces PI3K-to-S6K1 signalling through AKT1, which the evidence says is not required.
> The model has no PDK1 node. Consequences: an AKT1 knockout will switch S6K1 fully off,
> whereas the literature predicts residual Thr229 phosphorylation. Adding PDK1 (or
> retaining `PIK3CA → MTOR` as a hypothesis edge) would be the fix, and both are
> topology changes outside the current authorization.

Also flagged by the reviewer, worth a line in DECISIONS: for `MAP2K1 → STAT3` the only
direct STAT3 Ser727 kinase evidence surfaced concerns **MEKK1/MAP3K1**, a different gene
from MAP2K1. That is an identifier-confusion risk in the underlying database record, not
merely a weak edge.

## Rule-design dependency

Topology edits alone do not restore input dependence: under naive OR rules, 29 of 37
nodes still self-sustain with EGF, NRG1 and ALK OFF. AND-gating the edges the reviewers
marked permissive reduces that to 3 (BAD, BCL2L11, CASP3 — an apoptosis-commitment
latch). See `RULE-DESIGN-NOTE.md`. This is a constraint on the Boolean stage, recorded
now so the topology is not approved on the false premise that it alone fixes the latch.

## Application-ordering constraint

Removing the mitotic-spindle-specific `PTEN → KIF11` leaves `NEK9 → NEK7 → KIF11` as a
separate weak component until the manual nodes are added. The edge removals and the
manual-node additions must therefore be applied in the **same** curation round; the
intermediate state is disconnected and must not be exported. See `SHORTCUT-POLICY.md`.

## What still needs a researcher decision

1. Apply the 119 removals and 3 sign flips (one curation round, together with the
   manual nodes).
2. `BCL2 → MYC`: retain as conditional protein stabilisation, or drop.
3. Accept, or act on, the PI3K/PDK1-to-S6K1 limitation above.
4. `PTEN` becomes a pure input with no incoming edges; confirm that is intended.
5. `KIF11` remains a leaf unless the EMT/migration readout reads from it.
