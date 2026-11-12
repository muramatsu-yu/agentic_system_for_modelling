# Condensate representation, revised after the researcher-supplied preprint — proposal only

Date: 2026-11-11. Orchestrator-authored. Candidate NeKo session
`a04af94a-5f64-4857-913d-6d4ca69d2626` is unchanged. Nothing applied.

Supersedes section 1 of `../manual-nodes-review/SUMMARY.md`. Source and status caveats
for the preprint: `PREPRINT-NOTE.md` (no PMID; cannot be a `supporting_pmid`).

Researcher direction (2026-11-11): do not use `Condensate_assembly` as a positive
requirement for ALK→RAS; do not add `Condensate_assembly → SOS1` for that purpose.
Keep RTK→RAS suppression by sequestration under consideration, but reconsider whether
to attribute it to the mesoscale condensate or to adaptor sequestration by active
EML4-ALK.

## What changed in the evidence

The PubMed-indexed reports already written stay valid for what they measured: EML4
trimerisation plus an active ALK conformation drive foci (33848463, 34661367), GRB2 is
needed for foci (33848463), and adapters are released on ALK inhibition (39488530).

The preprint reinterprets which state is causal for signalling:
- Condensation and pERK do not correlate; ERK is strongest in diffuse cells.
- Raising condensation by two independent methods does not raise pERK.
- Integrated pALK is larger in the diffuse phase and tracks pERK.
- After crizotinib, ERK decays with the fast diffuse-GRB2 pool (t½ ≈ 3.7 vs 3.9 min),
  not with condensate-associated GRB2 (t½ ≈ 13 min).
- A synthetic ALK dimer, and even a constitutively active monomer, signal and transform
  without forming condensates. Kinase-dead constructs do neither.
- **Sequestration tracks active fusion, not condensation:** the cytoplasmic/nuclear
  GRB2 ratio is comparable in low- and high-condensation cells, and the
  condensate-free active monomer also sequesters GRB2 while kinase-dead does not.

Consequence: condensation is a correlate of the active fusion, not a required
signalling platform. Sequestration is real but is caused by active, GRB2-bound fusion.

## Decisive logic result

With `EML4 → ALK` and the A10 one-polypeptide coupling, "active fusion" is the ALK
node. Gating the RTK-driven adaptor terms on that state is **absorbed away**:

`GRB2 = ALK | (RTK & !S)` with `S ≡ ALK` is identical to `GRB2 = ALK | RTK`
`SOS1 = GRB2 & (ALK | (RTK & !S))` is identical to `GRB2 & (ALK | RTK)`

Verified by exhaustive enumeration in `gate_identity.py` (output
`gate-identity-output.txt`). This is a Boolean identity check, not a simulation and not
a validator result. The same check shows a gate node that is **independent** of ALK
does change the function.

So an explicit sequestration gate changes Boolean behaviour only if the sequestering
state can outlive ALK activity or occur without it. The preprint argues against both:
kinase-dead does not sequester, and ERK follows the fast pool. A slow condensate node
would introduce exactly the ~13 min delay the kinetics rule out.

## Options

| # | Representation | Node count | Effect in Boolean state space | Assessment |
|---|---|---|---|---|
| 1 | Rename and redefine the node, e.g. `Fusion_adaptor_capture` = `EML4 & ALK`; its only output is a gate on the RTK→GRB2/SOS1 terms | +1 | Same fixed points as option 3; transients differ by the node's own update step | Honest to the new evidence and **perturbable**: the sequestration hypothesis can be switched off in silico while ALK stays ON. Costs a node whose state copies ALK; its rates must be fast, which needs approval |
| 2 | No node; write `& !ALK` directly into the RTK terms | 0 | Strictly identical to option 3 | Documents intent in rule text only; cannot be perturbed separately. Little reason to prefer it over 3 |
| 3 | No node, no gate; record sequestration in ASSUMPTIONS as represented-implicitly | 0 | Baseline | Simplest and fully defensible: ALK OFF already ungates RTK signalling, which reproduces resensitisation qualitatively |
| 4 | Keep a mesoscale condensate node as a non-signalling marker | +1 | None | Dead node; no readout uses it. Not recommended |

**Recommendation: option 1 if you want H1 to remain testable, otherwise option 3.**
Option 1 is the only one that keeps an in-silico handle on the sequestration
hypothesis. If H1 is withdrawn as a hypothesis, option 3 is the cleaner model.

Under either option, `Condensate_assembly → SOS1` is dropped, as you directed, and
condensation per se leaves the topology.

## Naming

If a node is kept, `Condensate_assembly` is the wrong name: it asserts the mesoscale
structure the preprint finds dispensable. Better names, in order of preference:
`Fusion_adaptor_capture`, `Adaptor_sequestration`, `Active_fusion_assembly`. The
definition should read: "GRB2/SOS1 adaptor pool captured by active, phosphorylated
EML4-ALK, in both diffuse and condensed compartments; not mesoscale condensation."

## Knock-on changes requiring a researcher decision

1. **MODEL_SPEC H1** currently reads that V1 signalling to RAS/MAPK proceeds through
   GRB2/SOS1 *concentrated in membraneless granules*. The granule-concentration clause
   is contradicted. H1 should be restated as adaptor capture by active fusion, or
   withdrawn.
2. **ASSUMPTIONS A1** carries the same granule claim and should be marked `rejected`
   or rewritten; its stated consequence-if-false ("the node is a redundant intermediate;
   wire RAS directly from GRB2/SOS1") is close to what the preprint now supports.
3. **Decision 8** named `Condensate_assembly` as an explicit node with a specific
   meaning. Renaming or dropping it supersedes that decision.
4. The six existing candidate reports stay as immutable evidence. If a renamed node is
   adopted, it needs its own candidate reports under the new name (write-once; new
   files, never overwrites). The preprint cannot appear in `supporting_pmids`, so such a
   report would rest on 39488530 plus this orchestrator note.
5. A1's sibling-model rationale (A7) is unaffected: V2/V3 siblings differ in
   condensation propensity but, on this evidence, not in the signalling mechanism.
