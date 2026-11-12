## Edge: PLCG1 -> EGFR

**Verdict:** contradicted
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [PLCG1, stimulation, EGFR] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 21 unique references to this edge. This review covers a curated-source-first sample of 10 of those 21, as supplied by the orchestrator. All 10 were retrieved. They resolved only binding and the reverse direction, so one bounded search_articles call was made: Thr654 synonyms[Title/Abstract] AND protein kinase C/phospholipase C/transmodulation[Title] AND EGF receptor[Title]. It returned 13 hits, all retrieved as metadata. Access was abstract-level only.

### Evidence summary
The linked references describe PLC-gamma1 as an EGFR substrate and SH2-domain binding partner. EGFR phosphorylates PLC-gamma Tyr472/771/783/1254, and the PLC-gamma SH2 binds EGFR pY992. That is the reverse direction (EGFR -> PLCG1) plus binding. No reviewed abstract shows PLC-gamma1 activating EGFR. The searched literature documents a feedback loop: EGF activates phospholipase C, producing diacylglycerol, which activates protein kinase C. PKC then phosphorylates EGFR Thr654, which attenuates EGFR tyrosine kinase activity, autophosphorylation, high-affinity ligand binding and surface availability. An Ala654 receptor showed enhanced EGF-stimulated inositol phosphate production, and PKC inhibition enhanced EGFR activation in A431 cells. The functional influence of the PLCG1 arm on EGFR is therefore negative and indirect, which contradicts the database "stimulation". This feedback is partial. A Thr654 phosphomimetic only modulated, and did not block, EGFR signalling. Some PKC effects on EGFR affinity do not need Thr654. In one context, sustained PKC/Thr654 phosphorylation protected EGFR from EGF-induced degradation. Proposed sign for the model: none (remove edge). If the researcher chooses to represent the DAG/PKC feedback, its sign must be inhibition and it should not act as a veto. Directness: indirect via DAG -> PKC -> EGFR Thr654 (PKC is not a model node). Boolean role: n.a. (if retained as inhibition: attenuating only, not sufficient to switch EGFR off).

### Supporting evidence
- PMID 1689310 (DOI: none): Bovine brain PLC-gamma and EGFR kinase in vitro; biochemical. EGFR phosphorylates PLC-gamma Tyr472, 771, 783 and 1254. Reverse direction (EGFR -> PLCG1). Abstract only.
- PMID 7693694 (DOI: none): Immunoprecipitated EGFR, GST-SH2 fusions, EGFR mutants; biochemical. The PLC-gamma SH2 domain binds activated EGFR at pY992. Binding downstream of EGFR activation. Abstract only.
- PMID 16273093 (DOI: 10.1038/nature04177): Human SH2/PTB domain microarrays against ErbB phosphopeptides; biochemical. Quantitative SH2-domain binding to EGFR phosphosites. Binding only; no regulatory direction. Abstract only.
- PMID 9207933 (DOI: 10.1002/(SICI)1097-4652(199707)172:1<126::AID-JCP14>3.0.CO;2-A): Rat IEC-6 intestinal epithelial cells; experimental. EGF induced cell-density-dependent association and tyrosine phosphorylation of PLC-gamma with EGFR. Binding/substrate (EGFR -> PLCG1). Abstract only.
- PMID 2108964 (DOI: none): NIH-3T3 cells expressing wild-type or Ala654 human EGFR; experimental. EGF induced transient Thr654 phosphorylation. EGF-stimulated inositol phosphate accumulation was higher with Ala654 receptors, and TPA inhibited receptor autophosphorylation and PLC-gamma tyrosine phosphorylation only in wild-type cells. The authors propose an EGFR -> PLC -> PKC -> Thr654 negative feedback loop. Indirect; inhibitory. Abstract only. [Search result]
- PMID 3021781 (DOI: 10.1083/jcb.103.4.1355): Human A431 epidermoid carcinoma cells; experimental. EGF itself promoted PKC-mediated Thr654 phosphorylation within 5 min, described as feedback attenuation of EGFR function. Indirect; inhibitory. Abstract only. [Search result]
- PMID 3015918 (DOI: none): A431 cells; experimental. EGF-induced Thr654 phosphorylation was detected. Prior Thr654 phosphorylation inhibits autophosphorylation, and TPA after EGF reduced receptor phosphotyrosine. Indirect; inhibitory. Abstract only. [Search result]
- PMID 6090944 (DOI: 10.1038/311480a0): Purified human EGFR and A431 cells; biochemical. PKC phosphorylates EGFR Thr654, near the cytoplasmic membrane face, which reduces EGF-stimulated tyrosine kinase activity. Direct PKC -> EGFR; inhibitory. Abstract only. [Search result]
- PMID 22732145 (DOI: 10.1016/j.biocel.2012.06.021): Human A431 and HEK293 cells; experimental. EGF, bradykinin or UTP increased PKC-dependent Thr654 phosphorylation. PKC inhibition enhanced EGFR pY845/pY1068, and DGK-theta (which removes DAG) attenuated Thr654 phosphorylation. Indirect DAG -> PKC -> EGFR; inhibitory; epithelial cancer cells. Abstract only. [Search result]
- PMID 3379075 (DOI: none): CHO cells expressing Thr654 or Ala654 EGFR; experimental. PKC inhibition of EGFR tyrosine kinase activity required Thr654, whereas loss of high-affinity binding did not. Indirect; inhibitory (partly Thr654-independent). Abstract only. [Search result]
- PMID 3006920 (DOI: 10.1016/0092-8674(86)90006-1): Heterologous cells expressing Thr654 or Ala654 EGFR; experimental. PKC activation by TPA reduced or abolished functional surface Thr654 receptors, but not Ala654 receptors. Inhibitory (functional receptor loss). Abstract only. [Search result]
- PMID 17942932 (DOI: 10.1158/0008-5472.CAN-07-1300): Human squamous carcinoma cells; experimental. PKC-alpha suppresses EGFR signalling via Thr654 phosphorylation and receptor internalization, which requires CD82, caveolin-1 and GM3. Inhibitory; PKC route; not specifically PLCG1-driven. Abstract only. [Search result]
- PMID 8393447 (DOI: none): CHO cells with Thr654Glu and Thr669Glu EGFR mimics; experimental. Acidic substitutions at 654 or 669 modulated but did not block EGFR signalling, and phorbol esters still inhibited the mutants. Conflicting/limiting: Thr654 is not the sole mechanism and its effect is partial. Abstract only. [Search result]
- PMID 24244711 (DOI: 10.1371/journal.pone.0080721): Human cell line, angiotensin II receptor and PKC/PLD; experimental. Sustained PKC activation produced delayed Thr654 phosphorylation and EGFR sequestration in the pericentrion, limiting EGF access. Thr654 was needed to protect EGFR from EGF-induced degradation. Context-specific: mixed effect (reduced ligand access but greater receptor stability). Abstract only. [Search result]

### Conflicting or context-specific evidence
- The magnitude and mechanism of the feedback vary. Thr654 is needed for PKC inhibition of EGFR kinase activity but not of high-affinity binding [3379075]. Phosphomimetics only modulate signalling [8393447]. Under sustained PKC activation, Thr654 protects EGFR from degradation [24244711]. The negative effect is therefore partial and can be accompanied by receptor stabilisation.
- The PKC -> EGFR Thr654 step is direct [6090944]. The link from PLC-gamma1 specifically, rather than other DAG sources such as GPCR-PLC-beta, is inferred from EGF-driven experiments [2108964; 3021781; 22732145]. PLCG1 itself does not touch EGFR.
- PLC-gamma1 SH2 binding to EGFR pY992 [7693694; 16273093] is binding downstream of receptor activation, not activation of EGFR.
- Context: A431 epidermoid carcinoma, NIH-3T3, CHO, IEC-6, squamous carcinoma and HEK293 cells; no NSCLC or ALK-fusion data.

### Excluded references
- PMID 12601080 (DOI: 10.1074/mcp.m200075-mcp200): FGFR1 overexpression phosphoproteomics, including PLC-gamma sites. Different receptor; off-topic.
- PMID 15144186 (DOI: 10.1021/ac035352d): T-cell phosphotyrosine proteomics method. Off-topic.
- PMID 7682059 (DOI: 10.1006/bbrc.1993.1320): Src-family kinases phosphorylate PLC-gamma1/2 in vitro. Off-topic for PLCG1 -> EGFR.
- PMID 8657103 (DOI: 10.1128/MCB.16.4.1305): Syk phosphorylates PLC-gamma1 in B cells. Off-topic.
- PMID 8885868 (DOI: 10.1016/s1074-7613(00)80261-7): PKC-mu in B-cell receptor signalling. Off-topic.
- PMID 14568990 (DOI: 10.1083/jcb.200301131): PLC-gamma1 PH domain binds the insulin receptor and supports insulin-induced MAPK. Different receptor; off-topic.
- PMID 2547770 (DOI: none): PDGF transmodulation of EGFR in CHO cells is independent of PKC and Thr654. Heterologous PDGF route; off-topic for PLCG1. [Search result]
- PMID 3106361 (DOI: none): PDGF stimulates EGFR Thr654 phosphorylation in PKC-deficient fibroblasts. PKC-independent heterologous route; off-topic. [Search result]
- PMID 8253865 (DOI: 10.1002/jcp.1041570313): Adenovirus E3 protein versus PKC in EGFR trafficking. Viral context; off-topic. [Search result]

### Open questions for researcher judgment
- Representing EGFR -> PLCG1 -| EGFR would create a two-node negative feedback loop. In asynchronous Boolean semantics this tends to produce cyclic attractors under constant EGF, overstating a partial, attenuating effect. The researcher should decide whether to (a) omit the edge (recommended at this resolution), or (b) represent it with inhibition as a non-veto modifier, for example only when ligand input is absent.
- PKC is not a model node. If the DAG/PKC feedback is considered important for EGF/heregulin responses, it would need a dedicated topology decision and review.
- The remaining 11 of 21 linked references were not reviewed (bounded sample).

```yaml
{"verdict": "contradicted", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["1689310", "7693694", "16273093", "9207933", "2108964", "3021781", "3015918", "6090944", "22732145", "3379075", "3006920", "17942932", "8393447", "24244711"], "excluded_pmids": ["12601080", "15144186", "7682059", "8657103", "8885868", "14568990", "2547770", "3106361", "8253865"], "edge": ["PLCG1", "stimulation", "EGFR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
