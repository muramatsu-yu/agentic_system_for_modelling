# MT axis: how to keep it inactive in V1 — revised proposal

Date: 2026-11-11. Orchestrator-authored. Candidate session unchanged; nothing applied.
Supersedes the "V1 switch" part of section 2 of `../manual-nodes-review/SUMMARY.md`.
The causal chain and the per-edge verdicts in that document are unchanged.

Researcher direction (2026-11-11): do not assume ALK kinase activity → NEK9; the
V3-specific EML4 microtubule association and NEK9/NEK7 recruitment are
ALK-activity-independent. Decide whether a variant-specific Boolean rule is cleaner
than a separate V3 input node; either is acceptable if dynamically equivalent, but the
biological meaning must be explicit.

## ALK independence

Confirmed by the reviewed evidence and respected in every option below: **no ALK term
appears in the NEK9 rule.** Constitutive NEK9 activation perturbs morphology and
accelerates migration in a microtubule-dependent manner that does not require ALK
activity (32184261), and knocksideways displacement of V3 from microtubules reverses
the phenotypes without touching ALK (39682703). The axis is therefore not switched off
by ALK TKI, which is the point of including it: it explains why a V3 sibling would keep
a migratory phenotype under TKI.

## The problem

In the two-node design EML4 is ON in V1, because it drives ALK via `EML4 → ALK`. A bare
`EML4 → NEK9` edge would therefore fire the axis in V1, which contradicts H3 and the
evidence that V1 does not associate with interphase microtubules (38458397, 35656694).

## Options compared

`nek9_switch.py` (output `nek9-switch-output.txt`) enumerates the NEK9 sub-rule. It is a
logic check, not a simulation and not a validator result.

| # | Implementation | V1 behaviour | Robustness | Cross-variant |
|---|---|---|---|---|
| a | NEK9 a source node, no incoming edge, declared initial state OFF | OFF only if the initial state is declared OFF | **Fragile: latches.** Rule `NEK9 = NEK9` keeps whatever value it starts with, so any trajectory starting NEK9 ON keeps the axis ON for ever in V1 | V3 sibling needs an added edge: a topology difference |
| b | Variant-indicator input `EML4_V3_MT_association`; keep the edge `EML4 → NEK9` gated: **`NEK9 = EML4 & EML4_V3_MT_association`** | Always OFF regardless of initial value | Robust | V1 and V3 share one topology and differ **only by the input's value** |
| d | Variant-specific constant rule `NEK9 = 0` in the V1 model | Always OFF | Robust | V3 sibling needs a different rule and an added edge |

All three give the same V1 trajectories **provided** initial states are declared
correctly, so they satisfy the researcher's dynamic-equivalence condition. They differ
in robustness and in what a sibling model has to change.

## Recommendation: option b

This is simultaneously the "variant-specific Boolean rule" and the "separate V3 input
node" framing. The two coincide: the rule `NEK9 = EML4 & EML4_V3_MT_association` **is**
the variant-specific rule, and the input node is what makes the variant explicit rather
than hidden in a hand-edited constant.

Reasons to prefer it:
1. No latching hazard. Option (a) silently depends on the initial state; a wrong or
   uniform initial condition activates the migration axis in V1.
2. It keeps `EML4` in the rule, so the axis switches off correctly with the fusion.
   Under HSP90 inhibition in a V3 sibling, `EML4 → 0` drives `NEK9 → 0`, which a pure
   input node would not do. Verified in the output above.
3. It preserves the decision-8 / A7 rationale: siblings differ by an input value, not
   by curation.
4. The migration axis remains simulable in V1 as an explicit perturbation (set the
   input ON, or NEK7/Eg5 ON) to test H3.

Biological meaning to record verbatim with the node:
> `EML4_V3_MT_association` — the fusion's N-terminal EML4 fragment retains the
> microtubule-binding region (trimerisation domain plus basic region) and is associated
> with interphase microtubules. A structural property of the breakpoint, constant per
> variant. OFF in V1, ON in V3. ALK-activity-independent.

## Resulting NEK-axis topology (proposal)

| Edge | Sign | Provenance | Note |
|---|---|---|---|
| `EML4_V3_MT_association → NEK9` | + | manual-literature | variant gate; OFF in V1 |
| `EML4 → NEK9` | + | manual-literature | AND-combined with the gate |
| `NEK9 → NEK7` | + | database-default | keep (supported, high) |
| `NEK7 → KIF11` | + | database-default | keep (supported, high; Eg5 S1033) |
| `NEK7 → MT_stabilization` | + | manual-literature | stabilisation claim is abstract-only (32184261) |
| `PTEN → KIF11` | — | — | **remove**: mitotic-spindle-specific (27492783) |

Not proposed: `MT_stabilization → NEK9` (contradicted), `KIF11 → MT_stabilization`
(insufficient), `EML4 → MT_stabilization` (redundant), and the NEK6/7 ⊣ EML4 negative
feedback (31409757; interphase relevance unestablished).

`MT_stabilization` must be redefined as "microtubule stabilisation, a cell state
downstream of NEK7" rather than decision 8's "EML4 microtubule association" — the
evidence splits those into an upstream V3 structural property and a downstream state.

Open cost: option b adds a second manual non-gene node. Decision 12's edited-SIF route
covers it, and it needs its own candidate evidence report before entering the topology.
