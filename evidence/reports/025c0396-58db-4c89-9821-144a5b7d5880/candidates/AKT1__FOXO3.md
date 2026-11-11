## Edge: AKT1 -> FOXO3

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** high

Candidate-node review (shortlist B, candidate FOXO3). Literal queued edge: [AKT1, bimodal, FOXO3]. Source: PubMed metadata/abstracts only (no full text read for this edge).

### Evidence summary
AKT phosphorylating and inactivating FOXO3 (FKHRL1) is a canonical, directly demonstrated mechanism. Phosphorylation causes 14-3-3 binding, the protein is held in the cytoplasm, and its target genes are switched off. The literature supports only the inhibitory sign. The OmniPath "bimodal" label is not supported by the evidence reviewed, so the edge should be modelled as AKT1 -| FOXO3. One ALK-positive NSCLC study fits this axis under lorlatinib: FOXO3a is dephosphorylated, moves to the nucleus and drives a FOXO3a/BIM axis. That study did not directly test AKT as the upstream kinase. Whether AKT signalling is a major EML4-ALK output at baseline is unclear (see conflicting evidence).

### Supporting evidence
- PMID 10102273 (DOI: 10.1016/s0092-8674(00)80595-4): Human/mammalian cell lines; experimental, mechanistic. With survival factors present, Akt phosphorylates FKHRL1 (FOXO3). This leads to 14-3-3 association and cytoplasmic retention. Withdrawing survival factors leads to dephosphorylation, nuclear translocation and activation of target genes such as Fas ligand. Direct; sign = inhibition. Not cancer-specific, and not lung.
- PMID 11154281 (DOI: 10.1128/MCB.21.3.952-965.2001): Mammalian cell lines; experimental, mechanistic. Akt and SGK both phosphorylate and inactivate FKHRL1. They prefer different sites: Akt favours Ser253, SGK favours Ser315, and both use Thr32. This phosphorylation is needed for growth factors to suppress FKHRL1-driven arrest and apoptosis. Direct; sign = inhibition. Generic context. It also shows that a kinase other than AKT (SGK) feeds into FOXO3.
- PMID 35459209 (DOI: 10.1038/s41420-022-01027-z): ALK-positive NSCLC cell lines plus xenografts; experimental. Lorlatinib combined with chloroquine (an autophagy inhibitor) dephosphorylated Foxo3a, promoted its nuclear translocation and activated a Foxo3a/Bim axis, which increased apoptosis. The upstream kinase is not identified in the abstract. Indirect support for the AKT1 -| FOXO3 relationship in the disease context; abstract only. Cell-line identities and EML4-ALK variant are not stated in the abstract.

### Conflicting or context-specific evidence
- PMID 21415216 (DOI: 10.1158/1078-0432.CCR-10-2798): Reviewed, not counted as support. In NIH3T3 cells, forced expression of EML4-ALK variant 1 or 3 strongly activated ERK and STAT3 but not AKT. In H3122 cells (EML4-ALK V1), ALK-TKI-induced BIM upregulation was attributed to loss of ERK signalling. So in this V1 context AKT may not be the dominant baseline output, and the AKT -> FOXO3 -> BIM route may contribute less than ERK -> BIM.
- PMID 39695132 (DOI: 10.1038/s41419-024-07272-7): Reviewed, not counted as support. In EML4-ALK V1 and V3 NSCLC cells treated acutely with lorlatinib, phosphorylated ERBB and AKT peptides went up. Adding AKT inhibition increased apoptosis. AKT signalling can therefore be adaptively reactivated under ALK-TKI, which would keep FOXO3 suppressed. That is relevant to the declared TKI-response criterion, but it acts as a resistance mechanism, not baseline signalling.
- PMID 40113795 (DOI: 10.1038/s41419-025-07513-3): Reviewed, not counted as support. Reactivation of both PI3K/AKT and MAPK impairs the lorlatinib response in ALK-rearranged NSCLC models. This is consistent with AKT activity counteracting TKI-induced apoptosis. The abstract does not mention FOXO3.
- Kinases other than AKT also regulate FOXO3: SGK (11154281 above), and IKK and ERK in the generic literature. If FOXO3 is added with AKT1 as its only input, the model will underrepresent these inputs.

### Excluded references
- PMID 10217147 (DOI: 10.1038/19328): Off-target paralog. Shows PKB phosphorylation and inhibition of AFX (FOXO4), not FOXO3. Background for the FOXO family only.

### Open questions for researcher judgment
- In the V1 model, should AKT1 be treated as active at baseline? 21415216 reports that EML4-ALK does not activate AKT in NIH3T3, whereas 39695132 and 40113795 show AKT engagement under TKI treatment. That choice decides whether FOXO3 contributes to the baseline TKI response.
- The abstract of 35459209 does not say which kinase is lost upstream of FOXO3a dephosphorylation, or which EML4-ALK variant the cell lines carry.

```yaml
{"verdict":"supported","interaction_type":"inhibition","confidence":"high","supporting_pmids":["10102273","11154281","35459209"],"excluded_pmids":["10217147"],"edge":["AKT1","bimodal","FOXO3"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
