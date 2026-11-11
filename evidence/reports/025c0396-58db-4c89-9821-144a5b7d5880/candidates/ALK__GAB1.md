## Edge: ALK -> GAB1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** low

Review scope: candidate-node review (shortlist A, GAB1). Literal edge [ALK, stimulation, GAB1]. Context: human EML4-ALK V1 lung adenocarcinoma. This was a PMID-less candidate (GAB1 is absent from the current OmniPath build). Two bounded search_articles calls were made: ALK/fusion AND GAB1/GAB2, and EML4-ALK/H3122 phosphoproteomics/interactome. No related-article lookup was used. Abstracts only, except for targeted passages of the H3122 interactome study [27811184] (partial full text; the full PMC text was too large for the tool output and was not completely read).

### Evidence summary
Two studies support ALK-dependent GAB1 tyrosine phosphorylation. In ALK-mutated neuroblastoma (full-length ALK), ALK signalling preferentially phosphorylates GAB1, GAB2 and FRS2 to activate RAS-MAPK. In EML4-ALK V1 H3122 cells, GAB1 tyrosine phosphorylation falls with crizotinib, and GAB1 knockdown sensitised cells to alectinib. Whether ALK phosphorylates GAB1 directly or through GRB2-bound GAB1 is not established. In ALK+ NSCLC, the most prominent GAB1 literature describes GAB1 as an effector of MET (HGF) and Src bypass signalling in ALK-TKI resistance, not of EML4-ALK itself. For NPM-ALK, the reported docking protein is GAB2, not GAB1. Existence and positive sign are supported at low confidence. Directness is unresolved.

### Supporting evidence
- PMID 37686528 (DOI: 10.3390/cancers15174252): Human ALK-mutated neuroblastoma cell lines (full-length ALK), ALK and IGF1R inhibitors plus phospho-analysis. ALK signalling preferentially phosphorylated the adaptors GAB1, GAB2 and FRS2 to activate RAS-MAPK, while IGF1R favoured IRS2/PI3K-AKT. Phosphorylation dependence on ALK. Directness not stated. Neuroblastoma, not fusion. Abstract only.
- PMID 27811184 (DOI: 10.1126/scisignal.aaf5011): Human EML4-ALK V1 NSCLC (H3122), tyrosine phosphoproteomics plus shRNA screen. GAB1 was among proteins whose tyrosine phosphorylation was reduced by crizotinib, and GAB1 knockdown sensitised H3122 to alectinib. GAB1 is also named among adaptor-associated pathways in the crizotinib-regulated phosphoproteome. Indirect (ALK-activity dependence). Partial full text (targeted passages).

### Conflicting or context-specific evidence
- In ALK-rearranged NSCLC, GAB1 is repeatedly reported downstream of MET and Src in ALK-TKI resistance, not downstream of ALK. HGF/MET-activated GAB1 drives resistance to TAE684 or alectinib, and MET/Src co-activation stabilises GAB1 in alectinib-resistant H3122/H2228 subclones (see the excluded references below). These studies show GAB1 is a relevant bypass node in this disease, but they do not support the ALK -> GAB1 edge.
- In NPM-ALK lymphoma, the GAB-family protein found in the NPM-ALK–SHP2–GRB2 complex is GAB2 (the NPM-ALK/Shp2 study cited in the ALK__PTPN11 report). This suggests GAB1 versus GAB2 usage may depend on context.
- The EML4-ALK GAB1 evidence [27811184] comes from a large screen read only in targeted passages. The size of the crizotinib-induced change in GAB1 pTyr and the strength of the knockdown effect were not assessed in this review.

### Excluded references
- PMID 22553343 (DOI: 10.1158/1078-0432.CCR-11-2972): Context-specific, does not support ALK -> GAB1. In EML4-ALK lung cancer cells, HGF activated Met/Gab1 and triggered TAE684 resistance. GAB1 here sits downstream of MET.
- PMID 32041944 (DOI: 10.1038/s41419-020-2307-5): Context-specific, does not support ALK -> GAB1. In ALK+ NSCLC cells, HGF/MET–Gab1 mediated alectinib resistance, which metformin overcame by disrupting MET–Gab1.
- PMID 42492818 (DOI: 10.1016/j.cellsig.2026.112750): Context-specific, does not support ALK -> GAB1. In alectinib-resistant H3122/H2228 subclones, MET/Src co-activation upregulated and stabilised Gab1, and Gab1 knockdown resensitised cells.
- PMID 17483340 (DOI: 10.1158/0008-5472.CAN-06-4350): Paralog. The NPM-ALK complex contains GAB2 (not GAB1) with Shp2 and Grb2.
- PMID 34589930 (DOI: 10.1016/j.jtocrr.2020.100023): Off-topic. Reports an EIF4G2-GAB1 fusion at EGFR-TKI resistance. No ALK–GAB1 signalling.
- PMID 33532178 (DOI: 10.1016/j.apsb.2020.07.010): Review of SHP2 inhibitor chemistry. No primary ALK–GAB1 data.
- PMID 16135792 (DOI: 10.1128/MCB.25.18.8001-8008.2005): Off-topic for this edge. Gab2 (not Gab1) binding to p85 within the BCR/ABL fusion-kinase network.

### Open questions for researcher judgment
- If GAB1 is added only for the TKI-naive EML4-ALK state, the evidence is thin: one partially read EML4-ALK screen and one neuroblastoma study. Its main documented value in ALK+ NSCLC is as a MET/Src bypass integrator, which matters only if MET/HGF-driven resistance is in scope.
- Direct ALK phosphorylation of GAB1 versus GRB2-mediated recruitment is unresolved. If GAB1 is added, the researcher must decide whether to anchor it as ALK -> GAB1 or GRB2 -> GAB1.
- Whether GAB2 should be considered instead of, or alongside, GAB1 is unresolved.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "low", "supporting_pmids": ["37686528", "27811184"], "excluded_pmids": ["22553343", "32041944", "42492818", "17483340", "34589930", "33532178", "16135792"], "edge": ["ALK", "stimulation", "GAB1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
