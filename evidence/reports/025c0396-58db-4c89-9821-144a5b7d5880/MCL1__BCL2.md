## Edge: MCL1 -> BCL2

**Verdict:** insufficient evidence
**Interaction type:** binding
**Confidence:** medium

### Evidence summary
All 3 linked references were reviewed at abstract level; no search was performed, because the linked references already show the record is binding-only and a single search would not establish a causal direction. The only primary evidence for an MCL1-BCL2 relationship is a yeast two-hybrid study showing that BCL2 interacts with MCL1 (7937747). The other two linked references (a BCL2-inhibitor clinical review and an MCL1-autophagy study) do not describe any regulation of BCL2 by MCL1. MCL1 and BCL2 are both anti-apoptotic BCL2-family proteins acting in parallel; no reference shows MCL1 activating or inhibiting BCL2. Proposed sign for the model: none (remove edge). Directness: no causal regulation identified; the record reflects a yeast two-hybrid binding annotation only.

### Supporting evidence
- PMID 7937747 (DOI: 10.1073/pnas.91.20.9238): Saccharomyces cerevisiae two-hybrid system. BCL2 interacts with itself, BCL-XL, MCL1, BAX and BCL-XS; MCL1, like BCL2, rescues yeast from LexA/BAX lethality. Binding only, in a heterologous system, with no causal direction from MCL1 to BCL2 and no sign. Supports the binding-only character of the database record.

### Conflicting or context-specific evidence
- No conflicting mechanistic evidence was found, but there is no positive evidence of causal regulation either. The yeast two-hybrid interaction was not confirmed in mammalian cells in this sample.
- In BH3-mimetic pharmacology, MCL1 and BCL2 act as compensating anti-apoptotic proteins (resistance to BCL2 inhibition through MCL1 dependence). That is functional redundancy at the level of the apoptosis readout, not MCL1 regulating BCL2, and no retrieved abstract documents it as such.

### Excluded references
- PMID 26589495 (DOI: 10.1186/s13045-015-0224-3): review of venetoclax and BCL2 inhibitors in clinical development. The abstract contains no MCL1 -> BCL2 regulation, so it is insufficient.
- PMID 21139567 (DOI: 10.1038/emboj.2010.327): MCL1 as a stress sensor regulating autophagy and apoptosis in neurons. No regulation of BCL2 is described (off-topic for this edge).

### Open questions for researcher judgment
- If MCL1 and BCL2 both feed an apoptosis readout, their parallel (OR-type) anti-apoptotic contributions can be modelled without any MCL1 -> BCL2 edge. That is a readout-design decision for the researcher.
- The provenance of the OmniPath "undefined" record appears to be the yeast two-hybrid interaction. No signed source was found.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["7937747"], "excluded_pmids": ["26589495", "21139567"], "edge": ["MCL1", "undefined", "BCL2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
