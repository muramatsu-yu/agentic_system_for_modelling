## Edge: ERBB2 -> STAT3

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Review scope: literal OmniPath edge [ERBB2, undefined, STAT3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 4 references, and all 4 were retrieved. The linked references settled existence and sign, so no search_articles call was made. Access was abstract-level only.

### Evidence summary
Three independent experimental studies agree that ErbB2 activates STAT3. A constitutively active ErbB2 mutant activated Stat3-alpha. Stat3 and JAK2 associated with ErbB2 before receptor phosphorylation, and full activation needed Src (recruited to phosphorylated ErbB2, with Tyr1139 important) and JAK2. In ErbB2-overexpressing breast cancer cells, ErbB2 raised Src activity, which activated STAT3. STAT3 then bound the p21Cip1 promoter, and Src or STAT3 inhibitors restored Taxol sensitivity. A third, non-canonical mechanism: progestin-induced nuclear ErbB2 acts as a STAT3 transcriptional coactivator at the cyclin D1 promoter in breast cancer. All reported effects are activating. Proposed sign for the model: activation. Directness: indirect via SRC and JAK2 for STAT3 tyrosine activation (canonical); a non-canonical direct nuclear coactivator role also exists in progestin-stimulated breast cancer.

### Supporting evidence
- PMID 11940572 (DOI: 10.1074/jbc.M112438200): Cell lines expressing a constitutively active ErbB2 point mutant and Y->F autophosphorylation mutants; experimental. ErbB2 activates Stat3-alpha. Stat3-alpha and JAK2 pre-associate with ErbB2, and full activation needs Src (binds phosphorylated ErbB2; Tyr1139 important) and JAK2. Indirect via SRC/JAK2; activation. Abstract only.
- PMID 19372587 (DOI: 10.1158/1541-7786.MCR-08-0316): Human ErbB2-overexpressing breast cancer cells; experimental (Src/STAT3 inhibitors, promoter and ChIP assays). ErbB2 -> Src -> STAT3 -> p21Cip1 transcription, giving Taxol resistance. Indirect via SRC; activation; epithelial cancer. Abstract only.
- PMID 20876300 (DOI: 10.1128/MCB.00012-10): Breast cancer cells and mouse mammary tumours; experimental (progestin, knockdown, promoter studies). Progesterone receptor induces ErbB2 nuclear translocation, where ErbB2 acts as a Stat3 coactivator at the cyclin D1 promoter, driving proliferation. Non-canonical; activation of STAT3 transcriptional function; hormone-dependent context. Abstract only.

### Conflicting or context-specific evidence
- No conflicting sign was found. The nuclear-coactivator mechanism [20876300] needs progestin/PR and probably does not apply to the ALK-NSCLC context. The canonical SRC/JAK2-mediated route [11940572; 19372587] is the relevant one.
- Context: all functional data come from breast cancer or engineered cell lines. None are from NSCLC or ALK-driven cells.

### Excluded references
- PMID 16273093 (DOI: 10.1038/nature04177): Protein microarray of SH2/PTB domains vs ErbB phosphopeptides. In vitro binding affinities; the abstract does not name STAT3; insufficient for a causal edge.

### Open questions for researcher judgment
- ERBB2 -> STAT3 is indirect via SRC/JAK2. If SRC and JAK2 are nodes in the model, the researcher may route the effect through them instead of keeping a direct edge. Under heregulin, ERBB2 activation also depends on ERBB3 heterodimerization, which should be represented upstream.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["11940572", "19372587", "20876300"], "excluded_pmids": ["16273093"], "edge": ["ERBB2", "undefined", "STAT3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
