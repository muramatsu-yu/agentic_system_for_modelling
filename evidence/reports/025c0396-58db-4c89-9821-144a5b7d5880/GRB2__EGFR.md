## Edge: GRB2 -> EGFR

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [GRB2, stimulation, EGFR] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 69 unique references to this edge. This review covers a curated-source-first sample of 10 of those 69, as supplied by the orchestrator. All 10 were retrieved. They resolved binding but not GRB2's functional effect on EGFR, so one bounded search_articles call was made: Grb2[Title] AND EGF receptor/EGFR[Title] AND endocytosis/internalization/degradation/ubiquitination/coated pits[Title]. It returned 12 hits, all retrieved as metadata. Access was abstract-level only.

### Evidence summary
GRB2 binds activated EGFR directly through its SH2 domain at phospho-Y1068 and pY1086, and indirectly through SHC. This binding is downstream of EGFR kinase activity: EGFR autophosphorylation creates the GRB2 docking sites, and EGFR can even phosphorylate GRB2 itself. No reviewed abstract shows GRB2 activating EGFR kinase activity or EGFR tyrosine phosphorylation. Where a causal effect of GRB2 on EGFR is shown, it is on receptor trafficking. GRB2 (via its SH3 domains, dynamin and c-Cbl recruitment) is required for efficient ligand-induced EGFR internalization, ubiquitylation and downregulation, which one study frames as negative signalling or desensitisation. Endosomal EGFR-GRB2 complexes can keep signalling to ERK, so internalization is not purely terminating. The database "stimulation" (GRB2 activates EGFR) is not supported and is contradicted by the evidence. The record most likely reflects binding, and GRB2's only demonstrated causal effect on EGFR is downregulation (negative, slow, trafficking-level). Proposed sign for the model: none (remove edge). If receptor downregulation were ever represented, its sign would be inhibition, but that is a slow trafficking process and is not recommended at this Boolean resolution. Directness: direct physical binding (SH2-pY1068/pY1086); the downregulation effect is indirect via c-Cbl, dynamin and clathrin/AP-2. Boolean role: n.a.

### Supporting evidence
These references support the verdict (binding plus a negative trafficking role; no activation of EGFR by GRB2).
- PMID 1322798 (DOI: 10.1016/0092-8674(92)90167-b): Human/rodent cells, microinjection in rat fibroblasts; experimental. GRB2 associates with tyrosine-phosphorylated EGFR and PDGFR through its SH2 domain and links RTKs to Ras (GRB2 downstream of the receptor). Abstract only.
- PMID 7518560 (DOI: 10.1128/mcb.14.8.5192-5201.1994): Cells overexpressing EGFR mutants, BIAcore; experimental. Grb2 binds EGFR directly at pY1068, to a lesser extent at pY1086, and indirectly via Shc. Binding requires receptor autophosphorylation. Abstract only.
- PMID 7527043 (DOI: none): CHO cells expressing human EGFR add-back mutants; experimental. Grb2 binds pY1068 and pY1086 directly, and pY1148 indirectly via Shc. Binding downstream of EGFR activation. Abstract only.
- PMID 11726515 (DOI: 10.1093/emboj/20.23.6793): A431 cells and BCR/ABL cells; experimental. EGFR phosphorylates Grb2 Tyr209, which reduces Grb2-Sos binding and down-regulates signalling. Reverse direction (EGFR -> GRB2). Abstract only.
- PMID 8810325 (DOI: 10.1074/jbc.271.41.25533): CHO cells; experimental. EGF stimulation produced predominant co-immunoprecipitation of Grb2 with EGFR. Binding only. Abstract only.
- PMID 8662998 (DOI: 10.1074/jbc.271.24.14554): Human mammary epithelial cells; experimental. EGF-dependent Cbl association with EGFR is consistent with Grb2 SH2-EGFR binding bridging Cbl through Grb2 SH3. Adaptor and binding role. Abstract only.
- PMID 8658166 (DOI: 10.1126/science.272.5270.1935): Canine epithelial cells, microinjection; experimental. Disrupting GRB2 SH2 interactions blocked EGFR endocytosis. GRB2 associated with dynamin after EGF. Indirect negative (endocytosis). Abstract only. [Search result]
- PMID 12631709 (DOI: 10.1091/mbc.e02-08-0532): Porcine aortic endothelial and HeLa cells; experimental (EGFR Y1068/Y1086 mutants, Grb2 RNAi, SH3 mutants). Grb2 is needed for clathrin-mediated EGFR internalization, c-Cbl recruitment and receptor polyubiquitination. Indirect negative (downregulation). Abstract only. [Search result]
- PMID 11823423 (DOI: 10.1093/emboj/21.3.303): Cell lines with EGFR Y1045 mutant; experimental. A Grb2-c-Cbl complex recruited to Grb2 docking sites accelerated EGFR ubiquitylation and desensitisation. The authors conclude that Grb2 can terminate signalling. Indirect negative. Abstract only. [Search result]
- PMID 16382132 (DOI: 10.1128/MCB.26.2.389-401.2006): HeLa cells with AP2 depletion; experimental. Functional Grb2 SH3 domains were needed for EGF-induced formation of EGFR-containing clathrin-coated pits, while MAPK/PI3K activation was not. Trafficking role. Abstract only. [Search result]
- PMID 11956311 (DOI: 10.1242/jcs.115.9.1791): COS cells, live imaging; experimental. Grb2 SH3 function was needed for inward movement of macropinocytic EGFR-containing structures. Trafficking role. Abstract only. [Search result]
- PMID 22192528 (DOI: 10.1111/j.1600-0854.2011.01322.x): Cultured human cells; experimental. EGF-induced (but not p38-induced) EGFR internalization required Grb2. Trafficking role. Abstract only. [Search result]
- PMID 24259669 (DOI: 10.1242/jcs.137786): HeLa cells with endogenous Grb2 replaced by Grb2-YFP; experimental imaging. EGFR-Grb2 complexes persist in endosomes and correlate with sustained ERK1/2 activation. Context: internalization does not simply terminate signalling. Abstract only. [Search result]
- PMID 12399475 (DOI: 10.1074/jbc.M204869200): COS/HeLa cells and fibroblasts; experimental. Grb2 recruits the Rab5 GAP RN-tre to EGFR, and overexpressed RN-tre blocks EGFR internalization. Grb2 is a platform for both pro- and anti-endocytic regulators. Abstract only. [Search result]

### Conflicting or context-specific evidence
- The trafficking effect of GRB2 on EGFR is mostly negative (internalization, Cbl ubiquitylation, desensitisation) [8658166; 12631709; 11823423; 16382132]. However, endosomal EGFR-GRB2 can sustain ERK signalling [24259669], and GRB2 can also recruit an inhibitor of endocytosis [12399475]. The net Boolean sign of GRB2 -> EGFR is therefore not simply inhibitory, which is another reason not to model it.
- Internalization routes differ by cell type: clathrin-dependent [12631709; 16382132] versus clathrin-independent macropinocytic [11956311].
- Context: HeLa, A431, COS, PAE, CHO and mammary epithelial cells; no NSCLC or ALK-fusion data. In the model, ALK and EGFR both recruit GRB2, but GRB2 does not feed forward to activate EGFR.

### Excluded references
- PMID 12577067 (DOI: 10.1038/nbt790): SILAC proteomics with a GST-Grb2 SH2 bait (HeLa). Binding screen; no causal information.
- PMID 14679214 (DOI: 10.1074/jbc.M309909200): Peptide pull-down proteomics; an EGFR phosphopeptide retrieves Grb2. Binding screen; no causal information.
- PMID 16799092 (DOI: 10.1074/mcp.M600105-MCP200): ERPA proteomics of EGFR PTMs and binding partners (A431). Descriptive binding; no causal information.
- PMID 8887653 (DOI: 10.1128/MCB.16.11.6229): X11/FE65 PI domains binding APP. Off-topic; probably a mis-linked citation.
- PMID 12006650 (DOI: 10.1091/mbc.01-11-0552): Live imaging of Grb2, Shc and Ras trafficking with EGFR. Co-localisation; does not test a GRB2 effect on EGFR. [Search result]
- PMID 26016476 (DOI: 10.1186/s12885-015-1415-6): Compounds docked to the EGFR extracellular tetramer, scored by Grb2 internalization. Off-topic pharmacology; Grb2 used only as a readout. [Search result]
- PMID 33634019 (DOI: 10.3389/fonc.2020.589241): ECT2-Grb2-EGFR stability in pancreatic cancer. Retracted publication; not usable. [Search result]
- PMID 34350126 (DOI: 10.3389/fonc.2021.734761): Retraction notice for 33634019. No data. [Search result]

### Open questions for researcher judgment
- GRB2 is required for EGFR endocytosis, which both downregulates surface receptors and supports endosomal signalling. At the Boolean resolution of this model, the researcher should confirm that receptor trafficking is out of scope. If it is, the edge should be removed rather than re-signed.
- Keeping GRB2 -> EGFR (stimulation) together with EGFR -> GRB2 would form a positive loop that could latch EGFR ON after EGF withdrawal. This is not biologically supported.
- The remaining 59 of 69 linked references were not reviewed (bounded sample).

```yaml
{"verdict": "contradicted", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["1322798", "7518560", "7527043", "11726515", "8810325", "8662998", "8658166", "12631709", "11823423", "16382132", "11956311", "22192528", "24259669", "12399475"], "excluded_pmids": ["12577067", "14679214", "16799092", "8887653", "12006650", "26016476", "33634019", "34350126"], "edge": ["GRB2", "stimulation", "EGFR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
