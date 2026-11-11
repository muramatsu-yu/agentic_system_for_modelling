## Edge: MAPK1 -> STAT3

**Verdict:** context-dependent
**Interaction type:** unclear
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK1, bimodal, STAT3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 23 references to this edge. This review covers a sample of 10 of those 23 (curated sources first), as supplied by the orchestrator, and all 10 were retrieved. The linked sample showed conflicting signs, so one bounded search_articles call was made (STAT3 AND ERK/ERK1/2/MAPK/MEK in the title, AND Ser727, AND cancer/carcinoma; 12 hits, top 6 retrieved). Access was abstract-level only.

### Evidence summary
ERK phosphorylates or associates with STAT3 directly. The well-established modification is Ser727, and a 2026 study adds Thr714. The functional sign depends on context. Most functional studies in the sample show a positive effect. ERK-dependent Ser727 phosphorylation (directly or via MSK1) increases STAT3 transactivation after EPO, PDGF (via PKR), IL-6 (myeloma), nicotine (bladder cancer), RET/Ras oncogenic signalling (STAT3 S727A reversed Ras transformation), and PKC-epsilon signalling in many human cancer lines including lung H1650. Two lines of evidence give a negative sign. First, activated ERK2 itself (MEK1-driven, overexpression) repressed Src/Jak2-induced Stat3 transcription and reduced EGF-induced Stat3 tyrosine phosphorylation. Second, a 2026 study reports that ERK1/2 phosphorylation of Thr714 turns STAT3 into a transcriptional repressor in KRAS-driven cancer cells and lung tumours, and that MAPK inhibitors cause feedback STAT3 activation. By count, activation (Ser727 potentiation) predominates in the reviewed epithelial cancer lines (bladder, prostate, the PKC-epsilon panel). The study closest to an oncogene-driven lung context reports repression. The abstracts do not decide which sign dominates in EML4-ALK NSCLC cells. Proposed sign for the model: none (remove edge); activation (modulatory Ser727 potentiation) is the alternative if the researcher keeps it. Directness: direct (ERK phosphorylation of STAT3 Ser727 and Thr714; ERK2–STAT3 association), with an indirect ERK -> MSK1 -> Ser727 route in erythroid cells.

### Supporting evidence
- PMID 9872331 (DOI: 10.1038/sj.onc.1202238): COS, NIH3T3 and transformed rodent cells; experimental (MEK1-activated ERK2 overexpression, EGF). ERK2 represses Src- or Jak2-induced Stat3 transcriptional activity and DNA binding, phosphorylates Stat3 on three serine-containing peptides, reduces EGF-induced Stat3 tyrosine phosphorylation, and associates with Stat3. Direct; negative; MAPK1-specific. Abstract only.
- PMID 11780390 (DOI: none): Human Sko-007 myeloma cells, IL-6; experimental (ERK antisense, co-IP). ERK binds STAT3 and is needed for maximal IL-6-induced STAT3 activation. Direct association; positive; isoform not specified. Abstract only.
- PMID 18448488 (DOI: 10.1093/toxsci/kfn086): Human T24 bladder cancer cells, nicotine; experimental. ERK1/2 phosphorylates Stat3 Ser727 and regulates proliferation (described as a dual role). Positive Ser727 link in an epithelial cancer line; isoform not separated. Abstract only.
- PMID 11350938 (DOI: 10.1093/emboj/20.10.2487): PKR-null and wild-type mouse cells, PDGF; experimental. PKR is needed for PDGF-induced Stat3 Tyr705 and Ser727 phosphorylation, DNA binding and transcriptional activation; Ser727 phosphorylation goes through ERKs. Indirect upstream (PKR); ERK -> Ser727 positive. Abstract only.
- PMID 12763138 (DOI: 10.1016/s0301-472x(03)00045-6): ASE2 erythroid cell line, EPO; experimental (PD98059, U0126, kinase-dead MSK1). EPO-induced Ser727 phosphorylation needs MEK, ERK and MSK1, and it increases STAT3 transactivation. Indirect via MSK1; positive. Abstract only.
- PMID 14551213 (DOI: 10.1074/jbc.M307299200): HEK293 and human erythroleukemia cells; experimental. Constitutively active G-alpha16-induced STAT3 activation (Tyr705 and Ser727) was enhanced by ERK1 overexpression and blocked by U0126. Positive; ERK1-specific (applies to MAPK1 only by analogy). Abstract only.
- PMID 41957665 (DOI: 10.1186/s12964-026-02818-y): Human cancer cell lines (including KRAS-driven), lung tumour tissue, Stat3 T714E knock-in mice; experimental. ERK1/2-mediated STAT3 Thr714 phosphorylation turns STAT3 into a transcriptional repressor even when Tyr705 is phosphorylated. MAPK inhibitors dephosphorylate Thr714 and cause feedback STAT3 activation. Direct; negative; oncogenic/lung context. Abstract only. [Search result]
- PMID 17209045 (DOI: 10.1074/jbc.M608952200): HEK293 and NIH3T3 cells with FMTC-RET mutants or N-Ras; FMTC tumour IHC; experimental (U0126, dominant negatives, STAT3 S727A). Ras/ERK1/2-mediated Ser727 phosphorylation gives full STAT3 activation, c-fos promoter activity, mitogenicity and transformation. Positive; oncogenic RTK context. Abstract only. [Search result]
- PMID 20228845 (DOI: 10.1038/onc.2010.63): Human cancer lines including lung H1650, breast, colon, pancreatic, bladder, glioma and melanoma; experimental (PKC-epsilon siRNA). PKC-epsilon drives Stat3 Ser727 phosphorylation through RAF-1/MEK1/2/ERK1/2; Ser727 is needed for constitutive Stat3 activation, target-gene expression and invasion. Positive; epithelial cancer including NSCLC. Abstract only. [Search result]
- PMID 20979115 (DOI: 10.1002/pros.21285): Human DU145 prostate cancer cells, HDL/S1P; experimental (PD98059). HDL/S1P increased Stat3 Ser727 (not Tyr705) phosphorylation in a MEK-dependent way, along with migration and invasion. Positive (phosphorylation); functional link to migration is correlative. Abstract only. [Search result]

### Conflicting or context-specific evidence
- Negative sign: ERK2 overexpression repressed Stat3 activity and Tyr705 phosphorylation [9872331]. ERK1/2 Thr714 phosphorylation creates a repressor form in KRAS-driven cancer cells [41957665].
- Positive sign: ERK-dependent Ser727 phosphorylation increased STAT3 transactivation or transformation in erythroid, fibroblast, RET/Ras-transformed and multiple epithelial cancer contexts [11780390; 18448488; 11350938; 12763138; 14551213; 17209045; 20228845; 20979115].
- Relevance to ALK TKI: if the Thr714 mechanism applies, lower ERK after ALK TKI could relieve STAT3 repression. ALK TKI also removes ALK-driven Tyr705 phosphorylation directly. The abstracts do not settle the net effect.
- Isoform: most studies use MEK inhibitors or "ERK1/2". Only the ERK2-specific negative study [9872331] isolates MAPK1.

### Excluded references
- PMID 12681450 (DOI: 10.1016/s0898-6568(03)00003-2): Primary human T cells, IL-2; PI3K inhibitors block MEK/ERK and STAT3 serine phosphorylation in parallel. Does not isolate ERK -> STAT3.
- PMID 10446219 (DOI: 10.1074/jbc.274.34.24392): PKC-delta phosphorylates Stat3 Ser727 after IL-6, independently of MAPK. Main finding concerns PKC-delta; ERK mentioned only as background.
- PMID 10521505 (DOI: 10.1074/jbc.274.43.31055): JNK phosphorylates Stat3 Ser727 and negatively regulates it; ERK/p38 inhibitors did not block UV-induced Ser727. About JNK; ERK mentioned only as background.
- PMID 12576423 (DOI: none): Breast cancer tissue microarray of Stat3/pStat3 Tyr705 and prognosis. No ERK; off-topic.
- PMID 32774719 (DOI: none): Ovarian cancer; TEM8 increases MEK/ERK and STAT3 Ser727 phosphorylation. Correlative; the MEK inhibitor readout in the abstract is malignant behaviour, not STAT3. [Search result]
- PMID 31597912 (DOI: 10.1038/s41389-019-0165-8): Ovarian cancer; STAT3 Tyr705 drives EMT and MAPK/PI3K signalling. Reverse direction (STAT3 -> MAPK). [Search result]

### Open questions for researcher judgment
- 13 of the 23 OmniPath-linked references were not reviewed (bounded sample).
- Choose between removing the edge (proposed) and encoding activation. In an asynchronous Boolean model where STAT3 stands for Tyr705-driven activity, ERK's role is modulatory and not needed for activation. Encoding either sign may distort ALK-TKI and MEK-inhibition responses.
- Whether the 2026 Thr714 repressor mechanism holds in ALK-driven NSCLC is untested in the reviewed abstracts.

```yaml
{"verdict": "context-dependent", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["9872331", "11780390", "18448488", "11350938", "12763138", "14551213", "41957665", "17209045", "20228845", "20979115"], "excluded_pmids": ["12681450", "10446219", "10521505", "12576423", "32774719", "31597912"], "edge": ["MAPK1", "bimodal", "STAT3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
