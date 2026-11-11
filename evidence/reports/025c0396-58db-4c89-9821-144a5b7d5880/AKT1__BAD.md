## Edge: AKT1 -> BAD

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** high

### Evidence summary
This review covers a sample of 10 of the 96 linked references (curated-source-first sample supplied by the orchestrator), assessed at abstract level only; no search was needed. Four independent experimental studies show that growth-factor- or cytokine-activated AKT phosphorylates BAD in vitro and in cells (mainly Ser136 in mouse numbering), which suppresses BAD-induced apoptosis and releases BAD from anti-apoptotic partners (9346240, 9381178, 9651683, 10383455). No sampled reference supports an activating effect of AKT on BAD's pro-apoptotic function; the "bimodal" annotation could not be traced to any reference in this sample. Proposed sign for the model: inhibition. Directness: direct (AKT phosphorylates BAD; Ser136 is the AKT-specific site). Context: generic. The studies used mouse fibroblasts and neurons, IL-3-dependent haematopoietic cells, a human kidney cell line and HeLa cells, not ALK-positive NSCLC.

### Supporting evidence
- PMID 9346240 (DOI: 10.1016/s0092-8674(00)80405-5): Mouse 3T3 cells and primary neurons. Experimental study (in vitro kinase assay, cellular phosphorylation, site-specific BAD mutants), with IGF-I/PI3K stimulation. AKT phosphorylates BAD in vitro and in vivo and blocks BAD-induced neuronal death in a site-specific manner. Direct. Sign: inhibition of BAD.
- PMID 9381178 (DOI: 10.1126/science.278.5338.687): IL-3-dependent haematopoietic cell lines (mouse/human). Experimental study using PI3K inhibitors and active versus inactive AKT. IL-3-induced BAD phosphorylation depends on PI3K, and active AKT phosphorylates BAD in vitro and in vivo on the same residues used by IL-3. Direct. Sign: inhibition.
- PMID 9651683 (DOI: 10.1016/s0960-9822(98)70302-1): Human kidney-derived cell line with SCF/Kit receptor signalling. Experimental study (Kit gain-of-function mutant, phospho-site mapping, co-localisation). AKT mediates PI3K-dependent BAD phosphorylation, and only the AKT site Ser136 is essential for SCF-promoted survival; AKT and BAD interact and co-localise in cells. Direct. Sign: inhibition.
- PMID 10383455 (DOI: 10.1074/jbc.274.27.19411): HeLa cells treated with TNF. Experimental study (wortmannin; dominant-negative PI3K and AKT; constitutively active AKT). TNF induces PI3K-dependent BAD Ser136 phosphorylation and moves BAD from mitochondria to the cytosol. Dominant-negative AKT makes TNF more cytotoxic and active AKT protects; the authors note that phosphorylation prevents BAD from binding BCL-XL. Mostly genetic/pharmacological evidence; consistent with a direct mechanism. Sign: inhibition.

### Conflicting or context-specific evidence
- No sampled reference shows AKT activating BAD. The source of the "bimodal" sign was not identified in this sample, and the other 86 linked references were not reviewed.
- BAD is also phosphorylated by other kinases, often at different sites: PKA and RSK at Ser112, and PAK1 at Ser112/Ser136 (see the excluded references below). In ALK-positive NSCLC, BAD inactivation therefore probably combines AKT input (Ser136) with input from the ERK/RSK arm. This redundancy matters if the model treats AKT1 as the only BAD inhibitor.
- No ALK-fusion or NSCLC-specific study is in the sample.

### Excluded references
- PMID 14737178 (DOI: 10.1038/sj.leu.2403241): narrative review of JAK/STAT, Raf/MEK/ERK, PI3K/AKT and BCR-ABL in leukaemia. The abstract does not address AKT-BAD specifically, so it is insufficient.
- PMID 16341064 (DOI: 10.1038/nrd1902): review of PI3K/AKT as a drug target. The abstract does not mention BAD (off-topic).
- PMID 10230394 (DOI: 10.1016/s1097-2765(00)80469-4): shows that mitochondria-anchored PKA phosphorylates BAD at Ser112. Different kinase; not evidence about AKT1.
- PMID 10558990 (DOI: 10.1126/science.286.5443.1358): shows that RSK, downstream of Ras-MAPK, phosphorylates BAD at Ser112. Different kinase; not evidence about AKT1.
- PMID 10611223 (DOI: 10.1128/MCB.20.2.453-461.2000): shows that PAK1 phosphorylates BAD at Ser112/Ser136. Different kinase; not evidence about AKT1.
- PMID 10722653 (DOI: 10.1074/jbc.275.12.8271): off-topic. Concerns AKT Ser473 autophosphorylation; no BAD data.

### Open questions for researcher judgment
- Whether the BAD node should also receive the ERK/RSK arm (via MAPK1/3, or via RAF1/BRAF as in the companion reviews). That decides whether AKT1 should be the only BAD inhibitor or one of several inputs combined with OR in the Boolean rule.
- The evidence is abstract-level and comes from non-NSCLC systems. Its relevance to ALK-positive lung adenocarcinoma is assumed from how conserved the mechanism is, not shown directly.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "high", "supporting_pmids": ["9346240", "9381178", "9651683", "10383455"], "excluded_pmids": ["14737178", "16341064", "10230394", "10558990", "10611223", "10722653"], "edge": ["AKT1", "bimodal", "BAD"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
