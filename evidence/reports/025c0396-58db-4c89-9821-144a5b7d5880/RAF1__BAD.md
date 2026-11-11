## Edge: RAF1 -> BAD

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

### Evidence summary
This review covers a sample of 10 of the 28 linked references (curated-source-first sample), assessed at abstract level; no search was performed. Three experimental studies support RAF1 (Raf-1/CRAF) inactivating BAD. Mitochondria-targeted active Raf-1 protected cells from apoptosis and led to BAD phosphorylation (8929532). Pak1-phosphorylated Raf-1 (Ser338/339) moves to mitochondria, phosphorylates BAD at Ser112, binds BCL2 and coincides with loss of the BCL2-BAD complex (15849194). Raf-1 kinase activity, together with the adaptor Grb10, is required for PI3K/AKT- and MAPK-pathway-dependent BAD phosphorylation and inactivation (17535812). The other seven sampled references are reviews or unrelated IGF-system papers. Proposed sign for the model: inhibition. Directness: partly unresolved. 15849194 reports direct mitochondrial Raf-1 phosphorylation of BAD Ser112; 8929532 hedges on whether BAD is the direct substrate; 17535812 places Raf-1 upstream of AKT/MAPK-dependent BAD phosphorylation (indirect, e.g. via MEK-ERK-RSK). Context: generic. Sources are mouse fibroblasts (NIH 3T3, knockout MEFs), human breast cancer cells and other cultured lines, not NSCLC.

### Supporting evidence
- PMID 15849194 (DOI: 10.1074/jbc.M413374200): NIH 3T3 and other mammalian cell lines. Experimental study (Raf-1 phospho-site mutants, mitochondrial fractionation, co-immunoprecipitation). Pak1 phosphorylation of Raf-1 at Ser338/339 sends Raf-1 to mitochondria, where it phosphorylates BAD Ser112. Raf-1-BCL2 complex formation coincides with loss of BCL2-BAD binding; Src-activated Raf-1 instead signals only to MAPK. Direct (as reported). Sign: inhibition.
- PMID 8929532 (DOI: 10.1016/s0092-8674(00)81383-5): Cultured mammalian cells. Experimental study (GFP-Raf-1, organelle-targeted active Raf-1, kinase-inactive mutant). Mitochondria-targeted active Raf-1 protected from apoptosis and caused BAD phosphorylation, whereas plasma-membrane-targeted Raf-1 activated ERK1/2 without protection. The authors leave open whether BAD is the direct substrate. Direct or indirect unresolved. Sign: inhibition.
- PMID 17535812 (DOI: 10.1074/jbc.M611066200): Mouse embryonic fibroblasts from Grb10- and Raf-1-knockout mice and human breast cancer cells. Experimental study (knockout, siRNA, BAD serine mutants, inhibitors). Without Raf-1 or Grb10, cells are much more sensitive to BAD-induced apoptosis; Raf-1 kinase activity and Grb10 binding are needed for PI3K/AKT- and MAPK-dependent BAD phosphorylation and inactivation. Indirect (scaffolded upstream kinase). Sign: inhibition.

### Conflicting or context-specific evidence
- Directness: whether Raf-1 phosphorylates BAD directly or acts through MEK-ERK-RSK (Ser112) and/or AKT (Ser136) is not settled by these abstracts. 8929532 hedges, and 17535812 implies an upstream role. Ser112 is also a documented site for RSK and PKA (10558990, 10230394; excluded below as other kinases).
- The mitochondrial, MEK-independent anti-apoptotic Raf-1 function depends on how Raf-1 is activated (Pak1 versus Src; 15849194). In ALK-positive NSCLC, RAF1 is activated mainly through RAS, and how much of it is directed to mitochondria is unknown.
- No NSCLC- or ALK-specific data are in the sample.

### Excluded references
- PMID 10826997 (DOI: 10.1152/ajpendo.2000.278.6.E967): review of IGF-binding proteins. Off-topic.
- PMID 12107820 (DOI: 10.1038/sj.cdd.4401070): review of Raf and apoptosis; no abstract available, so insufficient.
- PMID 12175651 (DOI: 10.1016/s1096-6374(02)00017-5): review of IGF survival signalling. The abstract does not address Raf-1-BAD.
- PMID 12444011 (DOI: 10.1152/ajpgi.00310.2002): IGF-I/PI3K/p70S6K in intestinal smooth muscle. Off-topic.
- PMID 12767520 (DOI: 10.1016/s0304-3835(03)00159-9): review of the IGF system and cancer. Off-topic.
- PMID 16931767 (DOI: 10.1210/er.2006-0001): review of the IGF system in cancer. Off-topic.
- PMID 19030972 (DOI: 10.1007/s10911-008-9100-x): review of IGF-I and insulin in breast cancer. Off-topic.
- PMID 10558990 (DOI: 10.1126/science.286.5443.1358): cross-edge reference. RSK phosphorylates BAD Ser112 downstream of Ras-MAPK. Different kinase; cited only as context on Ser112 redundancy.
- PMID 10230394 (DOI: 10.1016/s1097-2765(00)80469-4): cross-edge reference. PKA phosphorylates BAD Ser112. Different kinase; cited only as context on Ser112 redundancy.

### Open questions for researcher judgment
- If the model contains RAF1 -> MAP2K1/2 -> MAPK1/3, a RAF1 -| BAD edge partly duplicates the ERK/RSK route. Keeping it is justified mainly by the reported mitochondrial, MEK-independent mechanism (15849194, 8929532).
- Whether to keep both RAF1 -| BAD and BRAF -| BAD (companion report). BRAF evidence is thinner and rests on one study at a non-canonical site.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["15849194", "8929532", "17535812"], "excluded_pmids": ["10826997", "12107820", "12175651", "12444011", "12767520", "16931767", "19030972", "10558990", "10230394"], "edge": ["RAF1", "bimodal", "BAD"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
