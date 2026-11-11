## Edge: MYC -> EML4

**Verdict:** supported
**Interaction type:** transcriptional
**Confidence:** low

Candidate edge (not in the database network): [MYC, candidate, EML4]. Claim under review: MYC (c-MYC) regulates EML4 gene expression, or EML4/EML4-ALK protein level or activity, for example by binding at the EML4 promoter and driving EML4 transcription; and, because the fusion is transcribed from the EML4 promoter, whether such regulation has been shown for the fusion transcript.

Retrieval: no PMIDs were supplied. One bounded search (MYC/c-MYC AND EML4/EML4-ALK, 17 records) was sufficient to find direct evidence, so the second search and the related-article allowance were not used. Source access: abstracts for all records, plus full text for 29885057 (PMC6120547), which is the only study bearing directly on the claim.

### Evidence summary
One primary study provides direct evidence. In ALK-rearranged NSCLC, chromatin immunoprecipitation sequencing identified MYC binding sites within the EML4 promoter region, and transient MYC overexpression in the ALK-rearranged, TP53-mutant lung adenocarcinoma line H3122 raised EML4-ALK levels both as message and as protein; the same study found recurrent MYC amplification in TP53-mutant ALK-rearranged tumours (about 14% of that subgroup) and a MYC-driven proliferative advantage seen only in the TP53-mutant line (29885057). The authors themselves label the mechanism preliminary and propose it as a candidate resistance route. No second laboratory, no endogenous MYC loss-of-function experiment, and no measurement of wild-type EML4 message as distinct from the fusion transcript were found. Other MYC-and-ALK papers retrieved report MYC amplification or overexpression as an ALK-inhibitor resistance mechanism without testing EML4 regulation, which is co-occurrence rather than mechanism. Proposed sign for the model: activation. Directness: direct at the promoter level (ChIP-seq binding plus overexpression-induced transcript and protein increase in one cell line), but the causal chain from binding site to transcript was not tested by mutating the site or by depleting MYC.

### Supporting evidence
- PMID 29885057 (DOI: 10.1002/path.5110): human; 53 ALK-rearranged lung adenocarcinoma tumours stratified by TP53 status plus three ALK-rearranged cell lines (H3122, TP53-mutant; H2228 and an EML4-ALK isogenic A549 derivative, TP53 wild-type); experimental (copy-number profiling, FISH, ChIP-seq, transfection, qPCR, immunoblot). Full text read. ChIP-seq placed MYC binding sites in the EML4 promoter region. Transient MYC overexpression in H3122 increased EML4-ALK transcript and protein; MYC overexpression increased proliferation in H3122 but not in the TP53 wild-type lines. MYC amplification occurred in TP53-mutant ALK-rearranged tumours only, with copy numbers of 6, 8 and 23 in three cases. The authors propose MYC-driven upregulation of fusion expression as an ALK-dominant resistance mechanism and describe the findings as preliminary. Direct; activation; transcriptional. The fusion variant of the tumours and of H3122 is not stated in the text, so no variant (V1/V2/V3) is named for this result.

### Conflicting or context-specific evidence
- Context dependence on TP53. The EML4-ALK upregulation experiment was performed only in the TP53-mutant line H3122, and the proliferative benefit of MYC was absent in the TP53 wild-type lines. Whether MYC raises EML4 or EML4-ALK expression in a TP53 wild-type ALK-positive cell is untested. The project's generic ALK-positive NSCLC cell has no specified TP53 status, so applicability is uncertain.
- Gene versus fusion transcript. The quantitative assay reported in the full text targets the EML4-ALK fusion. Regulation of the normal EML4 gene product by MYC was not separately measured, so an edge drawn to an EML4 node standing for the partner moiety of the fusion is supported, whereas an edge standing for wild-type EML4 expression is an extrapolation.
- Single study, single direction of manipulation. No MYC knockdown or promoter-site mutagenesis was reported, and MYC is a broad transcriptional amplifier at active promoters, which the authors note; this weakens the inference that EML4 is a specific MYC target rather than one of many promoters affected.
- MYC appears elsewhere in ALK-positive NSCLC purely as a resistance or co-alteration finding without any EML4 regulation (30290287, 37813016, 35123209, 34058070, 34630126). These are co-mention and are not treated as mechanistic support here.
- A reciprocal direction is suggested in the discussion of 29885057 (MYC family members as downstream targets of ALK signalling in ALK-positive lymphoma), raising the possibility of a feedback loop. That reverse edge was not reviewed here.

### Excluded references
- PMID 30290287 (DOI: 10.1016/j.tranon.2018.09.013): MYC amplification as primary crizotinib resistance; MYC overexpression reduced ALK-inhibitor sensitivity in EML4-ALK cells. No EML4 promoter or expression data; off-topic for this edge.
- PMID 34630126 (DOI: 10.3389/fphar.2021.759267): LINC01001/IGF2BP2/MYC axis in crizotinib-resistant NSCLC. MYC is downstream here; no EML4 regulation. Off-topic.
- PMID 37813016 (DOI: 10.1016/j.lungcan.2023.107383): MET-amplified ALK-positive NSCLC with enriched MYC amplification. Co-occurrence only; off-topic.
- PMID 35123209 (DOI: 10.1016/j.esmoop.2021.100337): circulating-tumour-DNA resistance landscape listing MYC amplification among off-target alterations. Co-occurrence only; off-topic.
- PMID 34058070 (DOI: 10.1002/1878-0261.13033): liquid-biopsy profiling of ALK-inhibitor resistance including a MYC gain. Co-occurrence only; off-topic.
- PMID 23289484 (DOI: 10.1186/1471-2407-13-8): allelotyping showing fewer MYC-region gains in ALK-fusion-positive lung adenocarcinoma. Copy-number epidemiology; off-topic for transcriptional regulation.
- PMID 27835869 (DOI: 10.18632/oncotarget.13181): BET inhibitor downregulating MYC/MYCN in NSCLC models including an ALK-rearranged line. MYC is the target, not the regulator of EML4; off-topic.
- PMID 34503236 (DOI: 10.3390/cancers13174426): review of oncogenic regulation of PD-L1 mentioning both c-MYC and EML4-ALK. Review-level, co-mention only.
- PMID 26880345 (DOI: 10.1111/his.12952): case report of ALK-rearranged lung adenocarcinoma with focal MYC gain in a dedifferentiated component. Co-mention only; off-topic.
- PMID 27063727 (DOI: 10.1053/j.gastro.2016.04.001): genomic profiling of colitis-associated cancers listing MYC alterations and one EML4-ALK fusion. Co-mention only; off-topic.
- PMID 36108931 (DOI: 10.1016/j.humpath.2022.09.003): profiling of bladder adenocarcinomas after augmentation cystoplasty with MYC alterations and one EML4-ALK fusion. Co-mention only; off-topic.
- PMID 36634550 (DOI: 10.1016/j.anndiagpath.2022.152082): lung cancers with CNS metastases cataloguing MYC amplification and EML4-ALK rearrangement. Co-mention only; off-topic.
- PMID 41818443 (DOI: 10.1097/PAS.0000000000002536): ALK-fusion Spitz neoplasms with c-MYC amplification and EML4 as a fusion partner. Co-mention only; off-topic and wrong tissue.
- PMID 41717049 (DOI: 10.1016/j.jtocrr.2025.100934): case report of novel ALK fusions with MYC amplification at progression. Co-mention only; off-topic.
- PMID 35328282 (DOI: 10.3390/diagnostics12030729): analytic validation of a liquid-biopsy panel detecting MYC amplification and EML4-ALK fusions. Assay validation; off-topic.
- PMID 32873634 (DOI: 10.1158/0008-5472.CAN-20-2002): p53 DNA-binding cooperativity and Myc-driven lymphoma in mice. Off-topic for EML4.

### Open questions for researcher judgment
- Whether a single preliminary study with one cell line and no loss-of-function control is sufficient basis for a topology edge. The verdict is "supported" on the letter of the evidence (direct promoter binding plus a measured expression change), but confidence is low and no independent confirmation was found.
- Whether the model's EML4 node represents expression of the fusion transcript (where the evidence applies) or the partner moiety as a structural entity (where a transcriptional input is less meaningful).
- Whether the TP53-mutant context of the supporting experiment matches the project's generic ALK-positive NSCLC cell; if TP53 is not represented in the model, the edge would be applied outside the context in which it was demonstrated.
- The reciprocal ALK-to-MYC direction, suggested as a possible feedback loop, was outside this edge's scope and would need its own review.

```yaml
{"verdict": "supported", "interaction_type": "transcriptional", "confidence": "low", "supporting_pmids": ["29885057"], "excluded_pmids": ["30290287", "34630126", "37813016", "35123209", "34058070", "23289484", "27835869", "34503236", "26880345", "27063727", "36108931", "36634550", "41818443", "41717049", "35328282", "32873634"], "edge": ["MYC", "candidate", "EML4"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
