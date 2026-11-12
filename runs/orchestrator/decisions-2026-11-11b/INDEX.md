# Decision ID index (additive; DECISIONS.md itself is unchanged)

`DECISIONS.md` has no ID column and its rows are in timestamp order. Decisions 19-25
were recorded on 2026-11-11 and 2026-11-12; d19 and d20 were refused on their first
attempt (an unescaped table delimiter) and re-recorded after d21-d23, so **row position
does not equal decision number** for that block. Every `dNN` reference in CHANGES.md,
STAGE-SUMMARY.md, build_sif.py, the in-model provenance blocks and the
`edit_interactions` rationales uses the numbering below. Resolve a decision by its
timestamp, not by counting rows.

| ID | Recorded (UTC) | Row position | Opening words of the Decision cell |
|---|---|---|---|
| d19 | 2026-11-11T09:29:51.475970+00:00 | 22 of 25 | No explicit condensate node is included in the Boolean model. Condensa… |
| d20 | 2026-11-11T09:29:51.513476+00:00 | 23 of 25 | The NEK/microtubule branch is represented by the variant-specific rule… |
| d21 | 2026-11-11T09:29:37.446089+00:00 | 19 of 25 | The ALK tyrosine-kinase-inhibitor condition is represented as ALK OFF … |
| d22 | 2026-11-11T09:29:37.485060+00:00 | 20 of 25 | The 2026-11-11 database-signed edge audit is applied to the candidate … |
| d23 | 2026-11-11T09:29:37.520938+00:00 | 21 of 25 | PDPK1 is NOT added to the model at this stage. The missing AKT-indepen… |
| d24 | 2026-11-12T07:23:59.358023+00:00 | 25 of 25 | Round-4 topology and rule-design revisions, all evidence-based, applie… |
| d25 | 2026-11-12T07:23:49.441245+00:00 | 24 of 25 | The round-4 edit set is applied by the hybrid route: a documented edit… |

Source JSON inputs: `runs/orchestrator/decisions-2026-11-11b/d19.json` … `d25.json`.

Earlier decisions 1-18 were recorded in order and their row position matches their number.
