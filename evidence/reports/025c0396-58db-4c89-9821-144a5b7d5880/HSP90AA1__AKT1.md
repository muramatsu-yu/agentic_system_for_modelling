## Edge: HSP90AA1 -> AKT1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Literal queued edge: [HSP90AA1, bimodal, AKT1]. The record has 11 linked references. This review covers a curated-source-first sample of 10 (18266962, 16189514, 12176997, 15843522, 10995457, 12586360, 19356729, 22504172, 25714412, 32707033); the eleventh linked reference was not supplied or reviewed. No search was performed, because the sample settled direction and sign. Source access: PubMed metadata and abstracts only.

### Evidence summary
Primary mechanistic studies agree that HSP90 binds AKT (with the kinase co-chaperone CDC37) and keeps it stable and active. Blocking HSP90's ATP pocket leads to AKT ubiquitination and proteasomal degradation, roughly tripling its turnover rate (12176997). Disrupting the AKT-HSP90 interaction causes PP2A-mediated AKT dephosphorylation, AKT inactivation and greater sensitivity to apoptosis (10995457, 12586360). The direction is HSP90 -> AKT and the sign is positive: permissive stabilisation and maintenance of phosphorylation. The inhibitory record behind the bimodal label most plausibly comes from a viral-infection study in which cell-surface HSP90AA1, acting as a receptor for an avibirnavirus capsid protein, was linked to AKT-MTOR inactivation. That is a distinct, non-chaperone context and does not apply to oncogenic signalling in epithelial cancer cells. Proposed sign for the model: activation. Directness: direct (client-chaperone binding with CDC37). HSP90 also stabilises the upstream activating kinase PDK1 (12176997), which adds an indirect positive route.

### Supporting evidence
- PMID 12176997 (DOI: 10.1074/jbc.M206322200): Human tumour cell lines and mice; experimental (HSP90 inhibitors, co-immunoprecipitation, half-life measurement). Active, PI3K-regulated AKT sits in a complex with HSP90 and CDC37. HSP90 inhibition caused AKT ubiquitination and proteasomal degradation, cut its half-life from about 36 h to 12 h and reduced expression by about 80%; PDK1 was also affected. Direct; activation (stabilisation).
- PMID 10995457 (DOI: 10.1073/pnas.170276797): Human cell lines; experimental (deletion mapping, binding inhibition). AKT residues 229-309 bind HSP90beta residues 327-340. Blocking the binding led to PP2A-mediated AKT dephosphorylation and inactivation and to greater apoptosis sensitivity, while PDK1-mediated phosphorylation was unaffected. Direct; activation (protection from dephosphorylation). The isoform mapped was HSP90beta (HSP90AB1), not HSP90alpha.
- PMID 12586360 (DOI: 10.1016/s0014-5793(03)00058-9): Human endothelial and other cell lines; experimental. The C-terminal HSP90 inhibitor novobiocin disrupted HSP90-AKT binding, caused AKT dephosphorylation and reduced AKT-dependent TERT activity, with increased apoptosis. Phospho-mimetic AKT or PP2A inhibition rescued this. Direct; activation. Independent confirmation of the PP2A-protection mechanism.

### Conflicting or context-specific evidence
- The bimodal/inhibitory annotation likely comes from 25714412 (excluded below as context-inapplicable). In chicken and HEK293 cells infected with avibirnavirus, HSP90AA1 acted as a cell-surface pathogen receptor; binding of the viral protein VP2 was associated with AKT-MTOR dephosphorylation and autophagy, and HSP90AA1 knockdown reduced infection-induced autophagy. This concerns extracellular/surface HSP90AA1 receptor signalling during viral entry, not intracellular chaperoning, and does not apply to an EML4-ALK NSCLC cell.
- The mechanistic studies used pan-HSP90 inhibitors, and the binding-site mapping used HSP90beta (10995457). The literature reviewed does not separate HSP90AA1 from HSP90AB1 for AKT chaperoning.
- In ALK-positive settings, HSP90 inhibition depletes both the ALK fusion and AKT (see ALK__HSP90AA1.md and candidates/HSP90AA1__ALK.md), so in this model an HSP90 perturbation would act on AKT1 both directly and through ALK.

### Excluded references
- PMID 18266962 (DOI: 10.1111/j.1582-4934.2008.00273.x): Narrative review of heat shock proteins in apoptosis regulation. Background only; not primary evidence.
- PMID 16189514 (DOI: 10.1038/nature04209): Proteome-scale yeast two-hybrid map. The abstract does not mention the HSP90AA1-AKT1 pair; binding at most, with no direction or sign.
- PMID 15843522 (DOI: 10.4049/jimmunol.174.9.5261): IL-2-stimulated human NK-92 cells. AKT, HSP90, mTOR and S6K co-immunoprecipitated with TERT, and radicicol blocked TERT activity. The readout is TERT, not AKT; it shows binding only for this edge.
- PMID 19356729 (DOI: 10.1016/j.ejphar.2009.03.071): Rat RBL2H3 mast cells and mouse skin; celastrol reduced interaction of hsp90 with FcepsilonRIbeta, Akt and PKCalpha. Celastrol has many targets, so no AKT functional readout can be attributed to HSP90; off-context (allergy).
- PMID 22504172 (DOI: 10.1016/j.bbamcr.2012.03.014): Interactome of the HSP90 co-chaperone Aha1 in reticulocyte lysate and HeLa extracts. Off-topic for AKT regulation.
- PMID 25714412 (DOI: 10.1080/15548627.2015.1017184): Avibirnavirus-infected chicken cells and HEK293 cells; cell-surface HSP90AA1 receptor binding VP2 linked to AKT-MTOR inactivation and autophagy. Context not applicable (viral receptor function, not chaperone signalling in epithelial cancer). Discussed above as the probable source of the inhibitory sign.
- PMID 32707033 (DOI: 10.1016/j.molcel.2020.07.001): Mass-spectrometry kinase interaction network. Binding-level resource; the abstract gives no HSP90-AKT1 direction or sign.

### Open questions for researcher judgment
- If HSP90AA1 is held constitutively ON (no HSP90-inhibitor perturbation is planned), this edge only acts as a permissive AND-term on AKT1 and will not change dynamics. Should it be kept for future HSP90-inhibitor simulations or pruned to simplify the network?
- In Boolean terms the natural encoding is permissive (AKT1 requires HSP90 AND upstream PI3K/PDK1 input) rather than an independent activating input. The rule form is a modelling decision outside this review.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["12176997", "10995457", "12586360"], "excluded_pmids": ["18266962", "16189514", "15843522", "19356729", "22504172", "25714412", "32707033"], "edge": ["HSP90AA1", "bimodal", "AKT1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
