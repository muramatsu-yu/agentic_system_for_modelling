## Edge: FOXO3 -> BCL2L11

**Verdict:** supported
**Interaction type:** transcriptional
**Confidence:** medium

Candidate-node review (shortlist B, candidate FOXO3). Literal queued edge: [FOXO3, bimodal, BCL2L11]. Source: PubMed metadata/abstracts only.

### Evidence summary
Activating FOXO3 (FKHR-L1) is enough to induce BIM (BCL2L11) expression, so the edge's sign is activation at the level of expression. The bimodal label is not supported; the edge should be modelled as FOXO3 -> BCL2L11 (activation, transcriptional). In ALK-positive NSCLC one study links a FOXO3a/BIM axis to lorlatinib-induced apoptosis when autophagy is also blocked. Independent ALK-NSCLC studies instead attribute ALK-TKI-induced BIM mainly to loss of ERK signalling, without FOXO3. Confidence is medium for two reasons: the edge is solid generically but rests on abstract-level evidence here, and its weight relative to the ERK -> BIM route in EML4-ALK V1 cells is unresolved.

### Supporting evidence
- PMID 11050388 (DOI: 10.1016/s0960-9822(00)00728-4): Lymphocyte/hematopoietic cell lines; experimental. Cytokine withdrawal raised Bim expression together with apoptosis. Activating FKHR-L1 (FOXO3) was enough to induce Bim. Direct for expression; the abstract does not say whether FOXO3 binds the promoter. Sign = activation. Generic context (not lung).
- PMID 35459209 (DOI: 10.1038/s41420-022-01027-z): ALK-positive NSCLC cell lines and xenografts; experimental. Lorlatinib combined with chloroquine activated a Foxo3a/Bim axis: Foxo3a was dephosphorylated and moved to the nucleus, and apoptosis increased. Disease-context support for FOXO3 -> BIM; abstract only. Whether FOXO3 knockdown abolishes BIM induction cannot be determined from the abstract.
- PMID 29079711 (DOI: 10.1158/1535-7163.MCT-17-0146): KRAS-mutant NSCLC cell lines and mouse xenografts; experimental. Combined MEK and HDAC inhibition activated FOXOs, raising BIM and the cell-cycle inhibitors p21 and p27. The abstract also notes that RAS-ERK signalling controls FOXO3a stability and localisation. NSCLC, but not ALK-positive; indirect (FOXO family in general, pharmacological). This study suggests ERK as an input to FOXO3a in addition to AKT.

### Conflicting or context-specific evidence
- PMID 21415216 (DOI: 10.1158/1078-0432.CCR-10-2798): Reviewed, not counted as support. In H3122 cells (EML4-ALK V1) and in EML4-ALK-transfected NIH3T3 cells, TAE684-induced BIM upregulation was attributed to inhibition of ERK, and AKT was not activated by EML4-ALK. The paper does not test FOXO3. This favours a dominant ERK -> BIM route in V1.
- PMID 22240786 (DOI: 10.1038/bjc.2011.586): Reviewed, not counted as support. In EML4-ALK-positive H3122 and H2228 cells, apoptosis needed both STAT3-survivin and ERK-BIM pathways to be blocked. FOXO3 is not mentioned.
- PMID 31827192 (DOI: 10.1038/s41598-019-55376-4): Reviewed, not counted as support. In H3122 cells, crizotinib plus selumetinib raised Bim (and p27) by more than threefold compared with crizotinib alone. Consistent with an ERK-dependent component; FOXO3 not assessed.
- A possible reconciliation: if ERK -> FOXO3a regulation applies (as suggested in 29079711), FOXO3 could sit on both the ERK and AKT routes to BIM. This has not been shown in ALK-positive cells.

### Excluded references
- PMID 10783894 (DOI: 10.1038/35008115): Off-topic for this edge. Covers AFX/FOXO-driven p27kip1 induction, not BIM.
- PMID 15509806 (DOI: 10.1128/MCB.24.22.10058-10071.2004): Off-topic for this edge. Covers FoxO3a repressing cyclin D2 via BCL6 in BCR-ABL cells, not BIM.

### Open questions for researcher judgment
- Is FOXO3 needed for BIM induction at baseline ALK-TKI exposure, or only when autophagy is co-inhibited? The abstract of 35459209 does not settle this.
- Should the model represent BIM induction as ERK-driven (21415216, 22240786), FOXO3-driven, or both? This depends on which upstream nodes the base network contains.

```yaml
{"verdict":"supported","interaction_type":"transcriptional","confidence":"medium","supporting_pmids":["11050388","35459209","29079711"],"excluded_pmids":["10783894","15509806"],"edge":["FOXO3","bimodal","BCL2L11"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
