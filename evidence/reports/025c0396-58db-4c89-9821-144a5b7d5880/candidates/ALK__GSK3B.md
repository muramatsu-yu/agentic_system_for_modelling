## Edge: ALK -> GSK3B

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

### Evidence summary
Category: RESOLVED-FROM-LINKED. The linked study (22179823) shows that ALK kinase activity (NPM-ALK fusion, ALCL context) increases inhibitory Ser9 phosphorylation of GSK3B without changing total GSK3B, and that this phosphorylation is mediated by PI3K/AKT rather than by direct ALK tyrosine phosphorylation of GSK3. Net sign is therefore inhibition (ALK -| GSK3B activity), and the mechanism is indirect via AKT. One bounded search for EML4-ALK/NSCLC evidence returned two articles, neither of which demonstrates ALK-dependent GSK3B phosphorylation in lung cancer, so the NSCLC context is extrapolated from NPM-ALK data (abstract-level review only).

### Supporting evidence
- PMID 22179823 (DOI: 10.1038/onc.2011.542): Human; 293T cells expressing NPM-ALK vs kinase-dead K210R mutant, ALK+ ALCL cell lines and ALCL tissue biopsies; experimental (phosphoproteomic screen, selective ALK inhibitor, PI3K/AKT pathway inhibition, GSK3B knockdown). ALK kinase activity raised pS9-GSK3B (inhibitory mark) through PI3K/AKT; ALK inhibition caused degradation of GSK3B substrates MCL1 and CDC25A, rescued by GSK3B inhibition. Indirect (via AKT); NPM-ALK, not EML4-ALK; abstract reviewed.

### Conflicting or context-specific evidence
- No conflicting sign found. Evidence is from the NPM-ALK fusion in lymphoma/293T cells; no EML4-ALK v1 NSCLC study in the reviewed set shows the same ALK-to-pS9-GSK3B link.
- The abstract does not report any direct ALK tyrosine phosphorylation of GSK3B (for example at Tyr216, an activating site); the reported effect is entirely through the AKT-dependent inhibitory site.

### Excluded references
- PMID 35301419 (DOI: 10.1038/s41698-022-00260-0): search hit; ALK-rearranged NSCLC, GSK3 inhibition overcomes lorlatinib-intermediate resistance. Abstract does not show that ALK regulates GSK3B activity or phosphorylation; off-topic for edge direction and sign.
- PMID 30796032 (DOI: 10.1158/1078-0432.CCR-18-2548): search hit; NSCLC including EML4-ALK models, mTORC2/AKT/GSK3B axis regulating PD-L1 under an mTOR inhibitor. Abstract does not test ALK as the upstream regulator of GSK3B; abstract insufficient for this edge.

### Open questions for researcher judgment
- Because the effect is mediated by AKT, a model that already contains ALK -> (PI3K) -> AKT1 and AKT1 -| GSK3B would encode this logic indirectly; a direct ALK -| GSK3B edge would duplicate that path and remove the AKT dependence (for example under AKT inhibition). Whether to keep a direct edge or route through AKT1 is a modelling choice.
- Whether EML4-ALK v1 in NSCLC cells reproduces the NPM-ALK-driven pS9-GSK3B increase is not shown in the reviewed abstracts; full text of 22179823 was not examined.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["22179823"], "excluded_pmids": ["35301419", "30796032"], "edge": ["ALK", "undefined", "GSK3B"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
