# BLOCKING: the exported BNET does not implement the intended rules

Date: 2026-11-13. Orchestrator-authored. Requires a researcher decision before any
MaBoSS work.

## What was checked and why

Scientific review item L9 warned that the `NEK9` conjunction is "the only thing keeping
H3 true in V1 and it is not in the artifact", and that the generated BNET must be
inspected rather than assumed. A BNET was therefore exported **for verification only**
from NeKo session `504c7cc8-21d3-471f-898e-28a6c96b4394` state 5
(sha256 `914819af72af59438bc8639c03193b19baafd98c9ff82735c0f89ec9f331bde1`, repository
copy `runs/orchestrator/topology-round5/state5/Network.bnet`). It is a standalone BNET
with no provenance, it is **not** a handoff, and it grants no approval.

## Finding: the problem is broader than L9 anticipated

A SIF carries no AND/OR semantics, so NeKo's exporter **disjoins all same-sign incoming
activators**. Five of 38 nodes consequently emit a disjunction where the intended rule is
a conjunction:

| Node | Intended rule | BNET as exported |
|---|---|---|
| `NEK9` | `EML4 & EML4_V3_MT_association` | `(EML4_V3_MT_association \| EML4)` |
| `AKT1` | `PIK3CA & HSP90AA1` | `(HSP90AA1 \| PIK3CA)` |
| `EGFR` | `EGF & HSP90AA1 & !(MAPK1 \| MAPK3)` | `(HSP90AA1 \| EGF) & !(MAPK1 \| MAPK3)` |
| `ERBB2` | `(EGFR \| NRG1) & HSP90AA1` | `(HSP90AA1 \| EGFR \| NRG1)` |
| `RAF1` | `(BRAF \| HRAS \| JAK2 \| KRAS \| NRAS) & HSP90AA1 & !(MAPK1 \| MAPK3)` | `(HSP90AA1 \| KRAS \| HRAS \| NRAS \| BRAF \| JAK2) & !(MAPK1 \| MAPK3)` |

The other 33 nodes match. This is expected exporter behaviour, not a NeKo fault.

## Why it is blocking

Screening the BNET **as exported** (`runs/orchestrator/rule-design/screen-bnet-output.txt`;
proposal screening only, not a simulation and not a validator result):

| Condition | As-exported BNET |
|---|---|
| V1 untreated | ALK, EML4, HSP90AA1, GRB2, PIK3CA, AKT1, MTOR, STAT3, MYC, CCND1, BCL2 ON; **NEK9, NEK7, MT_stabilization ON**; apoptosis OFF |
| V1 + ALK TKI | **essentially unchanged** — only `ALK` itself turns off. AKT, mTOR, STAT3, MYC, CCND1, BCL2 all stay ON, apoptosis stays OFF |
| V1 + HSP90 inhibition | everything off, apoptosis on |

Two separate failures:

1. **VC1 fails outright.** `HSP90AA1` is OR-ed in as a *sufficient* activator of AKT1,
   EGFR, ERBB2 and RAF1. Since it is a clamped input that is ON, those four are
   constitutively active regardless of ALK, so the network is driven by the chaperone
   rather than by the oncogene and ALK inhibition does almost nothing. The only
   perturbation that does anything is HSP90 inhibition. That is biologically absurd —
   HSP90 availability alone cannot activate AKT or EGFR.
2. **H3 is falsified.** `NEK9 = EML4 | EML4_V3_MT_association` with `EML4` ON in V1
   makes NEK9, NEK7, KIF11 and MT_stabilization ON in variant 1, so the axis that is
   supposed to discriminate V3 from V1 is constitutively active in both and the
   variant contrast collapses.

The topology itself is correct — the exported SIF verifies `RESULT: MATCH` against the
intended 112-edge list. The defect is purely in the Boolean semantics of the export.

## Required fix

The five conjunctions must be imposed at the **MaBoSS stage** with `change_maboss_rule`,
immediately after the handoff is loaded and **before any simulation**, then the stored
rules must be read back and confirmed. They cannot be fixed in NeKo, because SIF cannot
express them.

Each corrected rule needs a provenance tag in DECISIONS. Orchestrator recommendation,
for researcher approval:

| Rule | Proposed tag | Justification |
|---|---|---|
| `NEK9 = EML4 & EML4_V3_MT_association` | `literature-derived` | `candidates/EML4_V3_MT_association__NEK9.md` (supported, high) establishes V3-type microtubule association as a required co-input, and `candidates/EML4__NEK9.md` warns that an unqualified `EML4 -> NEK9` edge "would overstate the evidence" in a V1 model |
| `AKT1`, `EGFR`, `ERBB2`, `RAF1` each AND `HSP90AA1` | `literature-derived` | The chaperone-client relationship means the client cannot be active without HSP90, but HSP90 is not sufficient to activate it. The disjunctive reading asserts sufficiency, which no source supports |

These are **not** `fitted-for-dynamics`: they are not tuned against a validation target,
they are the only defensible reading of the chaperone and variant mechanisms. But the
distinction is a researcher call and must be recorded either way.

## Consequence for the stage gate

A NeKo-to-MaBoSS handoff can still be exported, because the handoff carries the topology
and its provenance, not a validated rule set. But **the handoff must not be treated as a
runnable model**: five rules must be corrected on the MaBoSS side first. This should be
recorded as an explicit precondition on the handoff, so a later reader cannot load the
BNET and simulate it believing it implements the specification.
