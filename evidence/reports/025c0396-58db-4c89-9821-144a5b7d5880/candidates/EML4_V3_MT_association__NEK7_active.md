## Edge: EML4_V3_MT_association -> NEK7_active

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

Mechanism review (not a per-edge sign review). Scope: whether microtubule association of
the EML4-ALK V3 fusion is required for NEK9/NEK7 *catalytic activation*, or principally for
their *localization*, and whether an additional microtubule-association requirement acts
downstream of NEK7 activity on microtubule stabilization. Requested filename
`NEK_activation_vs_localization.md` was rejected by the literature file guard
("edge filename must be source__target[.rN].md"); this report is therefore stored at the
canonical path matching the footer triple, with the same content and scope.

Source access: full text obtained for [39682703] (PMC11639804) and [38458397] (PMC11061729).
For [32184261] the PMC record returned an empty body again, so only the abstract was available.
[12840024], [29899413], [26522158], [21642957] were assessed from abstracts only.

### Evidence summary

- Microtubule association required for NEK activation: **no** (for activation as such), with the
  qualification that in V3 cells microtubule association is the route by which the NEK module is
  engaged in interphase. Constitutively active NEK9 (delta-RCC1) and constitutively active NEK7
  (Y97A) are active and phenotypically competent in cells that contain no EML4-ALK fusion at all
  [32184261, 39682703], and the biochemically defined activation mechanisms of these kinases
  (NEK9 activation-loop phosphorylation by CDK1/PLK1 and autoactivation; NEK7 activation by
  NEK9-CTD binding/induced dimerization, mimicked by the Y97F/Y97A autoinhibition-releasing
  mutation) are microtubule-independent [21642957, 12840024, 26522158]. What the displacement
  experiments in [39682703] actually measure is loss of co-localization and complex assembly plus
  loss of phenotype, not a measured drop in NEK7 catalytic activity; the authors themselves phrase
  microtubule-templated "untimely activation" of NEK7 as a hypothesis.
- Microtubule association required downstream of NEK activation for stabilisation: **no**, on the
  evidence available, and the one genuine downstream requirement found is a different entity.
  Constitutively active NEK7 produces the elongated morphology in HeLa cells without any fusion
  present, and that elongation is unchanged when a microtubule-binding-deficient V3 mutant is
  co-expressed [39682703]; phosphomimetic Eg5-S1033D confers the mesenchymal-like morphology on
  EML4-ALK V1 cells and rescues cell length in NEK7-depleted V3 cells [38458397]. What *is*
  required beyond the fusion's microtubule association is an intact microtubule cytoskeleton and
  Eg5 recruitment/activity [32184261, 38458397, 29899413] — neither of which is the variant
  indicator `EML4_V3_MT_association`.
- Recommended rule: **MT_stabilization = NEK7**. Justification: with `NEK7` read as the active
  kinase state, every experiment in which NEK7 (or upstream NEK9) is constitutively activated
  produces the downstream phenotype with the fusion absent or displaced from microtubules, so
  `& EML4_V3_MT_association` adds no condition the literature supports; and because, in this
  model's topology, `NEK7_active` is reachable only through the V3-microtubule route, the
  conjunction would in any case be a literal duplication of an upstream condition.
- Node reading supported for NEK9 and NEK7 as "active kinase": **partly**. In V3 cells the direct
  measurements are imaging co-localization/recruitment plus genetic dependence (siRNA depletion,
  kinase-dead D179N, Eg5-S1033 phosphomutant rescue) — catalytic activity of NEK9 or NEK7 on
  interphase microtubules in V3 cells was not measured in the accessible text. Activity-state
  semantics are supported directly only by the inducible constitutively active (NEK9 delta-RCC1,
  NEK7 Y97A) and kinase-dead lines and by in vitro activation biochemistry
  [32184261, 39682703, 12840024, 26522158, 21642957].

### Supporting evidence
- PMID 32184261 (DOI: 10.1242/jcs.241505): human NSCLC/epithelial cell models (abstract only; PMC body returned empty). EML4-ALK V3 causes microtubule stabilization, cytoplasmic protrusions and increased migration, and recruits NEK9 and NEK7 to microtubules via the N-terminal EML4 microtubule-binding region. Critically for Q2, constitutive activation of NEK9 — and overexpression of wild-type EML4 — perturbs morphology and accelerates migration in a microtubule-dependent manner that requires NEK7 but not ALK activity, i.e. in cells with no V3 fusion. Direct for the recruitment claim and for NEK7-dependence; the "microtubule-dependent" qualifier concerns microtubule integrity, not fusion association, and the underlying assay could not be read from the abstract.
- PMID 39682703 (DOI: 10.3390/cells13231954): human (U2OS, HeLa, Beas2B), experimental, full text read. Two independent displacement strategies (rapamycin "knocksideways" relocation of FKBP-V3 to mitochondria; double/triple microtubule-binding mutants of V3) reduce V3-microtubule association, dissociate the V3-NEK9-NEK7 complex (NEK9 and Eg5 move to cytoplasm; a majority of NEK7 unexpectedly stays bound to V3, indicating a NEK9-independent NEK7-V3 interaction) and reverse the elongated morphology and migration/invasion phenotypes. For Q3: doxycycline-inducible constitutively active YFP-NEK7 (Y97A) cells are elongated with no fusion present (protrusion 43.5 um, total 83.6 um vs 26.2/59.8 um uninduced), and this elongation is statistically unchanged by co-expression of wild-type or triple-mutant (microtubule-binding-deficient) V3; conversely kinase-dead YFP-NEK7 (D179N) cells fail to elongate even with wild-type V3. Direct. Limitation: readouts are morphology/migration, not acetylated tubulin, and NEK7 catalytic activity was not assayed after displacement.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): human BEAS-2B EML4-ALK V1/V3 lines, experimental, full text read. Eg5/KIF11 is recruited to interphase microtubules in V3 but not V1 cells in a NEK7-dependent manner; NEK7 depletion shortens cells and loses Eg5 recruitment; phosphomimetic Eg5-S1033D rescues cell length in NEK7-depleted V3 cells, and Eg5-S1033D alone makes V1 cells (which lack the V3 microtubule-associated configuration) more mesenchymal. Also states that constitutively active NEK9 and NEK7 mutants induce similar phenotypes in the absence of EML4-ALK V3, and explicitly leaves open whether NEK7 phosphorylation of Eg5 drives microtubule stabilization. Direct for the NEK7->Eg5->morphology arm; relevant to Q4.
- PMID 12840024 (DOI: 10.1074/jbc.M303663200): human/mouse recombinant proteins and cell lines, in vitro biochemistry. Nek9/Nercc1 directly phosphorylates the Nek6 activation loop (Ser206) with 20-25-fold activation, and activates Nek7 in vitro in the same manner; activation is reconstituted with purified proteins, i.e. without microtubules. Indirect for the EML4-ALK context, direct for the activation mechanism underlying the "active kinase" node reading.
- PMID 26522158 (DOI: 10.1038/ncomms9771): human proteins, structural/biochemical. Nek7 is autoinhibited by Tyr97 and activated by Nek9-CTD binding and induced back-to-back dimerization; the Tyr97-to-Phe mutation raises Nek7 activity independently of Nek9. This establishes that the Y97 substitution used as "constitutively active NEK7" releases autoinhibition cell-autonomously and provides the mechanistic basis for activation occurring off microtubules. Indirect for the fusion context; abstract only.
- PMID 21642957 (DOI: 10.1038/emboj.2011.179): human cells (HeLa), experimental. Nek9 is activated by sequential CDK1 and Plk1 phosphorylation at prophase centrosomes, and acts through Nek6/7 and Eg5-Ser1033. Shows a physiological NEK9 activation route that has nothing to do with EML4 or interphase microtubule association. Indirect; abstract only.
- PMID 29899413 (DOI: 10.1038/s41467-018-04706-7): mouse/rat neurons and cell lines, experimental. NEK7 kinase activity is required for dendrite growth and branching, acting in part by phosphorylating Eg5/KIF11 and promoting its accumulation on distal dendritic microtubules, where Eg5 stabilizes microtubules independently of motor activity. Supports NEK7 activity as sufficient to drive Eg5-dependent microtubule stabilization in a cell type with no EML4-ALK fusion at all. Indirect (different organism and cell type); abstract only.

### Conflicting or context-specific evidence
- The two bodies of evidence pull in different directions about what the fusion's microtubule association does. In V3-expressing cells, removing V3 from microtubules abolishes the morphology and migration phenotypes [39682703], which at first sight supports a standing microtubule requirement; but in those same cells the NEK module has no other activator, so loss of phenotype is equally consistent with loss of NEK activation. The decisive contrast is the constitutively active mutants, where the phenotype appears with no fusion present [32184261, 39682703, 38458397].
- Partial dissociation: after knocksideways most NEK7 remains bound to V3 on mitochondria while NEK9 and Eg5 leave [39682703]. The phenotype is nonetheless lost. That is incompatible with "NEK7 simply follows the fusion" and suggests the relevant variable is where the active complex acts (on microtubules), or NEK9-dependent activation, rather than NEK7-fusion binding per se. This is the strongest residual argument for a location requirement, and it is not resolved by activity measurements.
- Context mismatch on microtubule integrity: the constitutively active NEK9 phenotype is reported as microtubule-dependent [32184261]. In Boolean terms this is a dependency on an intact microtubule cytoskeleton, a condition that is ON in both V1 and V3 cells, not on `EML4_V3_MT_association`, which is OFF in V1 by definition.
- Readout mismatch for Q4: acetylated-tubulin/microtubule stabilization was demonstrated in V3 cells [32184261], but the constitutively active NEK7 and displacement experiments scored cell length, protrusions and migration [39682703], and [38458397] states that the contribution of NEK7-mediated Eg5 phosphorylation to microtubule stabilization remains to be established. Sufficiency of NEK7 activity for the stabilization readout specifically is therefore extrapolated, strongest from the neuronal Eg5 work [29899413].
- Migration and morphology dissociate downstream: Eg5-S1033 phosphorylation is required for the elongated morphology but migration was reported as independent of it [38458397]. A single `MT_stabilization` node cannot carry both arms.

### Excluded references
- PMID 22818914 (DOI: 10.1016/j.cub.2012.06.027): off-topic for this question — Nek9 phosphorylation of NEDD1 drives gamma-tubulin recruitment to mitotic centrosomes explicitly independently of Nek6/Nek7, so it speaks to neither the NEK7 activation requirement nor interphase microtubule stabilization.

### Open questions for researcher judgment
- No accessible study measures NEK9 or NEK7 catalytic activity (activation-loop phosphorylation or substrate phosphorylation) in V3 cells before versus after displacement from microtubules. Until that exists, "microtubule association is only localization" is an inference from the constitutively active mutants, not a direct measurement.
- Whether a constitutively active NEK7 raises acetylated tubulin / nocodazole resistance in the absence of the fusion is, as far as the retrieved text shows, untested; only morphology and migration were scored.
- The NEK9-independent NEK7-V3 interaction [39682703] is new and unexplained. If NEK7 has a fusion-binding function distinct from its kinase activity, a single `NEK7_active` node may be conflating two states.
- If the researcher wants the nocodazole/microtubule-integrity result represented, that argues for an explicit microtubule-integrity (or Eg5) node, not for reusing the variant indicator `EML4_V3_MT_association`, which would also wrongly force the model to predict no stabilization in any constitutively-active-NEK scenario.
- Whether `MT_stabilization` is intended to represent acetylated tubulin specifically or the composite V3 phenotype (stabilization + elongation + migration) changes which of the above constraints apply; the literature separates these readouts.

```yaml
{
  "verdict": "context-dependent",
  "interaction_type": "activation",
  "confidence": "medium",
  "supporting_pmids": ["32184261", "39682703", "38458397", "12840024", "26522158", "21642957", "29899413"],
  "excluded_pmids": ["22818914"],
  "edge": ["EML4_V3_MT_association", "candidate", "NEK7_active"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
