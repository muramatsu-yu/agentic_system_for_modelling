## Edge: PTPN11 -> SOS1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: candidate-node review (shortlist A, PTPN11/SHP2). Literal edge [PTPN11, stimulation, SOS1]. Context: human EML4-ALK V1 lung adenocarcinoma. The three supplied references were fetched, and one search_articles call was made. Abstracts only.

### Evidence summary
SHP2 acts upstream of SOS1 and positively regulates SOS1-dependent RAS-GTP loading. Two mechanisms are documented in the reviewed abstracts. First, phosphorylated SHP2 acts as an adaptor that recruits GRB2–SOS1 (FGF/FRS2 in PC12 cells). Second, SHP2 catalytic activity is needed for sustained MAPK output, and allosteric SHP2 inhibition disrupts SOS1-mediated RAS-GTP loading in human cancer models. Direct regulation of SOS1 itself by SHP2 (for example, SOS1 as a SHP2 substrate) is not shown in these abstracts. The edge is a functional, partly indirect positive coupling, often via GRB2. None of this evidence is specific to ALK.

### Supporting evidence
- PMID 9632781 (DOI: 10.1128/MCB.18.7.3966): Rat PC12 and mouse 3T3 cells, FGF stimulation, mutagenesis. Tyrosine-phosphorylated Shp2 bound to FRS2 forms a complex with Grb2 and Sos1. Shp2 catalytic activity is required for sustained MAP kinase activation. Direct complex formation (SHP2–GRB2–SOS1). Generic RTK context. Abstract only.
- PMID 30104724 (DOI: 10.1038/s41556-018-0169-1): Human cancer cell lines and xenografts with class 3 BRAF, NF1 loss or nucleotide-cycling KRAS, treated with the allosteric SHP2 inhibitor RMC-4550. SHP2 inhibition lowered RAS/MAPK signalling by disrupting SOS1-mediated RAS-GTP loading. Functional and indirect. Not ALK. Abstract only.
- PMID 35307375 (DOI: 10.1016/j.taap.2022.115988): Human KRAS-mutant NSCLC cell lines, hexachlorophene identified as a SHP2 inhibitor. Treatment suppressed SHP2 phosphorylation and formation of the SHP2/Grb2/Gab1/SOS1 complex, and inhibited RAS/MEK/ERK and PI3K/AKT. Indirect. The compound's selectivity is limited to the authors' panel. Abstract only.

### Conflicting or context-specific evidence
- The SHP2 -> SOS1 relationship is mechanistically heterogeneous. It runs through adaptor function (GRB2 recruitment via SHP2 tail phosphotyrosines) and through catalytic functions that may act on other substrates. Abstracts do not resolve which dominates in EML4-ALK cells.
- In the supporting abstracts, SOS1 involvement is inferred from complex formation [9632781, 35307375] or RAS-GTP loading [30104724]. None directly measured SOS1 GEF activity after SHP2 perturbation.
- No reviewed study tested this edge in ALK-fusion cells.

### Excluded references
- PMID 12577067 (DOI: 10.1038/nbt790): Off-topic for this edge. GRB2 SH2 interactome after EGF stimulation (EGFR, Shc). The abstract does not address SHP2–SOS1.
- PMID 9344843 (DOI: 10.1006/bbrc.1997.7480): Abstract insufficient. Epo/IL-3 induce CrkL association with SHP-2, Shc and Cbl in 32D cells, linked to C3G (a Rap GEF), not SOS1.
- PMID 36820830 (DOI: 10.1084/jem.20221563): Background assertion only. The abstract states that SHP2 acts upstream of SOS1/2 to enable RAS activation, but the study itself is a CRISPR screen for SHP2-inhibitor resistance and does not test SHP2–SOS1 coupling.
- PMID 40250775 (DOI: 10.1016/j.bbadis.2025.167859): Abstract insufficient. Metabolic drug combination in KRAS Q61H NCI-H460 cells suppresses "SHP2/SOS1/RAS/MAPK" signalling. Pathway co-modulation that does not isolate SHP2 -> SOS1.

### Open questions for researcher judgment
- Given that GRB2 and SOS1 are seeds, is a PTPN11 -> SOS1 edge preferable to PTPN11 -> GRB2 (adaptor route) or PTPN11 -> KRAS (see the companion report)? The literature supports SHP2 acting at the SOS1/RAS-loading step without fixing a single molecular target.
- A Boolean rule in which SHP2 is required for SOS1 activity may overstate dependence in the TKI-naive EML4-ALK state. The abstracts cannot quantify this.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["9632781", "30104724", "35307375"], "excluded_pmids": ["12577067", "9344843", "36820830", "40250775"], "edge": ["PTPN11", "stimulation", "SOS1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
