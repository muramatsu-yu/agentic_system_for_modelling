## Edge: SOS1 -> GRB2

**Verdict:** insufficient evidence
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [SOS1, stimulation, GRB2] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 77 unique references to this edge. This review covers a curated-source-first sample of 10 of those 77, as supplied by the orchestrator. All 10 were retrieved. No search_articles call was made: the sample consistently resolved the record as a physical complex. Access was abstract-level only (PubMed metadata/abstracts); no full text was read.

### Evidence summary
Every reviewed abstract describes a constitutive or growth-factor-modulated physical complex: the GRB2 SH3 domains (mainly the N-terminal SH3) bind proline-rich motifs (PPVPPR) in the SOS1 C-terminus. The functional direction that is described is GRB2 -> SOS1. GRB2, bound through its SH2 domain to activated receptors, recruits SOS1 to the membrane and so couples receptor tyrosine kinases to Ras. No reviewed abstract shows SOS1 activating, phosphorylating, relocalising or otherwise causally regulating GRB2 activity. The one partial exception is that multivalent SOS1 can help oligomerise GRB2-LAT clusters in T cells, but that is co-assembly, not activation of GRB2. The database "stimulation" therefore most likely reflects complex co-membership read as causal. Proposed sign for the model: none (remove edge); the canonical causal edge is GRB2 -> SOS1. Directness: direct physical binding only; no causal regulation in the SOS1 -> GRB2 direction. Boolean role: n.a.

### Supporting evidence
These references support the verdict (binding / reverse functional direction), not a causal SOS1 -> GRB2 edge.
- PMID 8479541 (DOI: 10.1038/363085a0): Human/mouse cell lines, in vitro binding; experimental. GRB2 SH3 domains bound the hSos1 C-terminus, and a PPVPPR peptide blocked the interaction. The authors conclude that the GRB2/hSos1 complex couples activated EGFR to Ras (GRB2 as upstream adaptor). Direct binding; GRB2 -> SOS1 functional direction. Abstract only.
- PMID 8493579 (DOI: 10.1126/science.8493579): Human cDNA, yeast complementation, mammalian cells; experimental. hSos1 is a Ras GEF that binds GRB2 SH3 domains through its C-terminal domain in vivo and in vitro. Binding plus SOS1 -> Ras catalysis; no SOS1 effect on GRB2. Abstract only.
- PMID 18778683 (DOI: 10.1016/j.abb.2008.08.012): Recombinant human domains; biophysical (ITC, mutagenesis, modelling). The GRB2 nSH3 binds the Sos1 PPVPPR peptide about threefold more tightly than the cSH3. Binding only. Abstract only.
- PMID 8188688 (DOI: none): Human T cells and rat fibroblasts; experimental. In T cells the GRB2 SH3 domains bind Sos (preferentially the N-terminal SH3) and a p75 phosphoprotein. The authors speculate that SH3 ligands could conformationally influence GRB2 SH2 binding. Binding; the speculative allosteric effect was not tested as activation. Abstract only.
- PMID 16906159 (DOI: 10.1038/nsmb1133): Human Jurkat T cells, biophysics and imaging; experimental. Simultaneous multivalent binding of GRB2 to LAT (SH2) and SOS1 (SH3) oligomerised these ligands into signalling clusters. Co-assembly; not causal activation of GRB2 by SOS1. Abstract only.
- PMID 8810325 (DOI: 10.1074/jbc.271.41.25533): CHO cells with insulin/EGF stimulation; experimental (co-IP, in vitro binding). SOS associates with Grb2, CrkII and Nck. EGF did not alter the Grb2-SOS association; insulin induced dissociation. Binding dynamics only. Abstract only.
- PMID 22427012 (DOI: 10.3892/or.2012.1726): Human MCF-7 breast cancer cells; experimental. EGF increased Grb2-Sos1 binding, Ras activation and JNK signalling, and PKGII reversed this by blocking EGFR activation. Binding as a readout downstream of EGFR; no SOS1 -> GRB2 regulation. Abstract only.
- PMID 28166272 (DOI: 10.1371/journal.pone.0171464): Human cell line, bacterial effector Cif; experimental. Cif-induced ERK activation depended on membrane recruitment of the Grb2-SOS1 complex and altered SOS1 phosphorylation. Complex-level; no SOS1 -> GRB2 effect. Abstract only.
- PMID 8816480 (DOI: 10.1128/MCB.16.10.5674): COS cells, site mutants; experimental. MAP kinase phosphorylation of hSos1 C-terminal sites lowered Grb2 binding affinity. The regulation targets SOS1 (ERK -> SOS1); GRB2 is the binding partner, not a regulated target. Abstract only.

### Conflicting or context-specific evidence
- No reviewed abstract contradicts the binding interpretation. The only hint of an effect on GRB2 is speculative conformational coupling between the SH3 and SH2 domains [8188688] and co-oligomerisation in T-cell LAT clusters [16906159]. Neither is shown to change GRB2 signalling output in epithelial RTK signalling.
- The Grb2-SOS1 association can be constitutive (EGF did not change it in CHO cells [8810325]) or stimulus-increased (MCF-7 [22427012]). This affects complex abundance, not a causal SOS1 -> GRB2 edge.
- Context: mostly fibroblast, T-cell and breast-cancer lines plus biophysics; no NSCLC or ALK-fusion data.

### Excluded references
- PMID 14679214 (DOI: 10.1074/jbc.M309909200): SILAC peptide pull-down method (HeLa). A Sos proline-rich peptide retrieves Grb2 and other SH3 proteins. Proteomic binding screen; adds nothing on direction or causality beyond the binding already documented.

### Open questions for researcher judgment
- Keeping both GRB2 -> SOS1 and SOS1 -> GRB2 would create a two-node positive loop that can latch ON in an asynchronous Boolean model. The reviewed literature does not support the SOS1 -> GRB2 arm.
- If a "GRB2-SOS1 complex" abstraction is wanted, a single node or GRB2 -> SOS1 alone captures the biology. This is a topology decision.
- The remaining 67 of 77 linked references were not reviewed (bounded sample). Given the uniformity of the sample, a causal SOS1 -> GRB2 report is unlikely but cannot be excluded.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["8479541", "8493579", "18778683", "8188688", "16906159", "8810325", "22427012", "28166272", "8816480"], "excluded_pmids": ["14679214"], "edge": ["SOS1", "stimulation", "GRB2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
