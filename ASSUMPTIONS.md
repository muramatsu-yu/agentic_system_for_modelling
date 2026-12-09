# Assumptions

Status values: `proposed` (recorded, not usable as scientific support),
`accepted` (explicitly approved by the researcher), `rejected`.

Most assumptions below remain `proposed`. A1-A10 were raised at the specification stage
on 2026-10-27, except A9 and A10 (added 2026-10-28) and A11 (added 2026-11-12). A1 was
`rejected` on 2026-11-11 by decision 19 and is retained for provenance; A11 carries the
operative premise in its place. No assumption has yet been `accepted`.

| ID | Assumption | Evidence | Status | Consequence if false |
|---|---|---|---|---|
| A1 | EML4-ALK V1 signals to RAS/MAPK through GRB2/SOS1 **concentrated in membraneless cytoplasmic granules** rather than exclusively from lipid membranes (ORIGINAL 2026-10-27 wording) | Granule concentration shown for ALK/RET fusions generally (PMID 33848463), but condensation found not to correlate with and not to be required for signalling in a researcher-supplied preprint without PMID (runs/orchestrator/condensate-revision/PREPRINT-NOTE.md) | rejected | Rejected 2026-11-11 (decision 19). No condensate node exists, so a granule requirement cannot be expressed or tested. Superseded by A11, which carries the operative premise
| A2 | V1 protein stability depends on HSP90, via the partial and probably misfolded TAPE beta-propeller domain retained in V1 | Review-level statement (PMID 37149843); needs a primary-source review | proposed | The HSP90 node does not gate fusion activity, and the model loses its stated basis for V1's comparatively high TKI sensitivity |
| A3 | The NEK9-NEK7-Eg5 microtubule axis is not engaged by V1, because V1 does not associate with interphase microtubules; represented by EML4_V3_MT_association OFF in V1 (decision 20) | Axis established as V3-specific and microtubule-dependent (PMID 32184261, PMID 38458397, PMID 39682703); V1 is reported as not microtubule-associated, and Eg5-S1033D expression made V1 cells more mesenchymal (PMID 38458397) | proposed | The EMT/migration readout for V1 is misspecified. Now testable in principle by switching the input `EML4_V3_MT_association` ON (NOT `MT_stabilization`, which decision 20 redefined as a downstream cell state with no outgoing edges), but still untested under the declared validation plan — no criterion covers it |
| A4 | EGF and HRG stimulation provide ALK-independent input to the same downstream pathways and partially sustain proliferation and survival when ALK is inhibited | EGFR-ligand bypass through ERK1/2 and AKT in EML4-ALK cells (PMID 22553343); NRG1/ERBB3 in ALK-inhibitor resistance (PMID 26719536, PMID 28656214) | proposed | Growth-factor conditions produce no rescue; the receptor layer is inert and could be removed. Untested under the declared validation plan |
| A5 | A generic ALK-positive lung adenocarcinoma context is adequate; no single cell line's wiring is required | Decision, not a literature claim. Evidence drawn from mixed lines including H3122 and H2228 | proposed | Line-specific co-mutations (e.g. TP53, PTEN status) change the predicted phenotypes and the model is not comparable to any specific experiment |
| A6 | A Boolean abstraction is sufficient for the stated question; the biophysical properties that distinguish EML4-ALK variants (solid-like vs liquid-like condensates, microtubule binding avidity) can be represented as discrete node states or omitted | Decision, not a literature claim. Variant compartment properties are physical and graded (PMID 37149843) | proposed | Variant-discriminating behaviour cannot be captured in this formalism and the planned cross-model comparison is not meaningful |
| A7 | Later sibling models (V2, V3, non-EML4 partners) will share this model's core topology, so cross-model comparison is valid | Decision, not a literature claim. Nothing in this branch enforces it | proposed | Differences observed between sibling models reflect curation divergence rather than fusion biology |
| A8 | Unsigned OmniPath edges retained in the topology can have a sign assigned by literature review | Decision, not a literature claim | proposed | Unsigned edges cannot be resolved and must be dropped or carried as explicit sign assumptions, changing the final topology |
| A9 | Wild-type ALK receptor biology (ALKAL1/ALKAL2 ligand activation, membrane localisation, receptor dimerisation) is not part of EML4-ALK V1 signalling and must be excluded from the topology even though OmniPath annotates it on the ALK identifier | Decision following from the separate-node representation, 2026-10-28. Fusion is cytoplasmic and constitutively dimerised (PMID 37149843) | proposed | The model simulates a ligand-dependent receptor rather than a constitutive fusion; ALK activity becomes conditional on absent ligands and the untreated baseline of VC1 fails for the wrong reason |
| A10 | Separating EML4 and ALK into two nodes does not introduce physically unavailable states, because the Boolean rules constrain the two moieties to behave as one polypeptide | Decision, not a literature claim, 2026-10-28 | proposed | The model can reach states with one moiety active and the other inactive, which no single fusion protein can occupy, and any attractor depending on such a state is an artefact |
| A11 | EML4-ALK V1 signalling to RAS/MAPK requires active, phosphorylated EML4-ALK and proceeds through GRB2/SOS1; no condensation step is represented. Operative premise replacing the rejected A1 | Adaptor sequestration tracks active fusion rather than condensation (PMID 39488530 plus the preprint note); kinase-dead constructs neither signal nor sequester (PMID 33848463, 34661367) | proposed | If fusion signalling to RAS/MAPK did require a condensation step, the ALK-to-GRB2-to-SOS1 route that carries most of the topology would be missing a necessary condition, and the untreated baseline would overestimate RAS/MAPK output |

## Mechanisms considered but not represented (recorded 2026-11-11, decision 19)

| Mechanism | Why considered | Why not represented | Where the evidence lives |
|---|---|---|---|
| Mesoscale condensation of EML4-ALK (membraneless granules concentrating GRB2/SOS1) | Originally hypothesis H1 and assumption A1; decision 8 created an explicit `Condensate_assembly` node for it | Condensation does not correlate with, and is not required for, downstream Ras-ERK signalling; condensate-free synthetic dimers and constitutively active monomers signal and transform. No node is included | Six candidate reports under `evidence/reports/025c0396-.../candidates/` (`*__Condensate_assembly.md`, `Condensate_assembly__*.md`), supporting PMIDs 33848463, 34661367, 39488530; preprint source note `runs/orchestrator/condensate-revision/PREPRINT-NOTE.md` |
| Adaptor sequestration suppressing RTK-to-RAS signalling while the fusion is active | Reported as real and as the basis of post-TKI RTK resensitisation (PMID 39488530) | Sequestration tracks active fusion, which in this model is the ALK node, so a gate on it is absorbed away: `ALK OR (RTK AND NOT ALK)` equals `ALK OR RTK`. It is therefore dynamically inert in a Boolean model with one node per protein. ALK OFF already ungates RTK signalling, reproducing resensitisation qualitatively | `runs/orchestrator/condensate-revision/gate_identity.py` and `SUMMARY.md` |

Known limitations arising from the above and from decision 23:

- The post-TKI EGF-sensitivity shift (about tenfold, PMID 39488530) is a magnitude
  effect and cannot be represented in a Boolean abstraction. Hypothesis H1 is
  consequently not testable in this model.
- Inhibitor-class differences (notably alectinib increasing foci while blocking
  catalysis) are out of scope while one ALK node carries both catalysis and
  conformation (decision 21).
- The AKT-independent PI3K/PDK1 to S6K1 route (Thr229) is not represented: after the
  audit removals, PIK3CA reaches RPS6KB1 only through AKT1 and MTOR, so an AKT1
  perturbation switches S6K1 fully off although the literature predicts residual
  activity. PDPK1 is deliberately not added (decision 23).

## Further limitations recorded 2026-11-12 (decision 24)

- **MYC to HSP90AA1 is retained on its evidence, but Boolean logic overstates it.** The
  rule carries a MYC-independent basal term (`HSP90AA1 = HSP90AA1 | MYC`) precisely
  because the all-or-none alternative produced an
  `ALK OFF -> MYC OFF -> HSP90 OFF -> EML4-ALK destabilisation` cascade. Screening
  confirms that without the basal term ALK TKI makes the EML4 moiety disappear, which
  would make the "EML4 ON, ALK OFF" drug state of decision 21 unreachable. The real
  transcriptional response is graded and slow; the model must not be read as predicting
  fusion degradation on ALK inhibition.
- **PTEN is not represented** (decision 24). PTEN-loss cannot be simulated without
  reintroducing the node and choosing a non-hard-negation encoding.
- **Caspase-3 feedback onto AKT1, BAD, BCL2 and MCL1 is not represented.** This is a
  **model-scope choice, not a biological claim that these reactions do not occur**
  (researcher, 2026-11-12). They are real execution-phase cleavage events; in a
  memoryless Boolean model they would make any transient caspase pulse irreversible.
  Apoptosis here is therefore commitment without an explicit execution phase.
- **The EGF and heregulin rescue under ALK TKI is all-or-none.** Screening shows a
  complete restoration of survival signalling, whereas the experimental bypass is
  partial. **Researcher position (2026-11-12): acceptable for the current Boolean
  model.** The question of interest is whether bypass signalling can restore the
  pathway at all, not the quantitative magnitude of rescue.
- **ERK, PI3K/AKT and mTOR oscillate** in the untreated baseline rather than settling,
  a consequence of the nested negative feedbacks applied under decision 17.
  **Researcher position (2026-11-12): not a concern in itself.** Given the feedback
  structure, oscillatory or probabilistic activity is expected and is to be evaluated
  properly at the MaBoSS stage.

## Rule-encoding notes that are not biological claims (recorded 2026-11-12)

- **`HSP90AA1 = HSP90AA1 | MYC`.** The self-maintaining term represents
  **MYC-independent basal HSP90 abundance**. It is **not** evidence for, and must not be
  read as, HSP90 positive autoregulation. No reviewed source reports HSP90AA1
  autoregulation; the term exists because HSP90 is an abundant chaperone whose basal
  level is not set by MYC, and because making HSP90AA1 depend solely on MYC produced an
  unsupported fusion-destabilisation cascade under ALK inhibition (see above).

## Graded mechanisms intentionally omitted from the binary model (researcher, 2026-11-13)

These are **model-scope choices, not claims that the mechanisms do not occur**. Each is
biologically supported; none can be represented faithfully in a two-state Boolean node
without introducing an artefact, so each is omitted from both the rules and the
topology rather than encoded as a hard switch.

| Mechanism | Evidence status | Why omitted | Artefact avoided |
|---|---|---|---|
| **MYC → HSP90AA1** (transcriptional induction of HSP90AA1 via a c-Myc site in the proximal promoter, plus indirect FBXL6-mediated stabilisation) | **Supported**, medium confidence: `evidence/reports/025c0396-…/MYC__HSP90AA1.md`, supporting 14724288, 32576198 | HSP90 is abundant and its basal level is not set by MYC. The real contribution is a graded increase on top of a sufficient basal pool, which a binary node cannot express. Encoding it as the sole activator produced an unsupported `ALK OFF → MYC OFF → HSP90 OFF → fusion destabilisation` cascade; encoding it with a self-maintaining term (`HSP90AA1 = HSP90AA1 \| MYC`) introduced an artificial latch and a self-edge with no topological support | Both the destabilisation cascade and the latch |
| **RPS6KB1 ⊣ PIK3CA** (S6K1 attenuates PI3K signalling by phosphorylating IRS1) | **Contradicted as stimulation; supported as damping**: `evidence/reports/025c0396-…/RPS6KB1__PIK3CA.md`, reviewed Boolean role "amplifying/permissive (a damping negative modifier)" | The mechanism runs through IRS1, which is **not a node**, and the reviewed context is insulin/nutrient signalling; whether ALK/ERBB-driven PI3K runs through IRS proteins is not established. As a hard negation it let ERK activity alone switch PI3K off, which the evidence does not support | A hard OFF where only attenuation is supported |

| **AKT1 ⊣ RAF1** (AKT phosphorylates RAF1 at the inhibitory Ser259) | **Supported as existing; graded in strength**: `AKT1__RAF1.r2.md`, context-dependent, medium | A dose titration showed only high-dose IGF-I activated AKT fast and strongly enough to suppress RAF via Ser259, while low-dose stayed fully mitogenic — an explicit activation threshold. EGF-stimulated epithelial and NSCLC cells show sustained **concurrent** ERK and AKT | As a hard negation it made EGF stimulation switch ERK permanently OFF, breaking the A4 bypass |
| **AKT1 ⊣ BRAF** | **Weakly supported**: `AKT1__BRAF.md`, context-dependent, low | SGK inhibits B-Raf more strongly than AKT; AKT prefers FKHR; the effect is multi-site and progressive; the B-Raf-unique site is mainly a PKA site in vivo. AKT is at best a partial, shared modulator | Same ERK-suppression artefact |
| **MYC → BCL2L11** (c-Myc occupies the BIM promoter; direct and constitutive) | **Supported but sensitising, not sufficient**: `MYC__BCL2L11.md`, context-dependent, medium | BIM is constitutively available and restrained rather than induced (`candidates/survival_signalling__BCL2L11.md`, supported, high). Every MYC activator in this topology is itself suppressed by ALK TKI, so a necessary MYC conjunct would force BIM OFF **exactly** under TKI | Would have abolished TKI-induced, BIM-dependent apoptosis — the opposite of the documented mechanism |

`HSP90AA1` is therefore an **input node**: ON under normal conditions, switched OFF to
simulate HSP90 inhibition. It has no incoming edges and no self-edge.

`BCL2L11` has **no activator** and is a de-repression node:
`BCL2L11 = !(AKT1 | BCL2 | MAPK1 | MAPK3 | MCL1)`, the same form already used for BAD.
Direct restraints are ERK1/2 phosphorylation of BIM-EL at Ser69 driving proteasomal
degradation, and sequestration by MCL1/BCL2; the AKT contribution is indirect, via
FOXO3, which is **not** a node in this model.

## Accepted structural features (researcher, 2026-11-13)

- **`PLCG1` is a terminal node with no outgoing edges and this is accepted as-is.** Its
  effectors (PKC, RASGRP, IP3/Ca2+) are not modelled and no readout currently reads it,
  so the PLCγ layer is represented as a receptor-proximal marker rather than a
  signalling route. Recorded in response to scientific review finding L1; it is not a
  defect to be fixed before approval.

## New assumption introduced 2026-11-13 (decision 26)

| ID | Assumption | Evidence | Status | Consequence if false |
|---|---|---|---|---|
| A12 | The BIM de-repression mechanism of targeted-kinase-inhibitor killing, established in **EGFR-mutant** NSCLC, transfers to **ALK-rearranged** NSCLC | TKI kills EGFR-mutant NSCLC through BIM accumulation, BIM knockdown blocks it (PMID 17973572); dominant route is post-translational stabilisation after loss of ERK Ser69 phosphorylation (PMID 25915848, 25432173, 25299770). **No ALK-rearranged primary study was retrieved** | proposed | The modelled apoptotic response to ALK TKI would rest on the wrong effector, and the TKI arm of VC1-r2 would be satisfied for the wrong mechanistic reason |
