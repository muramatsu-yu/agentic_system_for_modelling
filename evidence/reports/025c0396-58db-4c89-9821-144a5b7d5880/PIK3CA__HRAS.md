## Edge: PIK3CA -> HRAS

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** high

Review scope: literal OmniPath edge [PIK3CA, stimulation, HRAS] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 11 unique references to this edge. This review covers the sample of 10 supplied by the orchestrator (curated sources first). All 10 were retrieved from PubMed. No search_articles call was made because the linked references resolved direction and sign. Access was abstract-level only; no full text was read.

### Evidence summary
Every experimental abstract in the sample describes the reverse of the database direction. GTP-bound Ras binds the p110 catalytic subunit of class I PI3K through the Ras-binding domain and activates PI3K lipid-kinase activity. Ras is the upstream regulator and PI3K is the effector. None of the abstracts reports PI3K/p110alpha activating HRAS (GTP loading, membrane localization or HRAS output). The "stimulation" record therefore looks like a direct Ras-p110 binding interaction read in the wrong orientation. Proposed sign for the model: none (remove edge); the canonical edge is HRAS -> PIK3CA (activation), which needs its own report if it is to be added or checked. Directness: the binding is direct (Ras-GTP to the p110 Ras-binding domain), but the causal direction is HRAS -> PIK3CA, not PIK3CA -> HRAS. Boolean role: n.a. for the stated direction. For the reverse HRAS -> PIK3CA edge, the abstracts show Ras acts synergistically with RTK phosphotyrosine binding to p85, so it amplifies rather than suffices on its own.

### Supporting evidence
- PMID 8052307 (DOI: 10.1038/370527a0): Rat PC12 and monkey COS cells plus in vitro binding; experimental. Ras bound the PI3K catalytic subunit GTP-dependently via the Ras effector site. Dominant-negative Ras N17 blocked growth-factor-induced 3'-phosphoinositide production, and Ras (but not Raf) transfection raised these lipids. Direct; supports Ras -> PI3K (the reverse of the database direction).
- PMID 8665852 (DOI: none): Mammalian cell lines and in vitro reconstitution (PMCID PMC450176); experimental. Ras-GTP bound p85alpha/p110alpha with about 150 nM affinity. The interaction site lies in p110 residues 133-314, and the K227E mutation blocked Ras-induced PI3K activation in cells. Ras-GTP (not Ras-GDP) increased PI3K enzymatic activity, synergistically with tyrosine-phosphopeptide binding to p85. Direct; Ras -> PI3K activation; Ras amplifies the RTK input.
- PMID 9150145 (DOI: 10.1016/s0092-8674(00)80226-3): Mouse 3T3, COS, porcine aortic endothelial cells; experimental with Ras effector mutants. Ras-induced transformation and actin ruffling required activation of PI3K as a Ras effector in addition to Raf. Supports Ras -> PI3K; no PI3K -> Ras effect reported.
- PMID 17540175 (DOI: 10.1016/j.cell.2007.03.051): Mouse knock-in of p110alpha mutations that block Ras binding; in vivo genetic study. Cells showed selective loss of growth-factor signalling to PI3K, and mice resisted endogenous oncogenic Ras-driven tumorigenesis. Direct; establishes Ras -> p110alpha as the physiological direction.
- PMID 9113989 (DOI: 10.1073/pnas.94.9.4330): Human leukocytes; cloning and biochemistry of p110delta. Like p110alpha/beta, p110delta binds GTP-bound Ras. Binding only; consistent with PI3K as a Ras effector.

### Conflicting or context-specific evidence
- No reviewed abstract supports PI3K acting upstream of HRAS. The bounded sample cannot rule out indirect positive feedback (e.g., PIP3-dependent recruitment of adaptors or GEFs upstream of Ras); none of the abstracts describes such a mechanism.
- None of the studies is in NSCLC or ALK-fusion cells; the Ras-PI3K binding mechanism is generic.

### Excluded references
- PMID 10592173 (DOI: 10.1093/nar/28.1.27): KEGG database description. Not primary evidence for this edge.
- PMID 10783161 (DOI: none): Human SUR-8 scaffolds Ras-Raf and enhances ERK activation; it did not increase AKT activation. Off-topic for PI3K -> HRAS.
- PMID 14724584 (DOI: 10.1038/sj.onc.1207161): Rhes, a different Ras-family GTPase, binds and activates PI3K in PC12 cells. Not HRAS, and again small GTPase -> PI3K direction. Off-topic.
- PMID 24412244 (DOI: 10.1016/j.bbrc.2013.12.012): Colorectal cancer protein-protein interaction network screen. Binding only; no direction or sign.
- PMID 9931431 (DOI: 10.1016/s0378-1119(98)00527-7): C. elegans AF-6 as a putative Ras effector (yeast two-hybrid). Lists PI3K as a known Ras effector only as background. Off-topic.

### Open questions for researcher judgment
- Whether the model should carry the canonical HRAS -> PIK3CA edge (and how it combines with RTK/adaptor inputs to PIK3CA) is a separate topology decision not covered by this report.
- One OmniPath-linked reference was outside the 10-reference sample and was not reviewed.

```yaml
{"verdict": "contradicted", "interaction_type": "binding", "confidence": "high", "supporting_pmids": ["8052307", "8665852", "9150145", "17540175", "9113989"], "excluded_pmids": ["10592173", "10783161", "14724584", "24412244", "9931431"], "edge": ["PIK3CA", "stimulation", "HRAS"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
