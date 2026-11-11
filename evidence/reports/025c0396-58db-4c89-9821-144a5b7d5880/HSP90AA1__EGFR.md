## Edge: HSP90AA1 -> EGFR

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

Literal queued edge: [HSP90AA1, undefined, EGFR]. The record has 12 linked references. This review covers a curated-source-first sample of 10 (12006493, 12471035, 16024644, 16849543, 18199556, 20029029, 23956138, 24189400, 24658140, 25402006); the other 2 linked references were not supplied or reviewed. No search was performed for this edge. Two references retrieved for sibling edges in this cluster are also used: 11071886 (from the HSP90AA1 -> ERBB2 set) and 24952482 (from the ALK -> HSP90 search). Source access: PubMed metadata and abstracts only.

### Evidence summary
Where HSP90 regulates EGFR, it does so positively: HSP90 (with CDC37) binds the receptor and protects it from ubiquitin-mediated degradation, so HSP90 inhibitors lower EGFR protein and downstream AKT signalling. The strength of this dependence depends strongly on receptor state. Nascent EGFR, the EGFRvIII mutant and NSCLC kinase-domain mutants (L858R, exon 19 deletions, L861Q) are sensitive clients. Mature wild-type EGFR needs much higher drug concentrations and longer exposure (16024644, 18199556) and, in one study, was resistant to geldanamycin and did not co-precipitate with HSP90 (11071886). The EML4-ALK NSCLC cells in this model carry wild-type EGFR. In such cells an HSP90 inhibitor did reduce EGFR protein (24952482), although the abstract does not give dose or kinetics. Proposed sign for the model: activation (permissive stabilisation). It is weaker for wild-type EGFR than for mutant EGFR. Directness: direct client-chaperone binding for nascent and mutant EGFR. For mature wild-type EGFR, whether the dependence is direct, or instead acts on the nascent pool, is unresolved.

### Supporting evidence
- PMID 16024644 (DOI: 10.1158/0008-5472.CAN-05-0933): NIH/3T3 cells expressing wild-type or mutant EGFR and human NSCLC lines (H1650, H3255, H1975); experimental. L858R and exon 19 deletion EGFR bound HSP90 and were degraded after 50 nM geldanamycin or within 4 h at 1 microM. Wild-type EGFR needed 200 nM or more and over 12 h for partial loss. Phospho-AKT and cyclin D1 fell. Direct; activation; much stronger for mutants.
- PMID 18199556 (DOI: 10.1158/0008-5472.CAN-07-1570): NIH/3T3 and human lung adenocarcinoma lines and xenografts; experimental. 17-AAG potently degraded common EGFR mutants and inhibited downstream signalling in vivo. Wild-type EGFR also fell but required higher drug concentration and longer exposure. Activation; graded by mutation status.
- PMID 16849543 (DOI: 10.1158/0008-5472.CAN-06-1042): Murine 32D cells expressing EGFR L861Q/L858R; experimental. Geldanamycin restored Cbl-mediated ubiquitination and ligand-induced downregulation of mutant EGFR, indicating that HSP90 shields mutant receptors from Cbl. Direct; activation (protection from downregulation); mutant-specific.
- PMID 12471035 (DOI: 10.1074/jbc.M209494200): Human glioblastoma cells expressing EGFRvIII; experimental (affinity purification, mass spectrometry). Nascent ER-resident EGFRvIII co-purified with HSP90, CDC37, Hsc70, Grp94 and BiP. Geldanamycin and radicicol lowered EGFRvIII expression. Direct; activation; mutant receptor, nascent pool.
- PMID 24952482 (DOI: 10.18632/oncotarget.2055): Human EML4-ALK NSCLC cells; experimental. An Hsp90 inhibitor suppressed EGFR (and ALK, MET, AKT) protein and induced apoptosis even when EGFR ligands or HGF were present. Activation; model-relevant context (wild-type EGFR in ALK-rearranged NSCLC). The abstract does not give dose or kinetics.
- PMID 11071886 (DOI: 10.1074/jbc.M006864200): COS and tumour cell lines; experimental (chimeric receptors, deletion constructs). Both nascent and mature ErbB2 were geldanamycin-sensitive, but only nascent ErbB1 (EGFR) was. HSP90 co-precipitated with ErbB2 constructs containing the kinase domain but not with ErbB1. Context-limiting evidence: mature wild-type EGFR is at most a weak HSP90 client.

### Conflicting or context-specific evidence
- Wild-type versus mutant: the strongest evidence comes from EGFR mutants (L858R, exon 19 deletions, L861Q, EGFRvIII), which are not present in EML4-ALK-driven NSCLC. For mature wild-type EGFR, results range from no geldanamycin sensitivity and no detectable HSP90 co-precipitation (11071886) to partial depletion at higher doses and longer exposure (16024644, 18199556) to depletion in EML4-ALK NSCLC cells (24952482).
- In the EML4-ALK setting, EGFR is relevant mainly as a bypass/resistance pathway activated by EGF-family ligands during ALK-TKI treatment (24952482). HSP90 inhibition suppressed both ALK and EGFR there.

### Excluded references
- PMID 12006493 (DOI: 10.1093/emboj/21.10.2407): Human cell lines; TKIs and geldanamycin drive chaperone-mediated degradation of ErbB receptors. The abstract describes ErbB-2 specifically, and EGFR-specific HSP90 data are not stated; abstract insufficient for this edge. It is used as support for HSP90AA1 -> ERBB2.
- PMID 20029029 (DOI: 10.1126/scisignal.2000576): Membrane yeast two-hybrid EGFR interactome; HDAC6 regulates EGFR trafficking. The abstract does not mention HSP90; off-topic.
- PMID 23956138 (DOI: 10.1002/pmic.201300154): A431 EGFR co-precipitation proteomics. Binding-level only; HSP90 not mentioned in the abstract.
- PMID 24189400 (DOI: 10.1038/msb.2013.61): Interactome of mutant EGFR in lung cancer cells. Binding-level; the abstract gives no HSP90 data.
- PMID 24658140 (DOI: 10.1038/nmeth.2895): MaMTH membrane two-hybrid method paper. Binding-level method; HSP90 not discussed in the abstract.
- PMID 25402006 (DOI: 10.1038/nmeth.3178): Computational proteome-wide PPI prediction (FpClass). Computational prediction; no experimental direction or sign.

### Open questions for researcher judgment
- With wild-type EGFR in this model, should HSP90AA1 -> EGFR be retained as a permissive activation? It only matters if an HSP90-inhibitor perturbation is added; otherwise HSP90AA1 is presumably constant.
- The dose and kinetic dependence for wild-type EGFR (nascent versus mature pool) cannot be captured in an asynchronous Boolean model. This edge would represent an approximation in which HSP90 inhibition lowers EGFR availability.

```yaml
{"verdict": "context-dependent", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["16024644", "18199556", "16849543", "12471035", "24952482", "11071886"], "excluded_pmids": ["12006493", "20029029", "23956138", "24189400", "24658140", "25402006"], "edge": ["HSP90AA1", "undefined", "EGFR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
