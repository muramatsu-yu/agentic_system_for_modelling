## Edge: FOXO3 -> CDKN1B

**Verdict:** supported
**Interaction type:** transcriptional
**Confidence:** medium

Candidate-node review (shortlist B, candidate FOXO3). Literal queued edge: [FOXO3, bimodal, CDKN1B]. Source: PubMed metadata/abstracts only.

### Evidence summary
Activating FOXO3 (FKHR-L1) increases p27KIP1 (CDKN1B) promoter activity, mRNA and protein. PI3K signalling suppresses p27 transcription by inhibiting FKHR-L1. The supported sign is activation (transcriptional); the bimodal label is not supported. No ALK-positive NSCLC study directly links FOXO3 to p27. In ALK-positive cells, p27 induction has been observed only when ALK and MEK are inhibited together, with FOXO3 not examined.

### Supporting evidence
- PMID 11094066 (DOI: 10.1128/MCB.20.24.9138-9148.2000): Murine pre-B Ba/F3 cells and murine bone-marrow progenitors; experimental. IL-3 repressed p27KIP1 transcription through PI3K-dependent inhibition of FKHR-L1 (FOXO3). A tamoxifen-inducible active FKHR-L1 mutant raised p27 promoter activity, mRNA and protein, and induced apoptosis. Direct for transcriptional upregulation; sign = activation. Hematopoietic, mouse, not lung.
- PMID 29079711 (DOI: 10.1158/1535-7163.MCT-17-0146): KRAS-mutant NSCLC cells and xenografts; experimental. Activating FOXOs with MEK plus HDAC inhibitors raised p21 and p27 together with BIM. NSCLC, but not ALK-positive; indirect (FOXO family in general, pharmacological). Abstract only.

### Conflicting or context-specific evidence
- PMID 31827192 (DOI: 10.1038/s41598-019-55376-4): Reviewed, not counted as support. In ALK-positive H3122 cells (EML4-ALK V1) and their crizotinib-resistant derivative, crizotinib plus selumetinib raised p27 by more than threefold compared with crizotinib alone. This shows p27 responds in ALK-positive NSCLC, but FOXO3 was not tested, and the p27 change could come from ERK or other regulators.
- In the generic literature p27 is also regulated post-translationally (for example by AKT phosphorylation of p27 itself and by SKP2 degradation). FOXO3 is one route among several. If the base network already has a direct AKT1 -> CDKN1B edge, FOXO3 adds a second, transcriptional route; it is not the only path.

### Excluded references
- PMID 10783894 (DOI: 10.1038/35008115): Paralog evidence. Transcriptional activation of p27kip1 was shown for AFX (FOXO4), and the abstract does not show p27 dependence for FKHR-L1/FOXO3 specifically. Background for the FOXO family only.
- PMID 15084260 (DOI: 10.1016/s0092-8674(04)00302-2): Off-topic for this edge. Covers IKK phosphorylating and degrading FOXO3a (an alternative upstream inhibitor); the abstract does not address p27.

### Open questions for researcher judgment
- Does the base network already route AKT1 to CDKN1B directly? If so, adding FOXO3 duplicates the AKT1 -| p27 logic through an extra transcriptional step. That matters mostly for timing and asynchronous dynamics, not for steady-state logic.
- None of the reviewed abstracts measured p27 induction by ALK-TKI monotherapy in V1 cells together with FOXO3 status.

```yaml
{"verdict":"supported","interaction_type":"transcriptional","confidence":"medium","supporting_pmids":["11094066","29079711"],"excluded_pmids":["10783894","15084260"],"edge":["FOXO3","bimodal","CDKN1B"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
