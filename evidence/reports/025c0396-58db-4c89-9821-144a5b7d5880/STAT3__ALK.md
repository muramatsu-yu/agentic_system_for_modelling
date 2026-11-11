## Edge: STAT3 -> ALK

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

Literal queued edge: [STAT3, stimulation, ALK]. The record has one linked reference (17145710), the IntAct database resource paper. One bounded search_articles call was used: STAT3 AND (ALK / anaplastic lymphoma kinase / NPM-ALK in the title) AND (transcription / promoter / gene-expression terms). It reported 18 records and returned 15, all screened; the remaining 3 were not returned and not reviewed. Source access: PubMed metadata and abstracts only. Model constraint (assumption A9): ALK is a clamped input representing the constitutively active EML4-ALK fusion. Regulation of the wild-type ALK receptor or gene must not be imported as fusion biology.

### Evidence summary
The only linked reference is a database description paper (IntAct), which holds curated molecular-interaction records, mostly physical binding. It gives no primary evidence and no sign. No screened primary study showed STAT3 increasing ALK gene transcription, ALK protein levels or ALK/fusion kinase activity. The documented relationship runs the other way: ALK fusions (NPM-ALK, TENM3-ALK, and generally EML4-ALK) phosphorylate and activate STAT3, and STAT3 then mediates fusion-driven transcription. The "stimulation" sign probably comes from a binding record (fusion-STAT3 association) given an arbitrary direction, or from a reversal of ALK -> STAT3. The only STAT3 -> NPM-ALK link found is indirect and lymphoid-specific: STAT3 helps silence IL2RG, and restoring IL2RG lowers NPM-ALK protein (21715655). The ALK gene promoter was shown to respond to SOX4 and N-MYC in glioblastoma, not to STAT3 (28837676). In EML4-ALK NSCLC the fusion is transcribed from the EML4 promoter, so wild-type ALK promoter regulation would not apply in any case. Proposed sign for the model: none (remove edge). Directness: no direct or indirect STAT3 -> EML4-ALK regulation identified. The well-supported relationship is ALK -> STAT3 (direct phosphorylation/activation).

### Supporting evidence
- PMID 41882193 (DOI: 10.1038/s41598-026-44867-w): Human NPM-ALK+ ALCL cells, Ba/F3 cells and mice; experimental. NPM-ALK induced kinase-dependent STAT3 phosphorylation at Y705, S727 and T714, which ALK inhibition suppressed. STAT3 T714 was needed for nuclear translocation, target-gene expression and NPM-ALK-driven tumorigenesis. Reverse direction (ALK fusion -> STAT3); NPM-ALK, lymphoma. Informs the verdict that the causal arrow runs ALK -> STAT3.
- PMID 35411036 (DOI: 10.1038/s41388-022-02301-1): Neuroblastoma patient tumours; NIH-3T3 cells and mice; experimental. A TENM3-ALK fusion had constitutive kinase activity and strongly activated ERK, AKT and STAT3. Reverse direction (ALK fusion -> STAT3); neuroblastoma fusion.
- PMID 21715655 (DOI: 10.1073/pnas.1100319108): Human NPM-ALK+ T-cell lymphoma cells; experimental (ChIP, EMSA, siRNA). NPM-ALK, acting through STAT3, induced DNMT-mediated silencing of the IL2RG promoter. Restoring IL2RG caused loss of NPM-ALK protein and apoptosis. The only STAT3 -> fusion link found: indirect (STAT3 -| IL2RG -| NPM-ALK), T-cell specific, and implausible for EML4-ALK in lung epithelium. Informs the verdict as context-limited.
- PMID 28837676 (DOI: 10.1371/journal.pone.0183516): Human glioblastoma tissue and astrocytoma cell lines; experimental plus immunohistochemistry. Wild-type full-length ALK overexpression increased pSTAT3, pAKT, HIF1A and VEGFA, and the ALK promoter was activated by SOX4 and N-MYC. Wild-type ALK gene regulation involved SOX4/N-MYC, not STAT3, with ALK upstream of STAT3. Wild-type ALK, not fusion biology.

### Conflicting or context-specific evidence
- Entity check, as required by assumption A9. Records reviewed concern wild-type ALK (28837676, glioblastoma), NPM-ALK (41882193, 21715655 and several excluded ALCL studies) and TENM3-ALK (35411036). None concerns EML4-ALK protein or EML4-promoter-driven transcription. None shows STAT3 regulating ALK protein activity.
- The indirect positive loop in NPM-ALK lymphoma (21715655) runs through IL2RG, a lymphoid cytokine-receptor chain, and is unlikely to work in ALK-positive lung adenocarcinoma cells.
- The EML4-ALK fusion is expressed from the EML4 promoter and is constitutively active through EML4-mediated oligomerisation, which this model represents as a clamped ALK input. A STAT3 input to ALK would add an unsupported positive-feedback loop (ALK -> STAT3 -> ALK) that could artificially stabilise ALK-ON attractors under ALK-TKI simulation.

### Excluded references
- PMID 17145710 (DOI: 10.1093/nar/gkl958): IntAct database resource paper. Not primary evidence; gives no direction or sign for STAT3-ALK.
- PMID 27879258 (DOI: 10.1182/blood-2016-05-717793): Narrative review of NPM-ALK biology (STAT3 as the main downstream pathway). Background only.
- PMID 35640677 (DOI: 10.1016/j.ajpath.2022.05.005): NPM-ALK -> STAT3 -> HES1 transcription in ALK+ T-cell lymphoma. Off-topic target; reverse direction relative to this edge.
- PMID 34657149 (DOI: 10.1182/blood.2020008136): PTPN1/PTPN2 as ALK phosphatases in ALK+ ALCL; ALK and STAT3 repress PTPN1 transcription. Off-topic target for STAT3 -> ALK.
- PMID 33728771 (DOI: 10.1111/cas.14885): Alectinib/ceritinib kill glioblastoma cells through ALK-independent STAT3 inhibition. Off-topic.
- PMID 32123306 (DOI: 10.1038/s41375-020-0754-8): STAT3-regulated lncRNA BlackMamba in ALK-negative ALCL. Off-topic.
- PMID 27424178 (DOI: 10.1016/j.oraloncology.2016.05.007): Co-targeting ALK and EGFR in oral SCC; ALK inhibition induced STAT3 activity. Off-topic for STAT3 -> ALK.
- PMID 25987255 (DOI: 10.1038/leu.2015.127): JUNB/CJUN and STAT3 control AKT1 transcription in ALK+ ALCL. Off-topic target.
- PMID 25874976 (DOI: 10.1371/journal.pone.0121378): NPM-ALK kinase-domain mutations and TKI sensitivity (STAT3 phosphorylation as readout). Off-topic.
- PMID 24102046 (DOI: 10.1186/2193-1801-2-497): ALK copy-number/expression and downstream JAK1/STAT3 activation in inflammatory breast cancer. ALK upstream of STAT3; off-topic for this direction.
- PMID 21765024 (DOI: 10.1182/blood-2011-01-332916): NPM-ALK induces ICOS via STAT3 in T-cell lymphoma. Off-topic target.
- PMID 21102525 (DOI: 10.1038/onc.2010.505): NPM-ALK induces HIF1A transcription via STAT3. Off-topic target.

### Open questions for researcher judgment
- Removing this edge keeps ALK as a pure clamped input, in line with assumption A9. Is any STAT3 -> fusion-level feedback (for example, through expression of the EML4 promoter-driven allele) considered biologically plausible enough to need a dedicated search? None was found here.
- 3 of the 18 search records were not returned or screened. A reviewer may wish to confirm that none of them describes STAT3 regulating ALK in epithelial cells.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["41882193", "35411036", "21715655", "28837676"], "excluded_pmids": ["17145710", "27879258", "35640677", "34657149", "33728771", "32123306", "27424178", "25987255", "25874976", "24102046", "21765024", "21102525"], "edge": ["STAT3", "stimulation", "ALK"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
