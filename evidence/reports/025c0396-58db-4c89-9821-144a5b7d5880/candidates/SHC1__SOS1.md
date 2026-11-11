## Edge: SHC1 -> SOS1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: candidate-node review (shortlist A, SHC1). Literal edge [SHC1, stimulation, SOS1]. Context: human EML4-ALK V1 lung adenocarcinoma. The OmniPath references for this edge are generic (non-ALK). As instructed, they were not all fetched. One targeted search_articles call was made, plus metadata for one supplied generic reference (12577067). The supplied generic references 10025673 and 10570290 were not retrieved, so they are neither cited nor evaluated. Abstracts only, except for targeted passages of the H3122 interactome study [27811184] (partial full text).

### Evidence summary
The classical mechanism is well established. Tyrosine-phosphorylated SHC binds the GRB2 SH2 domain, and GRB2 is constitutively bound to SOS through its SH3 domains. So SHC1 recruits SOS1 indirectly, through GRB2, and this promotes Ras-GTP loading. Direct SHC1–SOS1 binding is not supported by the reviewed abstracts. In ALK contexts, an EML4-ALK–SHC1–GRB2 complex exists in H3122 cells, and an NPM-ALK mutant unable to bind GRB2/SOS and SHC1 fails to transform T cells. The direction (SHC1 upstream of SOS1) and positive sign are supported, but the edge is indirect and mediated by GRB2, which is already a model seed.

### Supporting evidence
- PMID 1465135 (DOI: 10.1038/360689a0): Mammalian cell lines and PC12 cells, biochemistry plus overexpression. Tyrosine-phosphorylated Shc forms a complex with the Grb2/Sem-5 SH2 domain, and Shc overexpression induced Ras-dependent neurite outgrowth. Links SHC to Ras through GRB2. Indirect for SOS1. Abstract only.
- PMID 8808687 (DOI: none): Human T47D and mouse NOG-8 mammary cells, prolactin stimulation, co-IP. Grb2 and Sos associated with phosphorylated SHC within minutes, followed by a rise in ras-GTP. Supports a SHC–GRB2–SOS complex. Abstract only.
- PMID 27811184 (DOI: 10.1126/scisignal.aaf5011): Human EML4-ALK V1 NSCLC cells (H3122, STE1), AP-MS and siRNA. SHC1 and GRB2 co-purify with EML4-ALK, and the authors describe a functional EML4-ALK–SHC1–GRB2 complex. SOS1 was not reported in the passages read, so this supports only the SHC1->GRB2 leg in context. Partial full text (targeted passages).
- PMID 33619116 (DOI: 10.1158/0008-5472.CAN-20-2297): Primary human T cells with NPM-ALK. An NPM-ALK mutant deficient in binding GRB2/SOS and SHC1/SHC4 complexes did not transform. Shows SHC1 and GRB2/SOS are co-recruited by an ALK fusion, but does not separate SHC1-dependent from direct GRB2 recruitment. Abstract only.
- PMID 17110082 (DOI: 10.1016/j.cellsig.2006.09.007): NPM-ALK in Jurkat and other cell lines. AP-1/TRE transcription depended on both Shc and Ras activity. Indirect functional support for a SHC -> Ras route in ALK-fusion signalling. Abstract only.

### Conflicting or context-specific evidence
- In ALK fusions, GRB2 can bind the kinase directly at several sites, independent of SHC1. This was shown for NPM-ALK (see the GRB2 study surfaced in the PTPN11 reviews, cited in the ALK__PTPN11 report). So SHC1 is one of at least two parallel routes to GRB2–SOS1, not the only one.
- In H3122 cells, SHC1 knockdown had weaker effects on pERK and viability than GRB2 knockdown [27811184]. This is consistent with SHC1 being a partly redundant input.

### Excluded references
- PMID 12577067 (DOI: 10.1038/nbt790): Abstract insufficient for this edge. SILAC proteomics in HeLa cells shows that the GRB2 SH2 domain binds phosphorylated EGFR and Shc after EGF stimulation. Supports SHC–GRB2 binding but does not address SOS1. Generic EGF context.
- PMID 8662746 (DOI: 10.1074/jbc.271.23.13342): Abstract insufficient for this edge. Shc–Grb2 complex after FcgammaRI cross-linking in U937 cells. SOS is not addressed. Off-context (myeloid FcR signalling).

### Open questions for researcher judgment
- Since GRB2 is already a seed, the mechanistically exact representation would be SHC1 -> GRB2 rather than SHC1 -> SOS1. Whether the max_len=1 OmniPath build will contain SHC1 -> GRB2 needs checking in NeKo. This review cannot determine it.
- The generic OmniPath references 10025673 and 10570290 were not reviewed (bounded retrieval). If the researcher wants a literature-derived tag for this exact SHC1 -> SOS1 edge, a dedicated review of those references would be needed.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["1465135", "8808687", "27811184", "33619116", "17110082"], "excluded_pmids": ["12577067", "8662746"], "edge": ["SHC1", "stimulation", "SOS1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
