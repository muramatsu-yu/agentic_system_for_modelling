# Independent scientific review — topology stage, EML4-ALK V1

Orchestrator transcription of the `scientific-reviewer` subagent's returned report
(that agent has Read/Grep/Glob only and cannot write files). Verbatim in substance;
finding IDs, severities, evidence paths and the recommendation are reproduced exactly.

Session reviewed: `81cb64aa-9188-4aa3-b5ce-8257ac6c2209`, network
`2874b546-5701-494c-b398-1213866608fd`, state 1 (38 nodes / 117 edges).
Date: 2026-11-12.

## Recommendation: revision_required

"All five blocking findings are corrections to durable records or one researcher
decision; none requires rebuilding the NeKo state. The 117-edge topology itself is, in
my judgement, structurally and biologically serviceable once they are recorded."

## Checks

C1 four declared layers present — pass with caveat (Eg5 step bypassed F5; PLCγ inert L1).
C2 receptor layer supports EGF/HRG — pass.
C3 no out-of-scope content (no condensate node, no PTEN, no ALK_TKI node, no wild-type
   ALK receptor biology; ALK's only incoming edge is EML4→ALK, so A9 honoured) — pass.
C4 three inputs as claimed — pass structurally, but HSP90AA1 is a de facto fourth input (L14).
C5 terminal nodes as claimed — pass.
C6 edge-count arithmetic reconciles (129 keep − 18 + 3 flips + 3 new = 117) — pass.
C7 provenance tags correct — FAIL (partial): the two new non-gene edges carry no
   explicit tag in DECISIONS (L11).
C8 manual non-gene nodes each have a candidate report — pass.
C9 conclusions not stronger than sources, manual-node edges — pass.
C10 conclusions not stronger than sources, HSP90/fusion — FAIL (partial) (L6).
C11 removal policy 1, reviewed-not-supported (26) — pass.
C12 removal policy 2, unreferenced-flag (18) — pass.
C13 removal policy 3, mechanistic shortcut (75) and the self-criticism — pass with one
    asymmetry: the caveat IS honoured (semantic triage first, 41/74 zero-reference,
    four exception candidates independently reviewed and all failed, and the
    orchestrator recorded that the structural test flags 106/135 retained edges). The
    asymmetry is F5.
C14 no removal silently deleted an independent mechanism — pass.
C15 A1 rejected / H1 withdrawn coherent — FAIL: topology coherent, records not (F2, F3).
C16 H3 coherent — pass with gate (L9).
C17 limitations recorded honestly — pass, materially; further items unrecorded
    (L1, L2, L6, L12, L13, L14).
C18 apoptosis module coherent after the caspase back-edge removals — pass (L12 residual).
C19 VALIDATION_PLAN usable — UNVERIFIED: VC1 names EML4_ALK_V1 and ALK_TKI, neither of
    which exists; the re-reading is recorded but VALIDATION_PLAN itself is unchanged.
C20 node set recorded in the declared source of truth — FAIL (F1).
C21 stage claim matches evidence base — FAIL (F4).
C22 evidence report count as stated — unverified (L15).

## Blocking findings

**F1 — DATA_DICTIONARY.md is empty while the stage claims completion.** High.
MODEL_SPEC §Entities says the final node set "is recorded in DATA_DICTIONARY.md"; the
file holds only a header. Three node *meanings* are flagged unresolved in the very
reports that justify them: what `MT_stabilization` denotes (acetylated tubulin vs
mesenchymal morphology — only the latter is firmly NEK7-dependent in full-text-verified
work); what `NEK9` denotes (recruited-to-microtubules vs catalytically active — high vs
medium confidence respectively); and that assigning pan-HSP90 inhibitor results to
`HSP90AA1` is "a modelling convention, not a literature finding". Rules and readouts
would otherwise be written over nodes whose referent is undecided.

**F2 — ASSUMPTIONS A1 is self-contradictory.** High. The row's text is the post-d19
revised operative premise, but its Status is `rejected`, which ASSUMPTIONS defines as
unusable. The premise the largest part of the topology encodes therefore has no
non-rejected assumption record. Fix: split into the original (rejected) and a new row
carrying the revised statement with its own status.

**F3 — MODEL_SPEC and CURRENT_STATE still declare condensate assembly in scope.**
Medium-high. MODEL_SPEC line 28 in-scope table and CURRENT_STATE line 8 objective, vs
d19 withdrawal and zero condensate nodes in the SIF.

**F4 — "complete, evidence-backed topology" overstates the evidence base.** Medium-high.
Roughly 32 of 117 edges carry a dedicated report or manual-literature provenance;
roughly 85 rest on OmniPath annotation alone. Legitimate under d5/d15, but the summary
read in isolation implies edge-by-edge literature backing that was deliberately not
performed.

**F5 — the NEK/Eg5 layer bypasses its own modelled Eg5 intermediate.** Medium-high.
The clearest supporting PMID for `NEK7→MT_stabilization` (29899413) acts *through* Eg5,
and the report grades directness as indirect. KIF11 has zero outgoing edges, so
`NEK7→MT_stabilization` is exactly what the standing shortcut policy (d22) defines as
removable. Consequences: the policy was applied asymmetrically; `KIF11` and
`MT_stabilization` are both exactly `NEK7`, so the four-node axis carries a single bit;
A3's cited Eg5-S1033D result cannot be represented; MODEL_SPEC presents a four-step
mechanism where the topology implements two. Researcher decision: record the bypass
explicitly, or put `MT_stabilization` downstream of `KIF11` (which requires revisiting
`candidates/KIF11__MT_stabilization.md`, currently "insufficient", and a new decision).

## Non-blocking limitations

L1 PLCG1 is a dead end and the declared PLCγ layer is inert; `GRB2→PLCG1` is also
   mechanistically doubtful.
L2 the `HSP90AA1 = HSP90AA1 | MYC` basal term is a regulator with no topological
   support (no self-edge in the SIF), which CLAUDE.md's refinement rule does not
   permit; and with a self-term plus ON initial state, `MYC→HSP90AA1` can never change
   HSP90AA1 — rule-inert by the same criterion d24(e) used to delete nine edges.
L3 the fusion-expression positive loop d18 avoided is reinstated via
   MYC→HSP90AA1→EML4→ALK→…→MYC.
L4 `RPS6KB1 ⊣ PIK3CA`: mechanism is IRS1 serine phosphorylation and IRS1 is not a node;
   context is insulin/nutrient signalling; reviewed Boolean role is damping, yet the
   rule encodes a hard sufficient negation. Its own report left keep/remove to the
   researcher and DECISIONS has not answered. Plausibly the proximate cause of the
   baseline PI3K/AKT/mTOR oscillation.
L5 `MYC→BCL2L11` retained as "sensitising, non-sufficient" (d24g) but encoded as a
   necessary conjunct, reintroducing the not-sufficient≠necessary error.
L6 HSP90/fusion V1-specificity rests only on review 37149843, which is an *excluded*
   reference in that report; and supporting PMID 11888936 is counter-evidence to
   routing the dependence through EML4, which also undercuts d18's sibling-model claim.
L7 A3's consequence text is stale (names MT_stabilization as the H3 switch).
L8 ASSUMPTIONS preamble "No assumption below has been accepted … all raised 2026-10-27"
   is false.
L9 the NEK9 AND gate is the only thing keeping H3 true in V1 and is not in the artifact;
   an OR-combining BNET export would silently falsify H3.
L10 DECISIONS has no ID column and citations do not match row order.
L11 provenance tag missing in DECISIONS for the two new non-gene edges.
L12 apoptosis module: MCL1 acts only via BIM sequestration; no MOMP/apoptosome layer;
    three mutual-inhibition pairs risk artifactual bistability.
L13 the PTEN/PIP3 reasoning is circular and the resulting gap (no lipid-level negative
    regulation of PI3K at all) is not stated.
L14 no fusion-presence input; the whole network's activity rests on an initial-state
    choice; MODEL_SPEC's Inputs table lists five inputs while the topology has three
    roots plus HSP90AA1 as a de facto fourth.
L15 evidence-report count discrepancy (83 vs 140).
L16 accepted as already honestly recorded: PDK1/S6K1 loss, all-or-none rescue, baseline
    oscillation, caspase scope framing, MAP2K1→STAT3 identifier risk (edge absent),
    retracted PMID in excluded references only.

## Readiness

Not yet. With F1–F5 corrected the topology is fit for Boolean rule construction. It is
NOT fit for a MaBoSS handoff until additionally: VC1 is rewritten in VALIDATION_PLAN
itself; the four readouts are defined with rules, rates, initial probabilities and an
exclusivity proof; the NEK9 AND gate is verified in the generated BNET; the HSP90AA1
self-term/input question is settled; and initial states and the input set are declared.

## Researcher decisions required

1. F1 node semantics: what `MT_stabilization`, `NEK9` and `HSP90AA1` denote.
2. F5: accept the Eg5 bypass as a recorded limitation, or revisit `KIF11→MT_stabilization`.
3. L1: declare a readout that reads PLCG1, or accept it as an inert marker node.
4. L2: `HSP90AA1` as a clamped input (dropping MYC→HSP90AA1), or a dynamic node with an
   explicit self-edge.
5. L4: keep or remove `RPS6KB1 ⊣ PIK3CA`.

## Scope note (reviewer's own)

Bounded to the topology stage. Absence of further findings is not a statement that the
model, its future rules, readouts or predictions are valid. No part of this review
authorizes a stage transition, an export, or acceptance of any assumption. Hashes,
script re-execution, contract pass status, invocation/capture integrity and the
isolation guard were outside this reviewer's scope.
