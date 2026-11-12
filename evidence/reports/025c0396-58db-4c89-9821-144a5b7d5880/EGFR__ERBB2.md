## Edge: EGFR -> ERBB2

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: literal OmniPath edge [EGFR, stimulation, ERBB2] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 40 unique references to this edge. This review covers a curated-source-first sample of 10 of those 40, as supplied by the orchestrator. All 10 were retrieved. No search_articles call was made. Access was abstract-level only.

### Evidence summary
Ligand-activated EGFR forms heterodimers with ERBB2 and transactivates it. In EGFR- and c-erbB-2-expressing breast cancer cells, EGF induced phosphorylation of ERBB2 Tyr1248 via EGFR, which shaped the time course of PLC-gamma1 activation and switched on migration. EGF induced EGFR/c-erbB2 complexes (FRET) in BT474 cells, associated with G1 shortening, though not in SK-BR-3 cells. In human bronchial epithelial cells overexpressing ErbB-2, a TGF-alpha-dependent ErbB-1/ErbB-2 heterodimer was needed for elevated MAPK activity and tumorigenicity. Sign (activation) and direction (EGFR acting on ERBB2) are supported. In every case the trigger is an EGFR ligand (EGF or TGF-alpha). ERBB2 has no ligand of its own and is activated by ligand-bound partners. The reviewed abstracts provide no evidence that unliganded wild-type EGFR transactivates ERBB2. Proposed sign for the model: activation. Directness: direct (ligand-induced EGFR-ERBB2 heterodimerisation and transphosphorylation, e.g. ERBB2 pY1248). Boolean role: sufficient, conditional on EGFR being ligand-activated. If the EGFR node is ON only in the presence of EGF/TGF-alpha, EGFR ON is sufficient to transactivate ERBB2. It is not sufficient without ligand.

### Supporting evidence
- PMID 12354693 (DOI: 10.1096/fj.02-0096fje): Human breast cancer cell lines (EGFR-overexpressing versus c-erbB-2/EGFR-expressing versus c-erbB-2 Y1248F); experimental. EGF-induced migration required EGFR-mediated phosphorylation of c-erbB-2 Tyr1248, which converted sustained into transient PLC-gamma1 activation and calcium oscillations. Direct transactivation; activating; ligand (EGF)-dependent. Abstract only.
- PMID 11500850 (DOI: 10.1002/1097-0320(20010801)44:4<338::aid-cyto1125>3.0.co;2-v): Human breast carcinoma BT474 and SK-BR-3 cells, flow-cytometric FRET; experimental. EGF induced EGFR/c-erbB2 complexes in BT474, associated with G1-phase shortening, but not in SK-BR-3, where EGF inhibited proliferation. Heterodimerisation is ligand-dependent and cell-line-specific. Abstract only.
- PMID 10572067 (DOI: 10.1165/ajrcmb.21.6.3784): Human bronchial epithelial cells (T antigen-immortalised, ErbB-2-overexpressing; lung adenocarcinoma model); experimental. The ErbB-1/ErbB-2 heterodimer was present in tumorigenic cells. Blocking surface expression of either receptor removed elevated MAPK activity, and signalling depended on autocrine TGF-alpha. Heterodimer cooperation; ligand-dependent; lung epithelial context. Abstract only.

### Conflicting or context-specific evidence
- EGF did not induce EGFR/ERBB2 complexes in SK-BR-3 cells despite high ERBB2 [11500850]. Transactivation depends on cell context and receptor stoichiometry, not only on ERBB2 abundance.
- In the bronchial epithelial model, ErbB-3 and ErbB-4 heterodimerised preferentially with ErbB-1 [10572067]. Partner competition can limit EGFR -> ERBB2 coupling.
- One NSCLC study listed under Excluded references (not used for the verdict) reported ERBB2/ERBB3 heterodimer-driven growth independent of EGFR kinase activity. If confirmed, ERBB2 activation in NSCLC can bypass EGFR.
- Context: breast carcinoma lines and immortalised bronchial epithelium with ERBB2 overexpression; no ALK-fusion data. Endogenous ERBB2 levels in ALK-positive NSCLC are not addressed.

### Excluded references
- PMID 16207817 (DOI: 10.1091/mbc.e05-05-0456): ErbB2 overexpression retains EGF-bound EGFR at the plasma membrane by inhibiting internalization. Opposite direction (ERBB2 acting on EGFR); reviewed under ERBB2 -> EGFR.
- PMID 21044682 (DOI: 10.1016/j.cellsig.2010.10.023): USP8 deubiquitination of a chimeric EGFR-ErbB2 receptor. Chimera-based trafficking; off-topic.
- PMID 11500516 (DOI: 10.1074/jbc.M106239200): ErbB-2/Neu autophosphorylation sites mediating transformation through Grb2/Shc/DOK-R. Downstream ERBB2 effectors; no EGFR input tested.
- PMID 1706616 (DOI: none): Mapping of HER2 autophosphorylation sites. Descriptive; no EGFR input.
- PMID 17389395 (DOI: 10.1073/pnas.0608638104): MRM phosphoproteomics after EGF (mammary epithelial cells). Methodological; the abstract does not resolve EGFR -> ERBB2.
- PMID 17426253 (DOI: 10.1158/1541-7786.MCR-06-0303): Anti-EGFR antibody B4G7 stimulates NSCLC PC-14 growth via ErbB2/ErbB3 heterodimers, independent of EGFR kinase. Does not show EGFR activating ERBB2.
- PMID 16843263 (DOI: 10.1016/j.ccr.2006.05.023): The HER2 YVMA mutant transphosphorylates EGFR in lung cancer cells. Opposite direction; reviewed under ERBB2 -> EGFR.

### Open questions for researcher judgment
- EGFR -> ERBB2 together with ERBB2 -> EGFR forms a positive two-cycle. The literature supports transactivation only while an EGFR ligand is present. With OR logic, the two-cycle could keep both receptors ON after EGF withdrawal. The researcher should ensure that at least one arm (preferably ERBB2 -> EGFR) is ligand-gated or omitted.
- Heregulin (NRG1) activates ERBB2 mainly through ERBB3/ERBB4 heterodimers, not EGFR. This edge should not be relied on to carry the heregulin perturbation.
- The remaining 30 of 40 linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["12354693", "11500850", "10572067"], "excluded_pmids": ["16207817", "21044682", "11500516", "1706616", "17389395", "17426253", "16843263"], "edge": ["EGFR", "stimulation", "ERBB2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
