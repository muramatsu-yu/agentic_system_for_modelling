## Edge: EML4 -> MT_stabilization

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

Candidate-edge review (manual node cluster MT_stabilization / NEK9-NEK7-Eg5 axis). Literal queued edge: [EML4, candidate, MT_stabilization]. Claim under test: direct microtubule stabilisation by the microtubule-bound fusion, independent of the NEK kinases. Source access: full text for Papageorgiou 2024 and Pashley 2024; abstract only for O'Regan 2020 (empty PMC body), Lucken 2022, Adib 2019, Pollmann 2006 and Richards 2015.

### Evidence summary
Wild-type EML4 is a genuine microtubule-stabilising MAP, so a NEK-independent arm from EML4 to microtubule stabilisation exists in principle: EML4 knockdown remodels the interphase microtubule network (Pollmann 2006), EML4 binds the acidic tubulin C-terminal tails through its basic N-terminal domain and promotes microtubule stability, with a non-phosphorylatable S144A/S146A mutant increasing microtubule stability and disturbing chromosome congression (Adib 2019), and Lucken 2022 states explicitly that wild-type EML4 is a microtubule-stabilising protein and shows that EML4-ALK V3, but not V1, localises to spindle microtubules and hyperstabilises kinetochore fibres in mitosis. For the interphase phenotype that matters to this model, however, the attribution differs: O'Regan 2020 frames V3-driven microtubule stabilisation (increased acetylated tubulin) as occurring *through* NEK9 and NEK7, and NEK9 or NEK7 depletion reversed the V3 phenotypes, so a parallel EML4-direct interphase stabilisation edge is not independently demonstrated. Crucially, any fusion-borne stabilisation requires the fusion to be on microtubules, which among common variants is V3-only; endogenous wild-type EML4 is present in V1 cells too and is best treated as a constitutive background rather than a model edge from the fusion node.
Proposed sign for the model: activation, but optional/redundant — defensible only as a V3-gated parallel arm; omitting it loses little because the NEK-dependent path already carries the stabilisation phenotype.
Directness: direct for wild-type EML4 as a MAP (tubulin binding shown structurally and by sedimentation); not separately demonstrated for the fusion in interphase independent of NEK9/NEK7.
Variant specificity: V3-specific for the fusion (V1 is not on interphase or spindle microtubules); generic for endogenous EML4.
Status in V1 base model: omit — in V1 the fusion does not reach microtubules, and endogenous EML4 MAP activity is a constitutive background, not an EML4-ALK-driven edge.

### Supporting evidence
- PMID 16890222 (DOI: 10.1016/j.yexcr.2006.06.035): human HeLa cells; experimental; abstract only. EML4 co-sediments with in vitro polymerised microtubules and fully co-localises with the interphase microtubule array; residues 1-249 are essential for microtubule association, and siRNA knockdown produced a completely altered microtubule network. Direct for EML4 as a microtubule-network-shaping MAP; does not address acetylated tubulin or the fusion.
- PMID 31409757 (DOI: 10.1126/scisignal.aaw2939): human HeLa and HEK293 cells plus cryo-EM reconstruction; experimental; abstract only. EML4 is described as a microtubule-associated protein that promotes microtubule stability; its basic N-terminal domain binds the acidic alpha/beta-tubulin C-terminal tails, and an S144A/S146A mutant that cannot be phosphorylated bound mitotic microtubules inappropriately and increased their stability. Direct mechanistic support for an EML4 -> stabilisation relation.
- PMID 35656694 (DOI: 10.1158/1541-7786.MCR-21-1010): isogenic Beas-2B:V1/V3 and patient lines H3122 (V1) and H2228 (V3); experimental; abstract only. EML4-ALK V3 but not V1 localises to spindle microtubules and produces hyperstabilised K-fibres with congression and segregation errors; the authors state that wild-type EML4 is a microtubule-stabilising protein. Direct for fusion-borne stabilisation, but in mitosis rather than the interphase context of this model.
- PMID 25740311 (DOI: 10.1042/BJ20150039): human cells plus crystallography; experimental; abstract only. Microtubule association of EML proteins and of EML4-ALK V3 requires the N-terminal trimerisation domain together with the basic region, so only V3 among the fusions examined reaches microtubules. Supports the gating condition for any fusion-borne stabilisation.

### Conflicting or context-specific evidence
- PMID 32184261 (DOI: 10.1242/jcs.241505): abstract only; reviewed and not counted as support for a NEK-independent edge. V3-driven microtubule stabilisation is attributed to NEK9 and NEK7 ("promotes microtubule stabilization through NEK9 and NEK7"), which argues that the interphase stabilisation phenotype is routed through the kinases rather than by EML4 directly.
- PMID 39682703 (DOI: 10.3390/cells13231954): full text; reviewed and not counted as support. Stabilised microtubules (increased acetylated tubulin) are reported as a property of cells carrying the V3-NEK9-NEK7 complex, and displacing V3 from microtubules dismantles the complex; the paper does not isolate an EML4-direct, NEK-independent stabilisation component.
- The mitotic hyperstabilisation result and the interphase acetylated-tubulin phenotype are different assays in different cell-cycle states; a single Boolean MT_stabilization node conflates them.

### Excluded references
- none

### Open questions for researcher judgment
- Does MT_stabilization in this model mean the interphase acetylated-tubulin/nocodazole-resistance phenotype (NEK-routed) or any microtubule stabilisation including mitotic K-fibre hyperstabilisation (EML4-direct)? The answer decides whether this edge is needed at all.
- Is endogenous wild-type EML4 MAP activity meant to be represented by the EML4 node, or does that node stand only for the fusion's partner function? Only in the former reading is a constitutive EML4 -> MT_stabilization edge defensible.
- No study isolates fusion-borne stabilisation in interphase with NEK9/NEK7 depleted, which is the experiment that would settle this edge.

```yaml
{"verdict":"context-dependent","interaction_type":"activation","confidence":"medium","supporting_pmids":["16890222","31409757","35656694","25740311"],"excluded_pmids":[],"edge":["EML4","candidate","MT_stabilization"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
