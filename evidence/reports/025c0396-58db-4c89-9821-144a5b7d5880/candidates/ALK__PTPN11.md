## Edge: ALK -> PTPN11

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: candidate-node review (shortlist A, PTPN11/SHP2). Literal edge [ALK, stimulation, PTPN11]. Context: human EML4-ALK V1 lung adenocarcinoma. All seven supplied references were fetched, and one search_articles call was made. Abstracts only, except for targeted passages of the H3122 interactome study [27811184] (partial full text; the full PMC text was too large for the tool output).

### Evidence summary
None of the seven supplied OmniPath references addresses ALK, so all are excluded. Search-derived primary studies do support ALK-dependent SHP2 activation. In NPM-ALK lymphoma cells, active (but not kinase-dead) NPM-ALK binds SHP2 and induces phosphorylation of its activating tail residues Y542/Y580, in a complex with GAB2 and GRB2. GRB2 knockdown mainly reduces NPM-ALK-driven SHP2 phosphorylation. In EML4-ALK H3122 cells, crizotinib lowers PTPN11 tyrosine phosphorylation, and PTPN11 knockdown sensitises cells to alectinib. In H3122/H2228 cells, SHP2 inhibition plus an ALK-TKI synergistically suppresses RAS/MAPK. The positive sign and the ALK -> SHP2 direction are supported. The interaction is likely mediated by adaptors (GRB2/GAB) rather than strictly direct: one AP-MS study of ALK fusions in glioma found no direct ALK–SHP2 interaction.

### Supporting evidence
- PMID 17483340 (DOI: 10.1158/0008-5472.CAN-06-4350): Human ALCL cell lines, HEK293 cells with inducible NPM-ALK, and primary ALCL tissue. Proteomics, co-IP, shRNA. Active NPM-ALK (not kinase-dead K210R) bound Shp2 and induced Y542/Y580 phosphorylation in a Shp2–Gab2–Grb2 complex. Shp2 phosphorylation depended on NPM-ALK. Shp2 knockdown lowered pERK and proliferation. Direct association in a complex. NPM-ALK context. Abstract only.
- PMID 20554525 (DOI: 10.1074/jbc.M110.116327): Human ALCL cells, NPM-ALK, shRNA. Grb2 binds several NPM-ALK regions, and Grb2 knockdown mainly reduced NPM-ALK-mediated SHP2 phosphorylation. Indirect: ALK -> GRB2 -> SHP2. Abstract only.
- PMID 27811184 (DOI: 10.1126/scisignal.aaf5011): Human EML4-ALK V1 NSCLC (H3122), tyrosine phosphoproteomics plus shRNA screen. PTPN11 was among proteins whose tyrosine phosphorylation fell with crizotinib, and PTPN11 knockdown sensitised H3122 cells to alectinib. Indirect (ALK-activity dependence). Matches the model context. Partial full text (targeted passages).
- PMID 37339995 (DOI: 10.1038/s41598-023-37006-2): Human EML4-ALK NSCLC cell lines H3122 and H2228, pharmacology. SHP099 plus alectinib synergistically lowered viability, with suppressed RAS/MAPK signalling, G1 arrest and apoptosis. Indirect: shows SHP2 contributes to ALK-driven RAS/MAPK output. Abstract only.
- PMID 29505033 (DOI: 10.1038/nm.4497): Human ALK-rearranged NSCLC patient-derived cells resistant to ALK inhibitors, shRNA screen plus SHP099. SHP2 was a common resistance node that provides a parallel input downstream of several tyrosine kinases. SHP099 plus ceritinib prevented compensatory RAS/ERK reactivation. Indirect and resistance-specific. Abstract only.
- PMID 41790556 (DOI: 10.1016/j.celrep.2026.117046): Infant-type hemispheric glioma ALK and ROS1 fusions, phosphoproteomics and AP-MS. ALK fusions phosphorylate SHP2, though less than ROS1 fusions. AP-MS found SHP2 directly interacting with all ROS1 fusions but with none of the ALK fusions, which instead interact with SHC1/SHC3. Supports ALK -> SHP2 phosphorylation (positive sign) but argues against direct binding. Abstract only.

### Conflicting or context-specific evidence
- Directness differs by study. In NPM-ALK, SHP2 co-precipitates in a complex with GAB2/GRB2 [17483340], and GRB2 is needed for SHP2 phosphorylation [20554525]. In glioma ALK fusions, AP-MS detected no direct ALK–SHP2 interaction [41790556]. Together this favours adaptor-mediated coupling (ALK -> GRB2/GAB -> SHP2) over direct ALK -> SHP2.
- In ALK+ NSCLC, much of the SHP2 dependence reported concerns bypass RTK signalling under TKI pressure [29505033], not the TKI-naive EML4-ALK state the model represents.
- The two EML4-ALK cell-line studies [27811184, 37339995] show ALK-activity-dependent PTPN11 phosphorylation and functional SHP2 contribution, but neither establishes the physical route.

### Excluded references
- PMID 11684012 (DOI: 10.1016/s1097-2765(01)00369-0): Off-topic for ALK. Biochemical study showing that SHP-2 pY542 relieves autoinhibition and activates MAPK. Useful background on the SHP2 activation mechanism, but no ALK.
- PMID 12522270 (DOI: 10.1073/pnas.2436191100): Off-topic. Tyrosine phosphoproteomics in T-cell activation and BCR-ABL/imatinib. No ALK.
- PMID 12531430 (DOI: 10.1016/s0898-6568(02)00122-5): Off-topic. SHP-2 adaptor function downstream of the prolactin receptor. No ALK.
- PMID 15710330 (DOI: 10.1016/j.ccr.2005.01.010): Off-topic. Leukaemia-associated Shp2 mutant mouse model. No ALK.
- PMID 19223540 (DOI: 10.1158/0008-5472.CAN-08-2985): Off-topic. Netrin-1/Neogenin-induced SHP-2 activation in embryonal carcinoma. No ALK.
- PMID 32076487 (DOI: 10.18632/oncotarget.27435): Off-context. SHP2 inhibitor resistance in FGFR-driven cancers, with a general statement that SHP2 mediates RTK -> RAS. No ALK data in the abstract.
- PMID 34301842 (DOI: 10.4049/jimmunol.2001298): Off-topic. SHP2–Syk signalling in NADPH oxidase-deficient neutrophils. No ALK.
- PMID 23889739 (DOI: 10.1111/febs.12453): Abstract insufficient. Neuroblastoma full-length ALK phosphoproteomics. SHP-2 appears only as a keyword. The abstract reports STAT3, not SHP2 findings.
- PMID 41125616 (DOI: 10.1038/s41598-025-20770-8): Abstract insufficient for this edge. SHP2 inhibitors reduce non-canonical EphA2 S897 phosphorylation via ERK-RSK in LUAD lines, including EML4-ALK A925L. Addresses SHP2 downstream effects, not ALK -> SHP2.
- PMID 39991927 (DOI: 10.1369/00221554251318435): Abstract insufficient. Development of a 3D culture model testing alectinib plus SHP099 in H3122. No mechanistic ALK -> SHP2 data.
- PMID 37269335 (DOI: 10.1158/2159-8290.CD-23-0361): Abstract insufficient for this edge. Clinical first-in-human SHP2 inhibitor combinations, including in ALK fusion-positive lung cancer. Supports a bypass/resistance role but not ALK -> SHP2 coupling.

### Open questions for researcher judgment
- If PTPN11 is added, should the anchoring edge be ALK -> PTPN11 directly, or GRB2/GAB1 -> PTPN11? The latter is mechanistically closer, given the adaptor-mediated evidence.
- The TKI-naive weight of SHP2 in EML4-ALK V1 cells relative to GRB2–SOS1 cannot be resolved from the abstracts.
- Whether PTPN11 is needed mainly to represent SHP2-inhibitor combination or bypass-resistance scenarios (which the current validation plan may not include) is a scope decision for the researcher.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["17483340", "20554525", "27811184", "37339995", "29505033", "41790556"], "excluded_pmids": ["11684012", "12522270", "12531430", "15710330", "19223540", "32076487", "34301842", "23889739", "41125616", "39991927", "37269335"], "edge": ["ALK", "stimulation", "PTPN11"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
