## Edge: MAP2K1 -> RAF1

**Verdict:** insufficient evidence
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [MAP2K1, stimulation, RAF1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 36 unique references to this edge. This review covers a curated-source-first sample of 10 of those 36, as supplied by the orchestrator. All 10 were retrieved. To look for a MEK -> RAF activation mechanism, one bounded search_articles call was made: MEK/MEK1/MAP2K1[Title] AND RAF/CRAF/C-RAF/Raf-1/KSR[Title] AND allosteric/dimerization/activates/activation[Title]. It returned 154 hits; only the first 15 returned records were retrieved as metadata. That subset was dominated by recent pharmacology and pathway-readout papers, so the search was poorly discriminating and is not a complete survey. Access was abstract-level only.

### Evidence summary
The linked abstracts consistently show the canonical reverse direction: RAF kinases (Raf-1/p74raf-1, A-Raf, and B-Raf in a paralog record) phosphorylate MEK1 on the activation-loop serines (Ser217/Ser221, i.e. Ser218/Ser222) and activate it. They also show RAF1-MEK1 physical association that is regulated by scaffolds (PEBP4), sequestering proteins (RKTG) and a RAF1 phosphosite (S471). No reviewed abstract shows MEK1 phosphorylating, allosterically activating or otherwise increasing the kinase activity of RAF1. The only adjacent mechanism surfaced is MEK binding to the pseudokinase KSR, which promotes KSR-RAF heterodimerisation and RAF activation. That evidence comes from Drosophila, with human work cited as background for BRAF, not CRAF. It is indirect, requires KSR (not a model node) and does not establish MAP2K1 -> RAF1. The database "stimulation" is therefore best explained by RAF1-MEK1 binding/scaffolding plus the reverse RAF1 -> MAP2K1 activation. Proposed sign for the model: none (remove edge); keep the canonical RAF1 -> MAP2K1. Directness: direct binding only in this direction; any MEK -> RAF effect would be indirect via KSR scaffolding (not established for RAF1). Boolean role: n.a.

### Supporting evidence
These references support the verdict (reverse-direction activation and binding), not a causal MAP2K1 -> RAF1 edge.
- PMID 8157000 (DOI: 10.1002/j.1460-2075.1994.tb06424.x): Recombinant kinases, PC12 cells with NGF; experimental. p74raf-1 directly phosphorylates MAPKK1 Ser217 and Ser221, and either site is sufficient for maximal activation. Reverse direction (RAF1 -> MAP2K1). Abstract only.
- PMID 8394352 (DOI: none): NIH3T3 and Rat1a fibroblasts; experimental. Raf-1 activation was measured by its ability to phosphorylate MEK-1 after EGF. Reverse direction. Abstract only.
- PMID 8621729 (DOI: 10.1074/jbc.271.6.3265): HeLa cells with EGF, yeast two-hybrid; experimental. All three Raf kinases bind a non-phosphorylatable MEK1 mutant. c-Raf activates MEK1 and MEK2, and A-Raf activates MEK1 only. Reverse direction plus kinase-substrate binding. Abstract only.
- PMID 11604401 (DOI: 10.1074/jbc.M107601200): HeLa cells, MKK1 C-terminal deletion mutants; experimental. Constitutively active Raf-1 failed to phosphorylate MKK1 lacking residues 330-379. Reverse direction (Raf-1 -> MKK1). Abstract only.
- PMID 23934108 (DOI: 10.1038/nature12441): KRAS- and BRAF-mutant human cancer cell lines, structural; experimental. Some MEK inhibitors block "MEK feedback phosphorylation by wild-type RAF". This is RAF phosphorylating MEK (reverse direction), not MEK acting on RAF. Abstract only.
- PMID 16093354 (DOI: 10.1091/mbc.e05-02-0090): Mammalian cell lines; experimental. Raf-1 S471 is needed for Raf-1 kinase activity and for its interaction with MEK. Binding regulated on the RAF side; no MEK effect on RAF1. Abstract only.
- PMID 17724343 (DOI: 10.1073/pnas.0701298104): Human/rodent cells and RKTG-null mice; experimental. RKTG sequesters Raf-1 at the Golgi and reduces Raf-1 interaction with Ras and MEK1. Binding only. Abstract only.
- PMID 19197339 (DOI: 10.1038/embor.2009.4): Primary human myoblasts and COS cells; experimental. PEBP4 forms ternary complexes with RAF1 and MEK, scaffolding the interaction and modulating MEK activation. Binding/scaffolding with RAF1 -> MEK output. Abstract only.
- PMID 38388830 (DOI: 10.1038/s41594-024-01233-6): Drosophila proteins, cryo-EM; experimental. CNK-HYP stabilise KSR-MEK binding, which enhances RAF-KSR heterodimerisation and RAF activation. The abstract cites prior human work in which MEK binding to KSR1 promotes KSR1-BRAF heterodimerisation. Context only: an indirect, KSR-dependent MEK role in RAF activation, not shown for CRAF and requiring a non-model node. Abstract only. [Search result]

### Conflicting or context-specific evidence
- A MEK-KSR -> RAF allosteric mechanism exists [38388830]. It is indirect, depends on KSR scaffolds and is described for Drosophila RAF and human BRAF, not RAF1. It does not justify a direct MAP2K1 -> RAF1 activation edge, but it is the only plausible biological basis for a positive MEK -> RAF influence.
- Kinase-substrate complexes (non-productive Raf-MEK1 complexes with a phosphosite-dead MEK1) [8621729] are binding, not regulation.
- Context: fibroblasts, HeLa, PC12, myoblasts, cancer lines and structural work; no NSCLC or ALK-fusion data.

### Excluded references
- PMID 7731720 (DOI: none): B-Raf isoforms bind and phosphorylate Mek-1 Ser218/222 (COS-1). Paralog (BRAF), reverse direction; not RAF1.
- PMID 17979178 (DOI: 10.1002/pmic.200700038): SF-TAP purification method illustrated with Raf (B-Raf) complexes containing MEK1 and 14-3-3. Methodological binding data; no direction.
- PMID 42687021 (DOI: 10.1007/s00210-026-05869-7): Paeoniflorin and Raf/MEK/ERK in EAE. Pathway readout; off-topic. [Search result]
- PMID 42256312 (DOI: 10.3389/fmolb.2026.1802106): Plant extract modulating Raf-1/MEK1/2 in retinal Müller cells. Pathway readout; off-topic. [Search result]
- PMID 41578855 (DOI: 10.1111/ejn.70413): Erratum; no abstract. [Search result]
- PMID 41078702 (DOI: 10.1016/j.jhepr.2025.101536): KSR1 overexpression activates RAS/RAF/MEK/ERK in HCC. Does not test MEK -> RAF1. [Search result]
- PMID 40883741 (DOI: 10.1186/s13046-025-03531-3): Bufalin blocks EGFR-RAS-RAF-MEK-ERK in HCC. Pathway readout; off-topic. [Search result]
- PMID 39136113 (DOI: 10.1099/jgv.0.002014): Porcine deltacoronavirus N protein and Grb2-Raf-MEK-ERK. Off-topic. [Search result]
- PMID 38820902 (DOI: 10.1016/j.molimm.2024.05.007): Rosmarinic acid and Ras/Raf/MEK/ERK in Chlamydia infection. Off-topic. [Search result]
- PMID 37919548 (DOI: 10.1038/s41589-023-01454-8): NanoBRET target engagement of MEK inhibitors on MEK1-RAF/KSR-14-3-3 complexes. Binding/pharmacology; no direction. [Search result]
- PMID 37478363 (DOI: 10.1097/HEP.0000000000000485): Retraction notice. No data. [Search result]
- PMID 37446128 (DOI: 10.3390/ijms241310952): Systematic review, pituitary adenoma pathways. Review; off-topic. [Search result]
- PMID 37100311 (DOI: 10.1016/j.fsi.2023.108772): Glyphosate and RAS/RAF/MEK/ERK in a fish hepatic cell line. Off-topic. [Search result]
- PMID 36939833 (DOI: 10.1039/d2fo03568e): Deer antler protein and Raf-1/MEK/ERK in mammary hyperplasia. Off-topic. [Search result]
- PMID 36872366 (DOI: 10.1038/s41392-023-01329-3): Erianin as a dual CRAF/MEK inhibitor. Pharmacology; no MEK -> RAF1 regulation. [Search result]
- PMID 35508574 (DOI: 10.1007/s00018-022-04296-0): Molecular dynamics of MEK1 activation by B-Raf and KSR1. Computational; reverse direction (RAF/KSR -> MEK). [Search result]

### Open questions for researcher judgment
- Keeping MAP2K1 -> RAF1 (stimulation) alongside RAF1 -> MAP2K1 would create a two-node positive loop that could latch the RAF-MEK module ON independently of RAS. This is not supported by the reviewed literature.
- Whether a KSR-mediated MEK contribution to RAF dimer activation matters for this model is a scope question. It would need a KSR node and dedicated review, not this database edge.
- The remaining 26 of 36 linked references were not reviewed. The search returned 154 hits, of which only 15 were inspected, and that subset was not well targeted. A direct MEK -> CRAF activation report outside this sample cannot be ruled out, but none is known from the reviewed material.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["8157000", "8394352", "8621729", "11604401", "23934108", "16093354", "17724343", "19197339", "38388830"], "excluded_pmids": ["7731720", "17979178", "42687021", "42256312", "41578855", "41078702", "40883741", "39136113", "38820902", "37919548", "37478363", "37446128", "37100311", "36939833", "36872366", "35508574"], "edge": ["MAP2K1", "stimulation", "RAF1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
