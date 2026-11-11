## Edge: AKT1 -> CDKN1B

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** high

### Evidence summary
Category: RESOLVED-FROM-LINKED. Of the 41 linked references, 16 were sampled in two batches (9812896, 10722653, 11756412, 12042314, 12244301, 12244302, 12244303, 11923280, 10949026, 12851486, 14504289, 15169778, 16209941, 18372248, 20214616, 35512704). Four independent experimental studies show that AKT binds and directly phosphorylates p27Kip1 (Thr157 in the nuclear localization signal; Thr198 promoting 14-3-3 binding), causing cytoplasmic retention and loss of p27-mediated CDK2 inhibition and G1 arrest (12042314, 12244301, 12244302, 12244303); a review adds that AKT also lowers p27 levels indirectly through inhibition of Forkhead transcription factors and TSC2 (12851486). Net sign is inhibition of p27 function; no sampled reference supports an activating effect. Evidence is generic (breast cancer and other human cell lines), not ALK-fusion or NSCLC, and was assessed at abstract level.

### Supporting evidence
- PMID 12042314 (DOI: 10.1074/jbc.M203668200): Human tumour cell lines; experimental (binding, in vitro and cellular phosphorylation, site mapping). AKT binds and phosphorylates p27 at Thr198 (also Ser10, Thr187); Thr198 phosphorylation drives 14-3-3 binding and cytoplasmic localization, promoting cell-cycle progression. Direct; inhibition of nuclear p27 function.
- PMID 12244301 (DOI: 10.1038/nm759): Human breast cancer cells and primary breast tumours; experimental (HER2 blockade, recombinant and cellular AKT kinase assays, T157A mutant). AKT phosphorylates p27 at Thr157, causing cytosolic retention and relieving CDK2 inhibition; T157A p27 resists AKT. Direct; inhibition.
- PMID 12244302 (DOI: 10.1038/nm761): Human breast cancer cells and 128 primary breast cancers; experimental plus clinical correlation. AKT phosphorylation at Thr157 impairs p27 nuclear import and blocks p27-mediated G1 arrest; cytoplasmic p27 with AKT activation associated with poor prognosis. Direct; inhibition.
- PMID 12244303 (DOI: 10.1038/nm762): Human breast cancer cells and primary tumours; experimental. AKT-induced Thr157 phosphorylation retains p27 in cytoplasm and prevents p27-induced G1 arrest; T157A mutant is insensitive. Direct; inhibition.
- PMID 12851486 (DOI: none): Review (background only, not primary evidence). Summarizes that AKT reduces p27 via inhibition of Forkhead factors and TSC2, in addition to direct p27 phosphorylation. Indirect arm (FOXO route); same net sign.

### Conflicting or context-specific evidence
- No sampled reference supports an activating (positive) AKT effect on p27, so the source of the database "bimodal" annotation was not identified in this sample. The remaining 25 unsampled references (16288292, 16697215, 16780593, 17052453, 17570479, 17680028, 18570873, 18593906, 18636226, 18710949, 19377290, 19829074, 20138985, 20138985 excluded duplicate aside, 20398329, 20688159, 20832730, 22119715, 23400686, 23576547, 24651496, 25241761, 26053093) may contain it; this was not checked.
- Thr198 phosphorylation is also catalysed by RSK downstream of RAS/MEK (14504289, excluded as kinase-off-target), so cytoplasmic p27 is not AKT-specific; in ALK-positive NSCLC both ERK/RSK and AKT arms are plausible contributors.
- No ALK-fusion or NSCLC-specific study of AKT-p27 regulation was in the sample.

### Excluded references
- PMID 9812896 (DOI: 10.1126/science.282.5392.1318): off-topic; AKT phosphorylation of caspase-9.
- PMID 10722653 (DOI: 10.1074/jbc.275.12.8271): off-topic; AKT Ser473 autophosphorylation.
- PMID 11756412 (DOI: 10.1074/jbc.M109062200): off-topic for CDKN1B; AKT phosphorylation stabilizes p21Cip1 (CDKN1A), not p27.
- PMID 11923280 (DOI: 10.1074/jbc.M109745200): off-topic; AKT enhances MDM2-mediated p53 degradation.
- PMID 10949026 (DOI: none): off-topic; survival-kinase phosphorylation of BAD.
- PMID 14504289 (DOI: 10.1074/jbc.M306614200): p27 Thr198 phosphorylation by RSK, not AKT; mentions AKT only as prior work. Not evidence for the AKT1 edge.
- PMID 15169778 (DOI: 10.1074/jbc.M404936200): off-topic; AKT stabilization of MDM2.
- PMID 16209941 (DOI: 10.1016/j.molcel.2005.09.003): off-topic for AKT; structural basis of SKP2-CKS1 recognition of Thr187-phosphorylated p27.
- PMID 18372248 (DOI: 10.1074/jbc.M800723200): off-topic; mTORC1 phosphorylation of PRAS40.
- PMID 20214616 (DOI: 10.2174/138161210789941865): review; abstract does not address p27.
- PMID 35512704 (DOI: 10.1016/j.cell.2022.04.014): high-throughput neo-PPI screen; abstract does not mention an AKT1-p27 interaction; abstract insufficient.

### Open questions for researcher judgment
- FOXO3 redundancy: the AKT -| FOXO3 -> p27 transcriptional arm has the same net sign as this direct edge, so for p27 alone a FOXO3 node adds no new Boolean logic. FOXO3 would only add logic if it carries other model-relevant inputs (AKT-independent regulators) or outputs (for example pro-apoptotic targets), or if the researcher wants to separate fast post-translational and slower transcriptional control.
- The sign is inferred from function (nuclear exclusion / reduced levels) rather than total-protein readouts; if the model node represents p27 nuclear CDK-inhibitory activity, inhibition is the appropriate sign.
- Whether the bimodal annotation stems from an unsampled reference or from mis-attributed p21 stabilization data cannot be determined from this sample.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "high", "supporting_pmids": ["12042314", "12244301", "12244302", "12244303", "12851486"], "excluded_pmids": ["9812896", "10722653", "11756412", "11923280", "10949026", "14504289", "15169778", "16209941", "18372248", "20214616", "35512704"], "edge": ["AKT1", "bimodal", "CDKN1B"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
