## Edge: JAK2 -> EGFR

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: literal OmniPath edge [JAK2, stimulation, EGFR] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 14 unique references to this edge. This review covers a curated-source-first sample of 10 of those 14, as supplied by the orchestrator. All 10 were retrieved. One reference linked to the sibling edge GRB2 -| STAT3 (8524316) is also cited because it addresses JAK-EGFR coupling. No search_articles call was made. Access was abstract-level only.

### Evidence summary
Two experimental studies show JAK2 phosphorylating EGFR in the stated direction with a positive functional consequence. In mouse liver and transfected cells, growth hormone activated JAK2, which tyrosine-phosphorylated EGFR (including the Grb2-binding site Tyr1068). This created Grb2 docking sites that drove MAPK activation and c-fos expression independently of EGFR's intrinsic kinase activity. In PTEN-deficient glioblastoma cells expressing EGFRvIII, an allosteric JAK2 inhibitor blocked JAK2-mediated phosphorylation and activation of EGFR and STAT3. Sign (activation) and directness (JAK2 phosphorylates EGFR) are therefore supported. The context is cytokine-receptor (growth hormone) crosstalk and EGFRvIII glioblastoma, not ligand-driven EGFR in epithelial or ALK-fusion cells. In the EGF context, the reviewed abstracts place JAK kinases downstream of EGFR or show them as dispensable for EGF-induced STAT activation. Proposed sign for the model: activation. Directness: direct (JAK2 tyrosine-phosphorylates EGFR, e.g. Tyr1068). Boolean role: amplifying/permissive. In this model JAK2 has no independent cytokine input and is itself downstream of EGFR (EGFR -> JAK2), so JAK2 -> EGFR acts as positive reinforcement. Mechanistic sufficiency was shown only when JAK2 was activated by a cytokine receptor.

### Supporting evidence
- PMID 9363897 (DOI: 10.1038/36369): Mouse liver in vivo and transfected CHO/cell lines; experimental (EGFR mutants, including kinase-dead). Growth hormone stimulated JAK2-dependent EGFR tyrosine phosphorylation, Grb2 association and MAPK activation. Tyr1068 was proposed as a principal JAK2-induced site, and the effect did not need EGFR kinase activity. Direct; activating (docking-site generation). Abstract only.
- PMID 23838182 (DOI: 10.1126/scisignal.2003900): Human glioblastoma lines (U87MG/EGFRvIII, PTEN-deficient), neurosphere explants, xenografts; experimental (allosteric JAK2 inhibitor G5-7). JAK2-mediated phosphorylation and activation of EGFR and STAT3 was blocked, reducing mTOR signalling and proliferation. Direct; activating; EGFRvIII/glioma context. Abstract only.
- PMID 15284024 (DOI: 10.1152/ajpgi.00253.2004): Primary human oesophageal keratinocytes overexpressing EGFR; experimental. EGFR stimulation induced complexes of STAT1/STAT3 with JAK1 and JAK2, and a JAK inhibitor abolished EGFR-driven migration. Context: reverse direction (EGFR -> JAK), which with this edge forms an EGFR <-> JAK2 loop. Abstract only.
- PMID 8524316 (DOI: 10.1128/MCB.16.1.369): Human cell lines lacking individual JAKs, transfected with EGFR; experimental. EGF did not increase JAK2 tyrosine phosphorylation, and EGF-induced STAT activation was normal without JAK1, JAK2 or TYK2. It needed EGFR kinase activity. Context: in EGF signalling, JAK2 is not obviously engaged, which limits the relevance of a JAK2 -> EGFR edge driven by EGFR itself. Abstract only. [Linked to sibling edge GRB2 -| STAT3]

### Conflicting or context-specific evidence
- Context dependence: the supporting mechanism needs JAK2 activated by a cytokine receptor (growth hormone receptor) [9363897] or occurs in EGFRvIII glioblastoma [23838182]. The model has no GH or cytokine input to JAK2, and its JAK2 is driven by EGFR. Whether EGFR-activated JAK2 feeds back onto EGFR is not shown in the reviewed abstracts.
- Whether EGF engages JAK2 at all is cell-type dependent: JAK2 was dispensable and not activated by EGF in one system [8524316], but JAK1/JAK2 were recruited in EGFR-overexpressing keratinocytes [15284024].
- No NSCLC or ALK-fusion data were reviewed.

### Excluded references
- PMID 10635327 (DOI: 10.1016/s1097-2765(00)80231-2): c-Cbl ubiquitin ligase activity in EGFR downregulation. Off-topic for JAK2.
- PMID 16799092 (DOI: 10.1074/mcp.M600105-MCP200): ERPA proteomics of EGFR PTMs (A431). Descriptive; no JAK2 regulation.
- PMID 17016520 (DOI: 10.1038/msb4100094): HER2-overexpression phosphoproteomics and modelling in mammary epithelial cells. No JAK2 -> EGFR test.
- PMID 17389395 (DOI: 10.1073/pnas.0608638104): MRM phosphoproteomics after EGF. Methodological; no JAK2 -> EGFR test.
- PMID 18669648 (DOI: 10.1073/pnas.0805139105): Mitotic phosphoproteome atlas (HeLa). Off-topic.
- PMID 18691976 (DOI: 10.1016/j.molcel.2008.07.007): Kinome phosphoproteomics across the cell cycle. Off-topic.
- PMID 10459005 (DOI: 10.1083/jcb.146.4.697): Review of growth-factor-independent EGFR signalling; abstract not available. Review; title-only access, not used.

### Open questions for researcher judgment
- Keeping both EGFR -> JAK2 and JAK2 -> EGFR creates a positive two-cycle. With OR logic this could keep EGFR ON after EGF or heregulin withdrawal, or with an ALK TKI, without any ligand. The supporting evidence for JAK2 -> EGFR needs an independent JAK2 input (cytokine receptor) absent from this model. The researcher should consider either omitting JAK2 -> EGFR or making it non-sufficient (for example, requiring an EGFR ligand).
- The remaining 4 of 14 linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["9363897", "23838182", "15284024", "8524316"], "excluded_pmids": ["10635327", "16799092", "17016520", "17389395", "18669648", "18691976", "10459005"], "edge": ["JAK2", "stimulation", "EGFR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
