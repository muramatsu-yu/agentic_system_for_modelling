## Edge: NRG1 -> EGFR

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

Review scope: literal OmniPath edge [NRG1, undefined, EGFR] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 5 references, and all 5 were retrieved. Only one addresses EGFR directly, so one bounded search_articles call was made (heregulin/neuregulin/NRG1/NDF in the title AND EGFR/ErbB1 AND transactivation/tyrosine phosphorylation/heterodimer; 38 hits, top 6 retrieved). Access was abstract-level only.

### Evidence summary
NRG1 (heregulin/NDF) is a direct ligand of ErbB3 and ErbB4. It activates ErbB2 through heterodimers, and the reviewed abstracts do not describe direct binding to EGFR. The two linked references with a defined source are an interaction-assay method and a computational interaction predictor. Two others describe NRG1 -> HER3/HER2 signalling with no EGFR readout. The one linked study that measured EGFR found that NDF inhibited EGF binding to EGFR in a cell type-specific, reversible way. NDF lowered EGFR affinity (faster ligand dissociation, slower association), and the authors attribute this to NDF-occupied EGFR–ErbB heterodimers. The effect disappeared when EGFR or ErbB2 was overexpressed. In breast cancer cells, heregulin lowered ErbB2 and ErbB3 expression but left EGFR levels unchanged. No reviewed abstract showed NRG1-induced EGFR activation (transactivation) as a causal effect. Proposed sign for the model: none (remove edge); NRG1 should act through ERBB3/ERBB4 and ERBB2. Directness: no direct ligand–receptor interaction; the only documented effect (reduced EGF-binding affinity) is indirect, via ErbB heterodimers, and specific to cell type.

### Supporting evidence
- PMID 7730382 (DOI: 10.1074/jbc.270.17.9982): Human breast cancer and other ErbB-expressing cell lines; experimental (binding kinetics, co-immunoprecipitation). NDF/heregulin inhibited EGF binding to EGFR by lowering affinity, attributed to heterodimer formation. The effect was cell type-specific, reversible and lost when EGFR or ErbB2 was overexpressed. Indirect; inhibitory at the level of ligand binding; context-dependent. Abstract only.
- PMID 24692179 (DOI: 10.1002/jcp.24637): Human breast cancer cell lines; experimental. Heregulin lowered ErbB2 and ErbB3 mRNA and protein through an AKT-dependent pathway, while EGFR levels were unaffected. Shows no regulation of EGFR abundance by NRG1. Abstract only. [Search result]
- PMID 10797304 (DOI: 10.1002/(SICI)1097-4652(200006)183:3<301::AID-JCP2>3.0.CO;2-W): Nontransformed human mammary epithelial cells H16N-2 and MCF-10A; experimental. Heregulins activate ErbB2 through direct binding to ErbB3 or ErbB4, and heregulin-beta strongly recruits PI3K via ErbB2/ErbB3. Supports routing NRG1 through ERBB3/ERBB2, not EGFR; the abstract reports no EGFR activation by heregulin. Abstract only. [Search result]

### Conflicting or context-specific evidence
- Heregulin can engage EGFR inside EGFR–ErbB3 asymmetric heterodimers in EGFR-high breast cancer cells (see the sibling report MAPK1__EGFR.md in this session). Such heterodimer transactivation was not shown as an NRG1 -> EGFR activation in any abstract reviewed here.
- The only direct functional effect found is negative and limited to EGF binding affinity in specific cell types [7730382]. It is not a regulation of EGFR activity that a Boolean edge could represent cleanly.
- No reviewed study is in NSCLC or ALK-driven cells.

### Excluded references
- PMID 24658140 (DOI: 10.1038/nmeth.2895): Mammalian membrane two-hybrid (MaMTH) method; CRKII–EGFR(L858R) in NSCLC cells. No NRG1 -> EGFR claim in the abstract; interaction-screen record.
- PMID 25402006 (DOI: 10.1038/nmeth.3178): FpClass computational PPI prediction. Computational; no directed regulation.
- PMID 30813222 (DOI: 10.3390/ijms20040948): Rat alveolar epithelial cells and VILI model; stretch-induced NRG1 activates HER2 via HER3. No EGFR readout in the abstract.
- PMID 32251632 (DOI: 10.1016/j.lfs.2020.117634): Human plasma; circulating NRG1 and ErbB3 activating activity. No EGFR readout.
- PMID 7760847 (DOI: 10.1210/mend.9.1.7760847): Mouse HC11 mammary cells; NDF induces ErbB2 and ErbB3 tyrosine phosphorylation and regulates differentiation. EGFR activation by NDF not addressed in the abstract. [Search result]
- PMID 29515761 (DOI: 10.18632/oncotarget.23800): Invasive mucinous lung adenocarcinoma; NRG1 fusions predicted by phospho-ErbB3. ErbB2/ErbB3 only; no EGFR readout. [Search result]
- PMID 15358134 (DOI: 10.1016/j.bbrc.2004.07.066): Neuroglycan C is a direct ErbB3 ligand. Off-topic (not NRG1, no EGFR). [Search result]
- PMID 10600838 (DOI: 10.1152/ajpheart.1999.277.6.H2205): HUVEC (EGFR undetectable); neuregulin signals via ErbB2/3/4 to angiogenesis. No information on NRG1 -> EGFR. [Search result]

### Open questions for researcher judgment
- If the model represents heregulin as NRG1 -> ERBB3 (and ERBB4), with ERBB3–ERBB2 heterodimer activation downstream, removing NRG1 -> EGFR leaves heregulin's main bypass route (ERBB3 -> PI3K) intact. Confirm that these edges exist before removing this one.
- Whether EGFR–ERBB3 heterodimer transphosphorylation under heregulin should be modelled (as ERBB3 -> EGFR or via a heterodimer node) is a separate topology question that would need its own review.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["7730382", "24692179", "10797304"], "excluded_pmids": ["24658140", "25402006", "30813222", "32251632", "7760847", "29515761", "15358134", "10600838"], "edge": ["NRG1", "undefined", "EGFR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
