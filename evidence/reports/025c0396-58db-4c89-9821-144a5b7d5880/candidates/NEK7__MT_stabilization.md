## Edge: NEK7 -> MT_stabilization

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

Candidate-edge review (manual node cluster MT_stabilization / NEK9-NEK7-Eg5 axis). Literal queued edge: [NEK7, candidate, MT_stabilization]. Source access: full text for Papageorgiou 2024 and Pashley 2024; abstract only for O'Regan 2020 (PMC body empty), Adib 2019 and Freixo 2018.

### Evidence summary
In the EML4-ALK V3 setting NEK7 sits immediately upstream of the phenotypes attributed to microtubule stabilisation, and the only explicit statement that stabilisation itself is NEK-dependent comes from O'Regan 2020, whose title and abstract state that V3 promotes microtubule stabilisation through NEK9 and NEK7; the full text of that paper could not be retrieved, so the acetylated-tubulin experiment behind this claim was not read. Papageorgiou 2024 (full text) confirms the surrounding chain — cells carrying the V3-NEK9-NEK7 complex show stabilised microtubules evidenced by increased acetylated tubulin, constitutively active NEK7 produces the elongated morphology even when V3 is kept off microtubules, and kinase-dead NEK7 blocks it — but the phenotypes it re-tests are morphology, migration and invasion rather than stabilisation markers. Pashley 2024 (full text) explicitly leaves open whether NEK7-dependent Eg5 phosphorylation contributes to microtubule stabilisation. Independent support that NEK7 can stabilise microtubules comes from neurons, where NEK7 acts through Eg5 to stabilise dendritic microtubules. Against this sits a well-supported opposite-sign arm: NEK6/NEK7 phosphorylate EML4 at S144/S146, reducing its microtubule affinity, and constitutive NEK6 or NEK7 activation reduced EML4 association with *interphase* microtubules (Adib 2019); the phosphomimetic V3 mutants used by Papageorgiou 2024 are at these very sites and lose microtubule binding and the V3 phenotypes.
Proposed sign for the model: activation (NEK7 active -> MT_stabilization ON) within the V3 microtubule-complex context, with an acknowledged inhibitory feedback onto EML4 microtubule binding that is not represented by this edge.
Directness: indirect — the demonstrated NEK7 substrate relevant here is Eg5, and stabilisation is a downstream cell-state readout; NEK7 has not been shown to stabilise microtubules by acting on tubulin itself.
Variant specificity: generic for NEK7 -> Eg5 signalling; V3-specific for the interphase activation of NEK7 that makes this edge operative in NSCLC cells.
Status in V1 base model: present-but-inactive — keep the edge, but with the EML4(V3-microtubule) -> NEK9 input OFF in V1 NEK7 is not constitutively activated on interphase microtubules, so the arm does not fire.

### Supporting evidence
- PMID 32184261 (DOI: 10.1242/jcs.241505): human NSCLC and bronchial epithelial cell models; experimental; abstract only (full text unavailable). States that EML4-ALK V3 causes microtubule stabilisation and that stabilisation plus accelerated migration are promoted through NEK9 and NEK7; constitutive NEK9 activation requires NEK7 and acts in a microtubule-dependent, ALK-independent manner. This is the single most direct claim for the edge, but it rests on an abstract.
- PMID 39682703 (DOI: 10.3390/cells13231954): human Beas-2B, U2OS and HeLa cells; experimental; full text. Confirms that cells with the V3-NEK9-NEK7 complex on interphase microtubules show stabilised microtubules (increased acetylated tubulin, cited from the prior work) and demonstrates with inducible constitutively active NEK7 (Y97A) and kinase-dead NEK7 (D179N) that NEK7 activity is required and sufficient for the elongated morphology downstream of V3. Direct for NEK7 activity driving the V3 cell state; indirect for the stabilisation marker itself.
- PMID 29899413 (DOI: 10.1038/s41467-018-04706-7): mouse and rat neurons plus cell lines; experimental; abstract only. NEK7 kinase activity controls dendrite growth and branching by phosphorylating Eg5/KIF11 and promoting its accumulation on distal dendritic microtubules, where Eg5 limits retrograde microtubule polymerisation through microtubule stabilisation, independent of motor activity. Indirect (non-cancer, post-mitotic) but the clearest demonstration that a NEK7 -> Eg5 route can stabilise microtubules.

### Conflicting or context-specific evidence
- PMID 31409757 (DOI: 10.1126/scisignal.aaw2939): opposite sign on the EML4 arm. NEK6 and NEK7 phosphorylate the EML4 N-terminal domain at S144/S146, reducing its microtubule affinity; depleting these kinases increased EML4 binding to mitotic microtubules, the S144A/S146A mutant increased microtubule stability, and constitutive NEK6 or NEK7 activation reduced EML4 association with interphase microtubules. The last point means the inhibitory arm is not strictly mitotic, so sustained NEK7 activity could in principle oppose the fusion's own microtubule binding.
- PMID 39682703 (DOI: 10.3390/cells13231954): relevant corroboration of the conflict. The phosphomimetic V3 mutants (S144D/S146D; S134D/S144D/S146D) at exactly the NEK6/NEK7 sites associate less with microtubules and lose both V3 phenotypes, which is the predicted consequence of the inhibitory arm acting on the fusion. No experiment reports that endogenous NEK7 activation in V3 cells displaces V3 from microtubules, so the two arms have not been reconciled experimentally.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): scope limitation. The NEK7-dependent readouts tested are Eg5 recruitment to interphase microtubules and cell length; the authors state that whether NEK7-dependent Eg5 phosphorylation contributes to microtubule stabilisation and migration remains for future study.
- The stabilisation claim and the morphology/migration claims come from the same laboratory lineage; there is no independent replication of NEK9/NEK7-dependent acetylated tubulin in EML4-ALK cells.

### Excluded references
- none

### Open questions for researcher judgment
- Is an abstract-only claim acceptable as the evidential basis for a model edge whose full-text support could not be retrieved? If not, the edge drops to insufficient evidence.
- Should the inhibitory NEK7 -| EML4(microtubule binding) arm be modelled as negative feedback? Doing so creates a negative loop that could destabilise the V3 attractor and is not required by any reported experiment in interphase fusion cells.
- Does MT_stabilization in the model stand for acetylated tubulin/nocodazole resistance, or is it a proxy for the elongated mesenchymal morphology? Only the latter is firmly NEK7-dependent in full-text-verified work.

```yaml
{"verdict":"context-dependent","interaction_type":"activation","confidence":"medium","supporting_pmids":["32184261","39682703","29899413"],"excluded_pmids":[],"edge":["NEK7","candidate","MT_stabilization"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
