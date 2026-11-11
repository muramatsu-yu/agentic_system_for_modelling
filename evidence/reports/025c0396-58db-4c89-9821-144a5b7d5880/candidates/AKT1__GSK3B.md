## Edge: AKT1 -> GSK3B

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** high

Candidate-node review (shortlist B, candidate GSK3B). Literal queued edge: [AKT1, bimodal, GSK3B]. Source: PubMed metadata/abstracts only.

### Evidence summary
AKT inactivates GSK3B by phosphorylating Ser9. This is canonical, and it has been shown downstream of an oncogenic ALK fusion: in anaplastic large cell lymphoma (ALCL), NPM-ALK drives Ser9 phosphorylation of GSK3B through PI3K/AKT, and ALK inhibition reverses it. The supported sign is inhibition; the bimodal label is not supported. No abstract reviewed shows this edge in EML4-ALK NSCLC specifically. ALK can also tyrosine-phosphorylate GSK3 directly (neural crest and gastric epithelium), which is an AKT-independent and possibly opposite-signed ALK -> GSK3 route.

### Supporting evidence
- PMID 22179823 (DOI: 10.1038/onc.2011.542): Human NPM-ALK+ ALCL cell lines, 293T cells and ALCL tissue biopsies; experimental, including phosphoproteomics. NPM-ALK kinase activity drove pS9-GSK3B through PI3K/AKT. Selective ALK inhibition reduced pS9-GSK3B, which led to degradation of the GSK3B substrates Mcl-1 and CDC25A. GSK3B knockdown made cells resistant to ALK inhibition. Direct mechanistic evidence for ALK -> AKT -| GSK3B in an ALK-fusion cancer; sign = inhibition. Different disease (lymphoma, not NSCLC) and different fusion partner.
- PMID 16543145 (DOI: 10.1016/j.molcel.2006.02.009): IL-3-dependent hematopoietic cell lines; experimental. GSK-3 is described as inactivated by AKT, and expressing AKT prevented GSK-3-dependent phosphorylation of MCL-1 at S159 after IL-3 withdrawal or PI3K inhibition. Functional, indirect support for AKT -| GSK3; generic context.

### Conflicting or context-specific evidence
- PMID 21415216 (DOI: 10.1158/1078-0432.CCR-10-2798): Reviewed, not counted as support. EML4-ALK V1 and V3 did not activate AKT in NIH3T3 cells. If AKT is weak at baseline in V1 NSCLC, the AKT -| GSK3B brake would also be weak.
- PMID 39695132 (DOI: 10.1038/s41419-024-07272-7): Reviewed, not counted as support. AKT is adaptively reactivated after lorlatinib in EML4-ALK V1 and V3 NSCLC cells, which would restore GSK3B inhibition during treatment.
- PMID 29555900 (DOI: 10.1038/s41467-018-03512-5): Reviewed, not counted as support. ALK drives tyrosine phosphorylation of GSK3 in mouse neural crest and neuroblastoma cells. This is a direct ALK -> GSK3 route, not through AKT. Not shown in NSCLC.
- PMID 33479180 (DOI: 10.1073/pnas.2016806118): Reviewed, not counted as support. In mouse gastric epithelium, Alk tyrosine-phosphorylates Gsk3b and suppresses Wnt signalling, which implies GSK3B activation (opposite sign to the AKT route). Not shown in NSCLC.
- PMID 35301419 (DOI: 10.1038/s41698-022-00260-0): Reviewed, not counted as support. In patient-derived ALK-rearranged NSCLC cells, GSK3 inhibition suppressed growth of lorlatinib-intermediate-resistant cells and resensitised resistant cells. So in the ALK-NSCLC persister/resistance state GSK3 behaves as pro-survival, opposite to the tumour-suppressive role implied by the ALCL data. The abstract does not describe the mechanism.
- Ser9 can also be phosphorylated by PKA (see the excluded 11035810 below), so AKT1 is not the only input to GSK3B inactivation.

### Excluded references
- PMID 10385618 (DOI: 10.1101/gad.13.12.1501): Review on CDK inhibitors; no abstract available; does not address AKT-GSK3B.
- PMID 10722653 (DOI: 10.1074/jbc.275.12.8271): Off-topic. Covers Akt autophosphorylation at Ser473; GSK3B is not studied.
- PMID 11035810 (DOI: 10.1073/pnas.220413597): The experimental content concerns PKA phosphorylating GSK3 Ser9/Ser21. AKT is mentioned only as prior knowledge, so the abstract does not test AKT1 -> GSK3B.

### Open questions for researcher judgment
- The sign of GSK3 in the ALK-NSCLC response is context-dependent. ALCL data and generic MCL-1 biology make GSK3B pro-apoptotic under TKI (22179823). Under lorlatinib persistence, GSK3 inhibition is anti-survival (35301419). Which state does the validation target represent?
- Whether AKT1 is active at baseline in V1 NSCLC (21415216 versus 39695132) determines whether this edge carries signal at baseline.

```yaml
{"verdict":"supported","interaction_type":"inhibition","confidence":"high","supporting_pmids":["22179823","16543145"],"excluded_pmids":["10385618","10722653","11035810"],"edge":["AKT1","bimodal","GSK3B"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
