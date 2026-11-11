## Edge: ALK -> SHC1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Review scope: candidate-node review (shortlist A, SHC1). Literal edge [ALK, stimulation, SHC1]. Context: human EML4-ALK variant 1 lung adenocarcinoma. Source: PubMed via the configured MCP. One search_articles call was made for this edge (it already had PMIDs). Abstracts were reviewed for every cited article. For the H3122 interactome study [27811184], the PMC full text (PMC5377910) was too large for the tool output, so only targeted keyword passages (SHC1, GRB2, PIK3R2, GAB1, PTPN11) were read. The rest of that full text was not read.

### Evidence summary
Many independent studies show that ALK-containing kinases bind SHC adaptors and phosphorylate them on tyrosine. These include full-length ALK in neuronal and neuroblastoma cells, and NPM-ALK, TFG-ALK and ATIC-ALK fusions in lymphoma models. In PC12 cells, SHC docks directly on the ALK phosphotyrosine motif NPTpY1507 and is needed for ALK-driven ERK activation. In the model's own context (EML4-ALK V1, H3122 cells), SHC1 co-purifies with tagged EML4-ALK, and crizotinib releases SHC1 from the complex. SHC1 knockdown has modest effects on pERK and viability, while GRB2 knockdown has stronger ones. The edge exists, runs from ALK to SHC1, and is positive (ALK phosphorylates SHC1 and recruits it). Evidence that the interaction is direct is strongest outside EML4-ALK.

### Supporting evidence
- PMID 27811184 (DOI: 10.1126/scisignal.aaf5011): Human EML4-ALK V1 NSCLC cells (H3122; also STE1 for knockdowns). Methods: tandem affinity purification with mass spectrometry, tyrosine phosphoproteomics and an shRNA screen. SHC1 and GRB2 were in the EML4-ALK interactome, and crizotinib dissociated both from the EML4-ALK complex. SHC1 siRNA modestly reduced viability and pERK, more in STE1 than in H3122. Direct physical association (co-complex, not necessarily binary). Full text was read only partially (targeted passages).
- PMID 39310759 (DOI: 10.1016/j.isci.2024.110846): ALK-rearranged NSCLC patient-derived xenograft, crizotinib-resistant mice. Phosphoproteomics plus knockdown. SHC1 phosphorylation rose in resistant tumours, and SHC1 knockdown re-sensitised ALK-driven cells to crizotinib. Indirect for ALK->SHC1 (SHC1 may be phosphorylated by bypass kinases such as AXL). Supports SHC1 functional relevance in ALK+ NSCLC. Abstract only.
- PMID 17274988 (DOI: 10.1016/j.febslet.2007.01.039): Rat PC12 cells, full-length ALK activated by antibody. Shc was recruited to the consensus NPTpY1507 site on ALK and phosphorylated. Shc contributed to ALK-dependent MAPK activation and neuronal differentiation. Direct docking site. Abstract only.
- PMID 15226403 (DOI: 10.1242/jcs.01183): Human neuroblastoma SK-N-SH, full-length ALK stimulated by agonist antibody. ALK activation induced Shc tyrosine phosphorylation and Shc-ALK interaction, with ERK activation. Direct association by co-IP. Abstract only.
- PMID 17110082 (DOI: 10.1016/j.cellsig.2006.09.007): NPM-ALK in Jurkat and other cell lines, mutagenesis plus reporter assays. Autophosphorylated Y567 was associated with Shc binding. TRE/AP-1 transcription depended on both Ras and Shc. Direct docking site in NPM-ALK numbering. Abstract only.
- PMID 33619116 (DOI: 10.1158/0008-5472.CAN-20-2297): Primary human T cells transduced with NPM-ALK. An NPM-ALK mutant that could not bind GRB2/SOS, SHC1, SHC4 and UBASH3B failed to transform T cells. Direct complex formation. Abstract only.
- PMID 11943732 (DOI: 10.1016/S0002-9440(10)62574-6): NIH-3T3 cells expressing TFG-ALK fusion variants (ALCL-derived). TFG-ALK formed stable complexes with Shc, Grb2 and PLC-gamma, as NPM-ALK does. Co-IP. Abstract only.
- PMID 10706082 (DOI: none): Mouse fibroblasts expressing ATIC-ALK (ALCL-derived). The fusion formed complexes with Grb2 and Shc and induced Shc tyrosine phosphorylation. Abstract only.
- PMID 11888936 (DOI: none): Human ALK+ ALCL cells. The HSP90 inhibitor 17-AAG lowered NPM-ALK levels and phosphorylation and weakened its association with Shc, Grb2, PLC-gamma and IRS-1. Indirect perturbation of a direct association. Abstract only.
- PMID 14586401 (DOI: 10.1038/sj.onc.1207048): Mouse Vav-NPM-ALK transgenic B-cell lymphomas. Active NPM-ALK formed a multimeric complex with tyrosine-phosphorylated Shc in primary tumour tissue. Abstract only.
- PMID 11278720 (DOI: 10.1074/jbc.M010660200): ALK-expressing cell lines stimulated with pleiotrophin. Pleiotrophin induced phosphorylation of ALK, IRS-1, Shc, PLC-gamma and PI3K. Indirect. The ligand claim comes from this study and is not evaluated here. Abstract only.
- PMID 41790556 (DOI: 10.1016/j.celrep.2026.117046): Infant-type hemispheric glioma ALK fusions (CCDC88A::ALK, PPP1CB::ALK) expressed in cell models. Affinity-purification mass spectrometry showed that the ALK fusion proteins interact with SHC1/SHC3. Direct interaction per AP-MS. Abstract only.

### Conflicting or context-specific evidence
- The EML4-ALK data [27811184] suggest SHC1 matters less than GRB2 functionally in H3122 cells. The knockdown effect was modest and depended on the cell line.
- SHC1 is also phosphorylated by bypass RTKs in ALK-TKI-resistant tumours [39310759]. So SHC1 phosphorylation is not specific to ALK under TKI pressure.
- No study found here mapped the SHC1 docking site on EML4-ALK itself. The direct-site evidence comes from full-length ALK [17274988] and NPM-ALK [17110082]. Both retain the ALK cytoplasmic region present in EML4-ALK, but transferring the site to EML4-ALK is an inference.

### Excluded references
- PMID 12185581 (DOI: 10.1038/sj.onc.1205735): Off-target paralog. Shows that ALK phosphorylates ShcC (SHC3) in neuroblastoma, not SHC1. Relevant to the ALK–SHC family only.
- PMID 16713569 (DOI: 10.1016/j.cell.2006.03.032): Abstract insufficient. Large-scale ataxia yeast two-hybrid interactome. The abstract mentions neither ALK nor SHC1.
- PMID 23331499 (DOI: 10.1186/1752-0509-7-7): Database resource (SignaLink 2), not primary evidence for this edge.
- PMID 9174053 (DOI: 10.1038/sj.onc.1201062): Abstract insufficient. Cloning and expression of full-length ALK. The abstract does not address SHC.
- PMID 22347506 (DOI: 10.1371/journal.pone.0031733): Off-topic. Concerns LTK mutants and Shc, not ALK.

### Open questions for researcher judgment
- Should the SHC1 route be modelled separately from direct ALK->GRB2 recruitment? NPM-ALK binds GRB2 at several sites, so SHC1 may be partly redundant with an ALK->GRB2 edge.
- Should SHC1 be included as a node because of its reported role in ALK-TKI resistance [39310759], given that the model is centred on the TKI-naive state?
- The NPTpY1507 docking site and SHC1 recruitment efficiency have not been shown for EML4-ALK V1 specifically, and the abstracts cannot resolve this.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["27811184", "39310759", "17274988", "15226403", "17110082", "33619116", "11943732", "10706082", "11888936", "14586401", "11278720", "41790556"], "excluded_pmids": ["12185581", "16713569", "23331499", "9174053", "22347506"], "edge": ["ALK", "stimulation", "SHC1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
