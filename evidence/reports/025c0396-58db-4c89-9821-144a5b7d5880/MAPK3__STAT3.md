## Edge: MAPK3 -> STAT3

**Verdict:** context-dependent
**Interaction type:** unclear
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK3, bimodal, STAT3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 25 references to this edge. This review covers a sample of 10 of those 25 (curated sources first), as supplied by the orchestrator, and all 10 were retrieved. The sample left the sign unresolved and included database/review entries, so one bounded search_articles call was made, aimed at negative-regulation evidence (STAT3 AND ERK/ERK1/2/ERK1/MEK in the title, AND Tyr705/tyrosine phosphorylation, AND inhibits/suppresses/negative; 10 hits, top 6 retrieved). Three ERK1/2 studies from the sibling MAPK1 -> STAT3 search are also cited, because they do not separate ERK1 from ERK2. Access was abstract-level only.

### Evidence summary
ERK1 (MAPK3) and ERK1/2 drive STAT3 Ser727 phosphorylation in many contexts. Examples: chemotactic factors and PMA in human neutrophils; EPO via MEK–ERK–MSK1; PDGF via PKR–ERK; BCR-ABL via MEK in CML cells; RET/Ras and PKC-epsilon/RAF-1 signalling in cancer lines. The one ERK1-specific study (ERK1 overexpression in HEK293) shows increased STAT3 activation. The functional sign of ERK input is context-dependent. Ser727 phosphorylation increased STAT3 transactivation and transformation in erythroid, RET/Ras and multiple epithelial cancer contexts. In contrast, ERK-mediated signalling caused STAT3 Tyr705 dephosphorylation in angiotensin II-treated cardiomyocytes. ROS-driven ERK activation suppressed STAT3 Tyr705 activity in DU145 prostate cancer cells. ERK1/2 Thr714 phosphorylation turned STAT3 into a repressor in KRAS-driven cancer cells and lung tumours. As for MAPK1, positive Ser727-mediated evidence is more numerous, but strong negative mechanisms exist in oncogene-driven and lung contexts. The abstracts do not decide which sign dominates in EML4-ALK NSCLC cells. Proposed sign for the model: none (remove edge); activation (modulatory Ser727 potentiation) is the alternative if the researcher keeps it. Directness: direct (ERK phosphorylation of STAT3 Ser727/Thr714), with indirect routes via MSK1 (Ser727) and via phosphatase recruitment (Tyr705 dephosphorylation; MEG2 in DU145).

### Supporting evidence
- PMID 14551213 (DOI: 10.1074/jbc.M307299200): HEK293 and human erythroleukemia cells; experimental (ERK1 overexpression, U0126, dominant negatives). G-alpha16QL-induced STAT3 Tyr705/Ser727 phosphorylation and STAT3-luciferase were increased by ERK1 and blocked by MEK inhibition. Positive; ERK1-specific. Abstract only.
- PMID 10417333 (DOI: none): Human neutrophils; experimental (PD98059, H7, SB203580). fMLP, C5a, PMA and early GM-CSF-induced STAT3 Ser727 phosphorylation are ERK-dependent; G-CSF uses an ERK-independent kinase. Existence of ERK -> Ser727; no functional sign. Abstract only.
- PMID 11350938 (DOI: 10.1093/emboj/20.10.2487): PKR-null and wild-type mouse cells, PDGF; experimental. PDGF-induced Stat3 Ser727 phosphorylation goes through ERKs downstream of PKR, along with DNA binding and transactivation. Positive; isoform not specified. Abstract only.
- PMID 12763138 (DOI: 10.1016/s0301-472x(03)00045-6): ASE2 erythroid cells, EPO; experimental. MEK–ERK–MSK1 drives Ser727 phosphorylation, which increases STAT3 transactivation. Indirect via MSK1; positive. Abstract only.
- PMID 16846476 (DOI: 10.1111/j.1365-2141.2006.06161.x): Human BCR-ABL+ cell lines and primary CD34+ CML cells; experimental (PD98059, U0126, dominant-negative MEK1, AG490). BCR-ABL drives STAT3 Ser727 phosphorylation through MEK/ERK and Tyr705 through JAK. Existence (MEK/ERK -> Ser727); functional sign not stated. Abstract only. [Search result]
- PMID 12494267 (DOI: 10.1007/s00395-003-0387-x): Neonatal rat cardiomyocytes, angiotensin II and LIF; experimental (PD98059, vanadate). Erk-mediated Ser727 phosphorylation leads to STAT3 Tyr705 dephosphorylation and blunts LIF-induced activation; Erk proposed as a phosphatase scaffold. Negative; non-epithelial. Abstract only. [Search result]
- PMID 26212545 (DOI: 10.1016/j.bcp.2015.06.033): Human DU145 prostate carcinoma cells and xenografts; experimental (sugiol). ROS-induced ERK activation suppressed STAT3 Tyr705 phosphorylation and activity, together with MEG2 phosphatase. Negative; epithelial cancer; pharmacological trigger. Abstract only. [Search result]
- PMID 41957665 (DOI: 10.1186/s12964-026-02818-y): Human cancer lines (KRAS-driven), lung tumour tissue, Stat3 T714E mice; experimental. ERK1/2 Thr714 phosphorylation makes STAT3 a transcriptional repressor; MAPK inhibitors cause feedback STAT3 activation. Direct; negative; ERK1/2 not separated. Abstract only. [Surfaced by the sibling MAPK1 -> STAT3 search]
- PMID 17209045 (DOI: 10.1074/jbc.M608952200): HEK293/NIH3T3 with FMTC-RET or N-Ras; experimental (U0126, STAT3 S727A). Ras/ERK1/2 Ser727 phosphorylation needed for full STAT3 activation, mitogenicity and transformation. Positive; ERK1/2 not separated. Abstract only. [Surfaced by the sibling MAPK1 -> STAT3 search]
- PMID 20228845 (DOI: 10.1038/onc.2010.63): Human cancer lines including lung H1650; experimental (PKC-epsilon siRNA). PKC-epsilon drives Ser727 phosphorylation through RAF-1/MEK/ERK1/2; needed for constitutive Stat3 activity and invasion. Positive; ERK1/2 not separated. Abstract only. [Surfaced by the sibling MAPK1 -> STAT3 search]

### Conflicting or context-specific evidence
- Negative: Erk-dependent Tyr705 dephosphorylation in cardiomyocytes [12494267]; ROS/ERK-driven Tyr705 suppression in DU145 [26212545]; Thr714 repressor conversion in KRAS-driven cancer cells [41957665].
- Positive: Ser727-mediated increase of transactivation or transformation [14551213; 11350938; 12763138; 17209045; 20228845]. Ser727 phosphorylation without a stated functional sign [10417333; 16846476].
- The same kinase acts on different residues with opposite consequences. The net sign probably depends on stimulus, on which phosphatases are recruited, and on whether Tyr705 is driven independently (as by ALK in EML4-ALK cells).
- Isoform: apart from the ERK1-overexpression study [14551213], the evidence does not separate MAPK3 from MAPK1.

### Excluded references
- PMID 19723038 (DOI: 10.1111/j.1749-6632.2009.04911.x): Review of STAT3 in inflammation and cancer; notes Ser727 can regulate STAT3 positively or negatively. Review; background only.
- PMID 10446219 (DOI: 10.1074/jbc.274.34.24392): PKC-delta phosphorylates Stat3 Ser727 after IL-6, independently of MAPK. Concerns PKC-delta; ERK only background.
- PMID 10521505 (DOI: 10.1074/jbc.274.43.31055): JNK phosphorylates and negatively regulates Stat3. Concerns JNK; ERK only background.
- PMID 12576423 (DOI: none): Breast cancer tissue microarray of Stat3/pStat3 and prognosis. No ERK; off-topic.
- PMID 18988627 (DOI: 10.1093/nar/gkn892): Human Protein Reference Database 2009 update. Database resource; no primary evidence.
- PMID 23331499 (DOI: 10.1186/1752-0509-7-7): SignaLink 2 pathway database. Database resource; no primary evidence.
- PMID 16788692 (DOI: 10.1038/sj.ki.5001604): Mouse proximal tubule cells; tyrosine-phosphorylated STAT3 suppresses ERK activation. Reverse direction (STAT3 -> ERK). [Search result]
- PMID 17550976 (DOI: 10.1210/me.2007-0173): Breast cancer lines, prolactin; JAK1 needed for ERK and Stat3 activation. Parallel activation; no ERK -> STAT3 claim. [Search result]

### Open questions for researcher judgment
- 15 of the 25 OmniPath-linked references were not reviewed (bounded sample).
- Same modelling decision as for MAPK1 -> STAT3: remove (proposed) or encode activation. Both ERK -> STAT3 edges should be treated the same way, because the evidence does not separate the isoforms.
- Whether ERK1/2-driven Thr714 repression or Tyr705 dephosphorylation operates in EML4-ALK cells, where ALK drives Tyr705 directly, is not addressed by any reviewed abstract.

```yaml
{"verdict": "context-dependent", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["14551213", "10417333", "11350938", "12763138", "16846476", "12494267", "26212545", "41957665", "17209045", "20228845"], "excluded_pmids": ["19723038", "10446219", "10521505", "12576423", "18988627", "23331499", "16788692", "17550976"], "edge": ["MAPK3", "bimodal", "STAT3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
