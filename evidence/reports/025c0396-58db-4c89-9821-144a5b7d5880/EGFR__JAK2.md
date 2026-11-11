## Edge: EGFR -> JAK2

**Verdict:** supported
**Interaction type:** activation
**Confidence:** low

Review scope: literal OmniPath edge [EGFR, undefined, JAK2] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 6 references, and all 6 were retrieved. The linked references settled existence and sign, so no search_articles call was made for this edge. One PMID surfaced by the sibling MAPK3 -> STAT3 search (16788692) is also cited because it tests EGFR and JAK2 dependence together. Access was abstract-level only.

### Evidence summary
Two linked experimental studies show that EGF/EGFR stimulation leads to JAK tyrosine phosphorylation or recruitment. In A431 cells, Jaks were constitutively associated with ErbB receptors and became tyrosine phosphorylated after EGF-family ligands. This depended on c-Src (Src inhibitors and dominant-negative c-Src abolished Jak phosphorylation), so EGFR activates JAK indirectly through SRC. In primary human esophageal keratinocytes overexpressing EGFR, EGFR stimulation drove STAT1/STAT3 complex formation with JAK1 and JAK2, and STAT activation and migration were JAK-dependent (AG490). In mouse proximal tubule cells under oxidant stress, STAT3 tyrosine phosphorylation required both EGFR and JAK2 activity. Two other linked papers describe the reverse direction: JAK2 phosphorylates EGFR (growth hormone signalling in liver; JAK2-dependent EGFR activation in EGFRvIII glioblastoma). The sign of EGFR -> JAK2 is consistently activating. The functional need for JAK2 downstream of EGFR varies: in A431 cells, dominant-negative Jaks did not block EGF-induced STAT phosphorylation. Proposed sign for the model: activation. Directness: indirect via SRC (A431); JAK2 recruitment into EGFR–STAT complexes in keratinocytes, mechanism not specified in the abstract.

### Supporting evidence
- PMID 10358079 (DOI: 10.1074/jbc.274.24.17209): Human A431 epidermoid carcinoma cells and other ErbB-expressing cells; experimental (Src inhibitors, dominant-negative c-Src and Jaks). Jaks associate constitutively with ErbB receptors and are tyrosine phosphorylated after EGF-related ligands, in a Src-dependent way. Dominant-negative Jaks did not affect EGF-induced STAT phosphorylation. Indirect (via SRC); the abstract does not name the Jak isoforms. Abstract only.
- PMID 15284024 (DOI: 10.1152/ajpgi.00253.2004): Primary human esophageal keratinocytes overexpressing EGFR; experimental (AG490). EGFR stimulation induced STAT1/STAT3 complex formation with JAK1 and JAK2, and JAK-dependent STAT activation, MMP-1 activity and migration. Supports EGFR -> JAK2 (recruitment/activation); epithelial, non-cancer. Abstract only.
- PMID 16788692 (DOI: 10.1038/sj.ki.5001604): Mouse proximal tubule TKPTS cells and kidney ischemia/reperfusion; experimental (AG1478, AG490, dominant-negative STAT3). STAT3 tyrosine phosphorylation under severe oxidant stress depended on both EGFR and JAK2, consistent with EGFR acting upstream of JAK2/STAT3. Indirect; stress context. Abstract only. [Surfaced by the sibling MAPK3 -> STAT3 search]
- PMID 9363897 (DOI: 10.1038/36369): Mouse liver and CHO/cell lines; experimental. Growth hormone-activated JAK2 phosphorylates EGFR (including Tyr1068) and creates Grb2 docking for MAP kinase activation, independent of EGFR kinase activity. Reverse direction (JAK2 -> EGFR); recorded as directional context. Abstract only.
- PMID 23838182 (DOI: 10.1126/scisignal.2003900): Human glioblastoma cells (U87MG/EGFRvIII, PTEN-deficient) and xenografts; experimental (allosteric JAK2 inhibitor G5-7). JAK2 mediates phosphorylation and activation of EGFR and STAT3. Reverse direction (JAK2 -> EGFR); recorded as directional context. Abstract only.

### Conflicting or context-specific evidence
- Direction: a JAK2 -> EGFR route is also documented [9363897; 23838182]. The OmniPath "undefined" record may combine both directions. The two directions do not contradict each other; they describe reciprocal crosstalk.
- Functional role: in A431 cells, EGF-induced STAT activation was Src-dependent and Jak-independent [10358079]. In primary esophageal keratinocytes, EGFR-driven STAT activation was JAK-dependent [15284024]. So whether JAK2 is a needed intermediate between EGFR and STAT3 depends on context.
- No reviewed study is in NSCLC or ALK-driven cells.

### Excluded references
- PMID 16273093 (DOI: 10.1038/nature04177): Protein microarrays of human SH2/PTB domains vs ErbB phosphopeptides. In vitro binding affinities only; the abstract does not mention JAK2; insufficient for a causal edge.
- PMID 10635327 (DOI: 10.1016/s1097-2765(00)80231-2): c-Cbl ubiquitin ligase activity and EGFR down-regulation. Off-topic (no JAK2).

### Open questions for researcher judgment
- If the model already has EGFR -> SRC and SRC -> STAT3 (or ALK -> STAT3), an EGFR -> JAK2 activation edge adds a parallel indirect path. Decide whether JAK2 should be an intermediate for EGF-driven STAT3 in this cell context, given the A431 result that Jaks were dispensable.
- The A431 abstract does not name JAK2 specifically; the isoform-level assignment depends on the keratinocyte study.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "low", "supporting_pmids": ["10358079", "15284024", "16788692", "9363897", "23838182"], "excluded_pmids": ["16273093", "10635327"], "edge": ["EGFR", "undefined", "JAK2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
