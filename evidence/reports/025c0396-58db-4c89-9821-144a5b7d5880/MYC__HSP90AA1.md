## Edge: MYC -> HSP90AA1

**Verdict:** supported
**Interaction type:** transcriptional
**Confidence:** medium

Review scope: literal OmniPath edge [MYC, stimulation, HSP90AA1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links one reference [12644583], which was retrieved. It describes only a c-Myc/HSP90 protein complex, so one search_articles call was made: c-Myc/Myc AND HSP90A/Hsp90alpha/HSP90AA1/heat shock protein 90 in title, with transcription/promoter/expression. It returned 14 hits; the first 10 were screened by metadata. Access was abstract-level only; no full text was read. Model note: HSP90AA1 stands for chaperone availability for clients (HSP90AA1 -> AKT1, EGFR, ERBB2, RAF1, EML4 already exist).

### Evidence summary
The linked reference does not support causal regulation: HSP90 and c-Myc co-occur in a DNA-binding complex on the connexin-43 promoter (co-complex/binding). The search found a dedicated study showing c-Myc directly activates HSP90A (HSP90AA1) transcription through a c-Myc binding site in the proximal promoter, in several tissues and independently of proliferation. HSP90A overexpression transformed Rat1a cells, and HSP90A knockdown reduced transformation [14724288]. A hepatocellular carcinoma study adds an indirect route: c-MYC induces the F-box protein FBXL6, which ubiquitinates (K63) and stabilises HSP90AA1 [32576198]. Several other hits describe the reverse relationship, HSP90 stabilising MYC protein. Existence, direction and positive sign are supported. Proposed sign for the model: activation (transcriptional). Directness: direct transcriptional activation of the HSP90AA1 promoter [14724288]; also indirect via FBXL6-mediated HSP90AA1 stabilisation in HCC [32576198]. Boolean role: amplifying/permissive. MYC raises HSP90AA1 levels, but no abstract shows HSP90 availability is absent or limiting without MYC. HSP90 is abundant and has MYC-independent basal and stress-induced expression, so MYC is not a gate for chaperone availability.

### Supporting evidence
- PMID 14724288 (DOI: 10.1074/jbc.M308842200): Human (HeLa, U937 and others) and rodent (Rat1a, NIH3T3) cells, plus in vivo tumour assays; experimental (promoter mapping, chromatin binding, reporter assays, siRNA). c-Myc directly activated HSP90A transcription via a c-Myc binding site in the proximal promoter, in multiple tissues and independently of proliferation. HSP90A overexpression transformed Rat1a cells, and HSP90A knockdown reduced transformation of HeLa and Myc-transformed cells. Direct; transcriptional activation.
- PMID 32576198 (DOI: 10.1186/s12964-020-00604-y): Human hepatocellular carcinoma tissue and cell lines, mouse xenografts; experimental (IP/MS, ubiquitination assays, ChIP, luciferase). c-MYC bound the FBXL6 promoter and induced FBXL6, which K63-ubiquitinated and stabilised HSP90AA1; HSP90AA1 in turn stabilised c-MYC. Indirect MYC -> HSP90AA1 (protein stabilisation via FBXL6), forming a positive loop in HCC.

### Conflicting or context-specific evidence
- Much of the MYC-HSP90 literature describes the reverse: HSP90 chaperones and stabilises MYC protein, and HSP90 inhibitors lower MYC (Burkitt lymphoma, esophageal squamous carcinoma, HCC). That direction is not part of this edge and does not contradict it.
- A mantle cell lymphoma single-cell study identified HSP90AB1 (the beta paralog, not HSP90AA1) as a MYC target [38326887]. This supports MYC control of HSP90 genes but for the other isoform.
- Neither supporting study is in NSCLC or ALK-fusion cells. Whether MYC-driven HSP90AA1 induction materially changes client availability in EML4-ALK cells is not addressed.
- In the model, MYC -> HSP90AA1 -> {AKT1, RAF1, EGFR, ERBB2, EML4} -> ... -> MYC would form positive loops. If HSP90AA1 is OR-activated by MYC, these loops can latch ON and keep clients active after ALK TKI. The evidence supports the edge biologically but not a gating Boolean role.

### Excluded references
- PMID 12644583 (DOI: 10.1124/mol.63.4.821): Mouse NIH3T3-Ras and human MCF7-Ras cells; HSP90 and c-Myc co-occur in a complex binding the connexin-43 promoter and co-immunoprecipitate. Co-complex/binding; does not show MYC regulating HSP90AA1.
- PMID 38326887 (DOI: 10.1186/s40164-024-00484-9): Human mantle cell lymphoma single-cell RNA-seq; HSP90AB1 is a MYC target. Paralog (HSP90AB1), not HSP90AA1; context only.
- PMID 30453475 (DOI: 10.3390/cancers10110448): Burkitt lymphoma; HSP90 inhibition reduces MYC transcription and protein stability. HSP90 -> MYC (reverse direction).
- PMID 32308431 (DOI: 10.2147/OTT.S245813): Esophageal squamous carcinoma; HSP90 inhibitor ganetespib reduces MYC protein. HSP90 -> MYC (reverse direction).
- PMID 42546436 (DOI: 10.1016/j.bbadis.2026.168391): HCC; NLRC3 competes with HSP90 binding to TRAF6/MYC. HSP90 -> MYC stabilisation (reverse direction).
- PMID 39400638 (DOI: 10.1007/s12032-024-02412-7): Jurkat cells; a telomerase inhibitor lowered MYC and HSP90AA1 mRNA together. Correlation only; no causal MYC -> HSP90AA1 test.
- PMID 16444580 (DOI: 10.1007/s11010-006-2495-z): Review of c-Myc, hsp90 and telomerase in glioma. Review; background only.

### Open questions for researcher judgment
- Whether HSP90AA1 should be a dynamic node at all. The edge is biologically supported, but HSP90 availability is generally non-limiting. Treating HSP90AA1 as a constant permissive input (no incoming edges) avoids latching positive loops; keeping MYC -> HSP90AA1 adds positive feedback that the abstracts do not show to be rate-limiting.
- If retained, the HSP90AA1 rule needs a basal (MYC-independent) term so that HSP90AA1 does not depend entirely on MYC.

```yaml
{"verdict": "supported", "interaction_type": "transcriptional", "confidence": "medium", "supporting_pmids": ["14724288", "32576198"], "excluded_pmids": ["12644583", "38326887", "30453475", "32308431", "42546436", "39400638", "16444580"], "edge": ["MYC", "stimulation", "HSP90AA1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
