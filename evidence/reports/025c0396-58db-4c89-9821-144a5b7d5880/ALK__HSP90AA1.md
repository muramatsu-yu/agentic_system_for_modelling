## Edge: ALK -> HSP90AA1

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** medium

Literal queued edge: [ALK, undefined, HSP90AA1]. The OmniPath record has no linked references. One bounded search_articles call was used: ALK / anaplastic lymphoma kinase / NPM-ALK in the title AND Hsp90 / heat shock protein 90 / HSP90AA1 in the title. It returned 12 records, all screened. Source access: PubMed metadata and abstracts only; no full text was read.

### Evidence summary
The ALK-HSP90 literature consistently describes ALK fusion kinases (NPM-ALK, TPR-ALK, EML4-ALK) as HSP90 client proteins. They co-purify with HSP90 and are degraded when HSP90 is inhibited, so the causal direction is HSP90 -> (fusion) ALK protein stability, not ALK -> HSP90AA1. No retrieved study shows ALK or an ALK fusion regulating HSP90AA1 expression, activity or localisation. One ALCL study found HSP90 overexpressed whether or not the tumour expressed ALK, and another reported that disrupting the NPM-ALK/HSP90 complex left HSP90 levels unchanged. The undefined database record is best read as a client-chaperone binding annotation with an arbitrary direction. Proposed sign for the model: none (remove edge). Directness: no causal ALK -> HSP90AA1 regulation identified. The interaction is direct physical binding, and its functional direction is the reverse (HSP90AA1 -> ALK, reviewed separately as candidate edge candidates/HSP90AA1__ALK.md).

### Supporting evidence
- PMID 11888936 (DOI: none): Human ALK+ CD30+ ALCL cell lines; experimental (17-AAG treatment, co-immunoprecipitation). NPM-ALK associated with Hsp90. 17-AAG broke up the complex, shifted NPM-ALK onto Hsp70 and lowered NPM-ALK expression and phosphorylation without changing Hsp90 expression. Exogenous TPR-ALK behaved the same way, implicating the ALK portion. Direct binding; causal direction HSP90 -> ALK fusion. Evidence against ALK -> HSP90AA1.
- PMID 20952506 (DOI: 10.1158/0008-5472.CAN-10-1671): EML4-ALK transgenic mouse lung adenocarcinoma model plus cell lines; experimental. EML4-ALK was found in complexes with several chaperones, HSP90 among them. Geldanamycin-class HSP90 inhibitors rapidly degraded EML4-ALK in vitro and caused transient tumour regression in vivo. Direction HSP90 -> EML4-ALK.
- PMID 21258415 (DOI: 10.1038/onc.2010.625): Human NSCLC cells with ALK rearrangement, EML4-ALK-transfected HEK293 cells and xenografts; experimental. EML4-ALK associated with Hsp90 and was degraded at low-nanomolar IPI-504 concentrations, more sensitively than HER2 or mutant EGFR. Direction HSP90 -> EML4-ALK.
- PMID 23533265 (DOI: 10.1158/2159-8290.CD-12-0440): ALK-driven human NSCLC cells and xenografts; experimental. The HSP90 inhibitor ganetespib caused loss of EML4-ALK expression and overcame crizotinib resistance. Direction HSP90 -> EML4-ALK.
- PMID 24706829 (DOI: 10.1073/pnas.1322892111): Crystal structure of EML1 plus overexpression models and patient-derived NSCLC cell lines. EML4-ALK variants with a truncated TAPE domain were degraded by ganetespib; variants without a partial TAPE domain resisted. Direction HSP90 -> EML4-ALK, variant-dependent.
- PMID 24952482 (DOI: 10.18632/oncotarget.2055): Human EML4-ALK NSCLC cells; experimental. An Hsp90 inhibitor reduced ALK protein (and MET, EGFR, AKT) and induced apoptosis even when EGFR ligands or HGF were present. Direction HSP90 -> ALK fusion.
- PMID 17157164 (DOI: 10.1016/j.exphem.2006.07.002): Primary and cultured human ALCL, ALK-positive and ALK-negative; immunohistochemistry plus pharmacology. HSP90 was overexpressed in both ALK+ and ALK- ALCL, and 17-AAG degraded ALK and AKT. The ALK-independent HSP90 overexpression argues against ALK driving HSP90 levels. Correlative, abstract-level; lymphoma context.

### Conflicting or context-specific evidence
- No study gave evidence for ALK -> HSP90AA1 regulation. The nearest forward-direction finding (22681779, excluded below) is that NPM-ALK, partly via JunB, promotes transcription of the HSP90 co-chaperones Cyp40 (PPID) and FKBP52 (FKBP4) in ALCL. That concerns co-chaperones in T-cell lymphoma, not HSP90AA1 in NSCLC.
- Plasma extracellular vesicles from paediatric ALK+ ALCL patients carried more HSP90AA1 than vesicles from healthy donors (33562105, excluded). This is a correlative patient-versus-donor comparison with no ALK manipulation and cannot establish ALK -> HSP90AA1.

### Excluded references
- PMID 33562105 (DOI: 10.3390/diagnostics11020253): Proteomics of plasma small extracellular vesicles in ALK+ ALCL versus healthy donors. Correlative biomarker study; no causal test of ALK regulating HSP90AA1.
- PMID 29698859 (DOI: 10.1016/j.ejmech.2018.04.019): Medicinal chemistry of dual ALK/Hsp90 inhibitors. ALK loss in H3122 cells cannot be separated from simultaneous ALK and HSP90 inhibition; no information on ALK regulating HSP90.
- PMID 23708071 (DOI: 10.1097/PPO.0b013e31829a68eb): Narrative review of radiosensitising targets (phospholipids, EML4-ALK, Hsp90). Background only.
- PMID 20699364 (DOI: 10.1158/0008-5472.CAN-10-0861): NPM-ALK increases MMP-9, and cell-surface HSP90 with CD44 activates MMP-9 in ALCL. Off-topic: no ALK -> HSP90AA1 regulation.
- PMID 22681779 (DOI: 10.1186/1471-2407-12-229): NPM-ALK/JunB promote Cyp40 and FKBP52 transcription in ALCL. Different target (co-chaperones, not HSP90AA1); lymphoma context.

### Open questions for researcher judgment
- Should the reverse relationship (HSP90AA1 -> ALK, fusion stabilisation) be represented? See candidates/HSP90AA1__ALK.md. In this model ALK is a clamped input representing constitutive EML4-ALK, so any HSP90 input would only matter if an HSP90-inhibitor perturbation is added.
- HSP90 inhibitors do not discriminate HSP90AA1 from HSP90AB1. Mapping the chaperone function to HSP90AA1 specifically is a database-identifier convention, not something these abstracts establish.

```yaml
{"verdict": "contradicted", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["11888936", "20952506", "21258415", "23533265", "24706829", "24952482", "17157164"], "excluded_pmids": ["33562105", "29698859", "23708071", "20699364", "22681779"], "edge": ["ALK", "undefined", "HSP90AA1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
