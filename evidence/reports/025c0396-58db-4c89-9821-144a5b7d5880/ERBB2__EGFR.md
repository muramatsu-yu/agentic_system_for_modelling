## Edge: ERBB2 -> EGFR

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: literal OmniPath edge [ERBB2, stimulation, EGFR] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 45 unique references to this edge. This review covers a curated-source-first sample of 10 of those 45, as supplied by the orchestrator. All 10 were retrieved. Two references linked to the sibling edge EGFR -> ERBB2 (16843263, 10572067) are also cited because they address ERBB2 acting on EGFR. No search_articles call was made. Access was abstract-level only.

### Evidence summary
ERBB2 positively affects EGFR in two ways. First, overexpressed ERBB2 constitutively drives EGFR-ERBB2 hetero-oligomerisation and inhibits internalization of ligand-bound EGFR. Clathrin-coated pits are not induced, so EGF-activated EGFR is retained at the surface, without changing EGFR phosphorylation or ubiquitination. Second, a lung-cancer HER2 kinase-domain insertion mutant (G776YVMA) transphosphorylated wild-type and even kinase-dead EGFR, more potently than wild-type HER2, conferring resistance to EGFR TKIs. In bronchial epithelial cells, MAPK activation needed both receptors in a TGF-alpha-dependent heterodimer. Sign (activation) is supported. For wild-type ERBB2, the reviewed effects either need ligand-bound EGFR (prolonged surface retention after EGF; TGF-alpha-dependent heterodimer signalling) or arise from ERBB2 overexpression. Transactivation of EGFR without EGFR ligand is documented only for the mutant HER2 (and in the abstract is not explicitly shown to be ligand-free). No reviewed abstract shows wild-type ERBB2 at normal levels switching EGFR on in the absence of EGFR ligand. Proposed sign for the model: activation. Directness: direct (heterodimer transphosphorylation / hetero-oligomer-dependent retention at the plasma membrane). Boolean role: amplifying/permissive (for wild-type ERBB2, prolongs or enhances ligand-activated EGFR; not sufficient to activate EGFR without EGFR ligand).

### Supporting evidence
- PMID 16207817 (DOI: 10.1091/mbc.e05-05-0456): Porcine aortic endothelial cells stably expressing EGFR with increasing ErbB2; experimental. ErbB2 inhibited internalization of EGF-bound EGFR by constitutively driving EGFR-ErbB2 hetero-oligomerisation, without inhibiting EGFR phosphorylation or ubiquitination. Heterodimers did not induce clathrin-coated pits. Direct (hetero-oligomer); positive on surface signalling duration; needs EGF-bound EGFR. Abstract only.
- PMID 16843263 (DOI: 10.1016/j.ccr.2006.05.023): Human lung cancer cells (H1781, HER2-mutant) and cells expressing exogenous HER2; experimental. HER2 YVMA was more potent than wild-type HER2 in phosphorylating EGFR, and transphosphorylated kinase-dead EGFR(K721R) and wild-type EGFR in the presence of EGFR TKIs. Direct transactivation; activating; mutant HER2 context (lung cancer). Abstract only. [Linked to sibling edge EGFR -> ERBB2]
- PMID 10572067 (DOI: 10.1165/ajrcmb.21.6.3784): Human bronchial epithelial cells with ErbB-2 overexpression (lung adenocarcinoma model); experimental. Elevated MAPK activity depended on surface expression of both ErbB-1 and ErbB-2, in a TGF-alpha-driven heterodimer. Cooperative heterodimer signalling; ligand-dependent. Abstract only. [Linked to sibling edge EGFR -> ERBB2]

### Conflicting or context-specific evidence
- Ligand dependence: the wild-type ERBB2 effects reviewed need EGF- or TGF-alpha-bound EGFR [16207817; 10572067]. Strong EGFR transactivation is documented for an oncogenic HER2 exon 20 insertion mutant [16843263]. The abstract shows it occurs despite EGFR TKIs, but does not state that it occurs without EGFR ligand.
- Overexpression context: the retention effect scaled with ErbB2 overexpression [16207817]. Its magnitude at endogenous ERBB2 levels in ALK-positive NSCLC is unknown.
- Context: endothelial cells with engineered receptors, HER2-mutant lung cancer lines and immortalised bronchial epithelium; no ALK-fusion data.

### Excluded references
- PMID 21044682 (DOI: 10.1016/j.cellsig.2010.10.023): USP8 deubiquitinates a chimeric EGFR-ErbB2 receptor. Chimera-based trafficking; does not test ERBB2 -> EGFR.
- PMID 10635327 (DOI: 10.1016/s1097-2765(00)80231-2): c-Cbl ubiquitin ligase suppresses EGFR signalling. Off-topic for ERBB2.
- PMID 16799092 (DOI: 10.1074/mcp.M600105-MCP200): ERPA proteomics of EGFR PTMs (A431). Descriptive; no ERBB2 test.
- PMID 17016520 (DOI: 10.1038/msb4100094): HER2-overexpression phosphoproteomics and network modelling in mammary epithelial cells. Associates dimerisation with phosphosites by regression; the abstract does not resolve ERBB2 -> EGFR causality.
- PMID 17389395 (DOI: 10.1073/pnas.0608638104): MRM phosphoproteomics method. No ERBB2 -> EGFR test.
- PMID 18669648 (DOI: 10.1073/pnas.0805139105): Mitotic phosphoproteome atlas. Off-topic.
- PMID 18691976 (DOI: 10.1016/j.molcel.2008.07.007): Kinome phosphoproteomics across the cell cycle. Off-topic.
- PMID 9363897 (DOI: 10.1038/36369): JAK2 phosphorylates EGFR after growth hormone. Off-topic for ERBB2 (reviewed under JAK2 -> EGFR).
- PMID 11500516 (DOI: 10.1074/jbc.M106239200): ErbB-2/Neu autophosphorylation sites and transforming effectors. No EGFR output tested.

### Open questions for researcher judgment
- EGFR -> ERBB2 and ERBB2 -> EGFR form a positive two-cycle. With OR logic, an EGF or TGF-alpha pulse could latch both receptors ON indefinitely, which the reviewed evidence does not support for wild-type receptors. Options: (a) omit ERBB2 -> EGFR; (b) AND-gate it with EGFR ligand presence (for example EGFR = EGF AND (ERBB2 OR ...)); or (c) keep it only if a mutant or amplified HER2 scenario is explicitly modelled.
- The model includes heregulin (NRG1), which signals mainly through ERBB3/ERBB4-ERBB2 heterodimers. Whether heregulin-activated ERBB2 should transactivate EGFR is not established in these abstracts. A dedicated review would be needed before relying on ERBB2 -> EGFR to carry heregulin into EGFR.
- The remaining 35 of 45 linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["16207817", "16843263", "10572067"], "excluded_pmids": ["21044682", "10635327", "16799092", "17016520", "17389395", "18669648", "18691976", "9363897", "11500516"], "edge": ["ERBB2", "stimulation", "EGFR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
