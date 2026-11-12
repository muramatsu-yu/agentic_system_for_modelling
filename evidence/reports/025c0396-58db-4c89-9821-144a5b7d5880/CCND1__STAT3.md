## Edge: CCND1 -> STAT3

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [CCND1, inhibition, STAT3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. All 3 unique linked references were retrieved and reviewed. No search_articles call was needed. Access was abstract/metadata-level only; no full text was read. Source: PubMed.

### Evidence summary
Two of the three linked references provide direction-matched, mechanistic evidence that cyclin D1 restrains STAT3 output. Cyclin D1 associates with the STAT3 activation domain after IL-6 stimulation, inhibits STAT3-driven transcription and reduces nuclear STAT3 levels, and this effect is not shared by cyclin E, is independent of Cdk4 association and is unaffected by Cdk4 inhibitors [11279133]. A follow-up study shows a DNA-associated cyclin D1 recruited to the p21waf1 promoter by a STAT3-NcoA complex, where it blocks CBP and RNA polymerase II recruitment; p21waf1 expression rises in cyclin D1-null fibroblasts or after cyclin D1 knockdown, and STAT3-mediated p21waf1 activation is blunted in cyclin D1-high breast cancer cells [15659654]. Existence and sign in the stated direction are therefore supported, and the mechanism is a direct protein-protein/chromatin effect rather than a CDK4-dependent one. The third linked reference concerns nuclear EGFR-STAT3 cooperation and places cyclin D1 (bcl-1) downstream of STAT3, i.e. the reverse relation, so it is excluded. Proposed sign for the model: inhibition. Directness: direct — cyclin D1 binds the STAT3 activation domain and co-occupies a STAT3 target promoter; explicitly Cdk4-independent, so no kinase intermediate is required. Boolean role: amplifying/permissive — it dampens STAT3 transcriptional output and nuclear accumulation in overexpression/knockout comparisons; no abstract shows cyclin D1 alone switches STAT3 off, and STAT3 remains activatable by IL-6 in these systems.

### Supporting evidence
- PMID 11279133 (DOI: 10.1074/jbc.M100795200): Human HepG2 hepatoma cells and COS cells, IL-6 stimulation; co-immunoprecipitation, pull-down, reporter assays and overexpression, with Cdk4 inhibitors as controls; experimental. Cyclin D1 associates with the STAT3 activation domain, inhibits STAT3-dependent transcription and lowers nuclear STAT3; the effect is specific to cyclin D1 (not cyclin E) and independent of Cdk4. Direct evidence for existence, direction and inhibitory sign; proposed by the authors as a feedback loop downregulating STAT3.
- PMID 15659654 (DOI: 10.1091/mbc.e04-08-0654): Human breast cancer cells and mouse cyclin D1-/- fibroblasts; chromatin recruitment assays, siRNA knockdown and genetic deletion; experimental. Cyclin D1 is recruited to the p21waf1 promoter by a STAT3-NcoA complex and prevents CBP histone acetylase and RNA polymerase II recruitment, repressing the gene; loss of cyclin D1 derepresses p21waf1, and elevated cyclin D1 in breast cancer cells blunts STAT3-mediated p21waf1 activation. Direct evidence that cyclin D1 inhibits STAT3 transcriptional output at a target promoter, in an epithelial cancer context.

### Conflicting or context-specific evidence
- The two studies demonstrate inhibition at different levels: reduced nuclear STAT3 and global STAT3-dependent transcription [11279133] versus promoter-specific blockade of a STAT3 target gene [15659654]. The second is strictly a repression of STAT3 output at one locus and does not by itself show that STAT3 activity (phosphorylation, dimerisation, nuclear entry) is globally reduced.
- Evidence rests substantially on overexpression and knockout/knockdown comparisons; endogenous, physiological stoichiometry effects are not quantified in the abstracts.
- Contexts are IL-6-stimulated hepatoma, COS cells, mouse fibroblasts and breast cancer cells; no NSCLC or ALK-positive data were retrieved. The breast cancer observation supports relevance to growth-factor-driven epithelial cancer cells.
- As a sustained regulatory edge this is plausible as a negative feedback (STAT3 induces CCND1, cyclin D1 then limits STAT3), not as a transient cell-cycle-phase artefact, since the Cdk4-independence argues against a purely G1-kinase-linked phenomenon. However, cyclin D1 abundance is itself cell-cycle regulated, so the strength of the feedback may vary with phase; the abstracts do not address this.

### Excluded references
- PMID 15950906 (DOI: 10.1016/j.ccr.2005.05.007): off-topic / reverse direction — nuclear EGFR physically interacts with STAT3 to transactivate iNOS in breast carcinoma cells; cyclin D1 (bcl-1) appears only as a STAT3/EGFR-regulated gene, which is the opposite orientation to this edge, and no effect of cyclin D1 on STAT3 is tested.

### Open questions for researcher judgment
- Whether the inhibition should be encoded as reducing STAT3 activity globally or only STAT3-driven transcription of specific targets; the model's STAT3 node semantics determine which is appropriate.
- Whether the resulting STAT3 -> CCND1 -| STAT3 negative feedback is desired in the ALK-driven NSCLC model, and whether it would suppress the STAT3 survival readout more than the dampening-level evidence supports.
- Whether the feedback operates in ALK-positive lung adenocarcinoma; no context-matched evidence was retrieved.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["11279133", "15659654"], "excluded_pmids": ["15950906"], "edge": ["CCND1", "inhibition", "STAT3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
