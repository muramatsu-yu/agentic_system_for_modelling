## Edge: HSP90AA1 -> ALK

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Candidate edge (not in the database network): [HSP90AA1, candidate, ALK]. Meaning under review: HSP90 chaperones and stabilises the EML4-ALK fusion protein, in particular variant 1 (V1). Retrieval:
- Known reference 37149843 (review, scope-framing only).
- Two bounded searches: EML4-ALK AND HSP90/ganetespib/17-AAG/AUY922 AND variant(s), 4 records; EML4-ALK AND protein stability/degradation/beta-propeller/TAPE AND variant terms, 9 records.
- One find_related_articles call seeded on 24706829, which returned about 100 related records; only those already retrieved or clearly on-topic were screened.
- Primary studies retrieved by the sibling ALK -> HSP90AA1 search.

Source access: PubMed metadata and abstracts. A full-text request for 24706829 (PMC3986153) returned only the abstract and significance statement, with no body text, so the variant-by-variant data could not be checked.

### Evidence summary
Several independent primary studies show that EML4-ALK sits in complexes with HSP90 and is rapidly degraded by structurally diverse HSP90 inhibitors (geldanamycin analogues, IPI-504, ganetespib). Degradation lowers downstream signalling, causes growth arrest and apoptosis in ALK-rearranged NSCLC cells, and produces tumour regression in mouse models. NPM-ALK and TPR-ALK behave similarly, and the effect has been attributed to the ALK moiety. Dependence is variant-specific. Structural mapping of EML4-ALK breakpoints onto the EML TAPE domain indicates that variants carrying a partial, truncated TAPE domain are HSP90-dependent and degraded by ganetespib, while variants without any partial TAPE domain resist. The significance statement puts the disrupted fraction at about 70% of patient fusions (24706829). In Ba/F3 models, HSP90-inhibitor sensitivity also varied by fusion (22912387). That V1 specifically belongs to the TAPE-truncated, HSP90-dependent class is stated explicitly only in the review 37149843 (V1 carries a partial, probably misfolded beta-propeller and depends more on Hsp90 for stability); the primary abstracts reviewed here do not name V1. Proposed sign for the model: activation (HSP90 maintains EML4-ALK protein level and hence its signalling output; a permissive, stabilising input). Directness: direct (client-chaperone complex shown by co-purification and co-immunoprecipitation).

### Supporting evidence
- PMID 24706829 (DOI: 10.1073/pnas.1322892111): EML1 crystal structure, EML4-ALK overexpression models and patient-derived NSCLC cell lines; experimental and structural. EML4-ALK variants with a truncated TAPE domain were degraded by ganetespib; variants lacking a partial TAPE domain were resistant. Direct; activation (stabilisation); variant-dependent. The abstract does not name the individual variants.
- PMID 22912387 (DOI: 10.1158/1078-0432.CCR-11-3260): Ba/F3 cells expressing EML4-ALK v1, v2, v3a, v3b, engineered deletions, KIF5B-ALK and NPM1-ALK; experimental. Protein stability and HSP90-inhibitor sensitivity differed between ALK fusions and EML4-ALK variants, and ALK plus HSP90 inhibitors were synergistic. Activation; variant-dependent. The abstract does not give the V1-specific ranking.
- PMID 21258415 (DOI: 10.1038/onc.2010.625): Human ALK-rearranged NSCLC cells, EML4-ALK-transfected HEK293 cells and xenografts; experimental. EML4-ALK associated with Hsp90 and was degraded by IPI-504 with low-nanomolar IC50, more sensitively than HER2 or mutant EGFR. Downstream signalling was lost, and introducing EML4-ALK conferred IPI-504 sensitivity. Direct; activation.
- PMID 20952506 (DOI: 10.1158/0008-5472.CAN-10-1671): EML4-ALK transgenic mouse lung adenocarcinoma and cell lines; experimental (proteomics, pharmacology). EML4-ALK formed complexes with several chaperones including HSP90. Geldanamycin-based inhibitors rapidly degraded EML4-ALK in vitro and caused substantial but transient tumour regression in vivo. Direct; activation.
- PMID 23533265 (DOI: 10.1158/2159-8290.CD-12-0440): ALK-driven human NSCLC cells, xenografts, and a crizotinib-resistant patient; experimental plus clinical observation. Ganetespib caused loss of EML4-ALK expression, outperformed crizotinib in vitro and in vivo, and overcame resistance from secondary ALK mutations. Activation.
- PMID 24952482 (DOI: 10.18632/oncotarget.2055): Human EML4-ALK NSCLC cells; experimental. An Hsp90 inhibitor suppressed ALK protein, along with MET, EGFR and AKT, and induced apoptosis even when EGFR ligands or HGF were driving alectinib resistance. Activation; model-relevant (ligand bypass, ALK TKI).
- PMID 11888936 (DOI: none): Human ALK+ ALCL cells; experimental. NPM-ALK associated with Hsp90, and 17-AAG disrupted the complex and lowered NPM-ALK expression and phosphorylation. TPR-ALK behaved the same way, suggesting dependence on the ALK portion rather than the partner. Direct; activation; non-EML4 fusion, lymphoma context. Supports a contribution from the ALK kinase moiety.

### Conflicting or context-specific evidence
- Variant specificity: the TAPE-truncation model implies that short variants (V3a/b, V5) are relatively HSP90-independent, while long, TAPE-truncated variants are HSP90-dependent (24706829). V1 membership in the dependent class is asserted in the review 37149843 (excluded as review-level background) and is consistent with V1 retaining a partial TAPE domain. None of the primary abstracts reviewed confirms it explicitly, and the variant-level data in 24706829 and 22912387 could not be read.
- The ALK moiety may contribute independently of TAPE truncation (11888936, NPM-ALK/TPR-ALK). The relative contributions of the ALK kinase domain and the misfolded EML4 TAPE fragment to V1's HSP90 dependence cannot be resolved from abstracts.
- Isoform: all functional evidence comes from pan-HSP90 inhibitors, which act on both HSP90AA1 (HSP90alpha) and HSP90AB1 (HSP90beta). Assigning the chaperone function to HSP90AA1 is a modelling convention.
- Clinical translation is mixed. HSP90-inhibitor responses in ALK-rearranged patients were partial or transient (20952506, 21258415, 23533265). One clinical cohort found no difference in ALK-TKI outcomes between V1 and other variants (30071258, excluded as off-topic for HSP90), while others link V3 to worse outcomes. This bears on V1/V3 stratification, not on the existence of the HSP90 -> EML4-ALK edge.

### Excluded references
- PMID 37149843 (DOI: 10.1002/1878-0261.13446): Review of EML4-ALK variant biology. It states that V1's partial beta-propeller gives greater Hsp90 dependence and higher ALK-TKI sensitivity. Review-level background and scope-framing only; not counted as primary support.
- PMID 24891363 (DOI: 10.1158/2159-8290.CD-14-0409): Commentary on 24706829. Not primary evidence.
- PMID 34175504 (DOI: 10.1016/j.lungcan.2021.06.012): Review of EML4-ALK variants, protein stability and TP53. Review-level background.
- PMID 26755435 (DOI: 10.1007/s00018-015-2117-6): Review of EML4-ALK mechanisms including Hsp90 combinations. Review-level background.
- PMID 27573755 (DOI: 10.1093/annonc/mdw301): Review of ALK receptor biology. Review-level background.
- PMID 28039177 (DOI: 10.1093/annonc/mdw693): Clinical ALK-rearranged NSCLC cohort plus variant-expressing cells. Variants were grouped by protein stability (V1/V2/others versus V3a/b) and V3a/V5a were TKI-resistant. Abstract insufficient for this edge: no HSP90 data, and the direction of the stability difference is not stated.
- PMID 30071258 (DOI: 10.1016/j.biochi.2018.07.018): Retrospective clinical cohort; ALK-TKI outcomes did not differ by fusion variant. Off-topic for HSP90 (no chaperone data).
- PMID 38264745 (DOI: 10.3389/fonc.2023.1281510): The ALK F1174S mutation impairs V1 kinase activity and sensitises V3 to crizotinib. Off-topic for HSP90 (the abstract mentions a protein stability assay but no HSP90 data).
- PMID 25740311 (DOI: 10.1042/BJ20150039): Microtubule association of EML4-ALK V3 via the EML4 trimerisation domain. Off-topic for HSP90.
- PMID 27783866 (DOI: 10.1111/cas.13111): Amphiregulin-EGFR-mediated crizotinib resistance in EML4-ALK cells. Off-topic for HSP90.

### Open questions for researcher judgment
- In this model ALK is a clamped input representing constitutively active EML4-ALK V1. Adding HSP90AA1 -> ALK would make ALK depend on HSP90AA1 (for example ALK = HSP90AA1, or HSP90AA1 AND a fusion-presence constant). That only changes behaviour if an HSP90-inhibitor perturbation is planned, which is not among the current perturbations (ALK TKI, EGF, NRG1). Is that scope change wanted?
- If added, the edge should probably be encoded as permissive (ALK active requires HSP90) and kept separate from ALK-TKI inhibition, which acts on kinase activity rather than protein level. The encoding is a modelling decision.
- Confirming V1 membership in the HSP90-dependent class from primary data would need full-text access to 24706829 or 22912387 (variant-level panels), which was not available here.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["24706829", "22912387", "21258415", "20952506", "23533265", "24952482", "11888936"], "excluded_pmids": ["37149843", "24891363", "34175504", "26755435", "27573755", "28039177", "30071258", "38264745", "25740311", "27783866"], "edge": ["HSP90AA1", "candidate", "ALK"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
