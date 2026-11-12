## Edge: MAPK3 -> JAK2

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** low

Review scope: literal OmniPath edge [MAPK3, inhibition, JAK2] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. Both unique linked references were retrieved and reviewed; they are the same two references that back MAPK1 -| JAK2 and were adjudicated from one fetch. No search_articles call was needed. Access was abstract/metadata-level only; no full text was read. Source: PubMed.

### Evidence summary
The evidence base is identical to that for ERK2 and supports a MEK/ERK-dependent negative input onto JAK2 via phosphorylation of JAK2 Ser523: growth hormone, EGF and PMA induce Ser523 phosphorylation, the MEK1 inhibitor U0126 blocks it, and Ser523 mutation increases JAK2 kinase activity and GH-dependent JAK2/Stat5 tyrosine phosphorylation [16705159]; a second study independently shows Ser523 phosphorylation restrains JAK2 signalling [16705160]. Critically, the primary source attributes the activity to "ERK1 and/or ERK2 or another as-yet-unidentified kinase downstream of MEK1", so ERK1-specific causality is not demonstrated — no retrieved abstract separates the paralogs experimentally. Direction and sign match the database record; paralog specificity and directness do not. Proposed sign for the model: inhibition. Directness: indirect — the demonstrated dependency is on MEK1 activity, and a MEK1-downstream intermediate kinase is not excluded; direct ERK1-catalysed phosphorylation of JAK2 Ser523 remains a hypothesis in the source. Boolean role: amplifying/permissive — attenuation of JAK2 activity rather than abolition; not sufficient alone to drive JAK2 OFF.

### Supporting evidence
- PMID 16705159 (DOI: 10.1128/MCB.01591-05): Mouse 3T3-F442A preadipocytes and COS cells (MeSH lists human, mouse and Chlorocebus material); phosphoproteomics, site-directed mutagenesis and pharmacological MEK1 inhibition; experimental. JAK2 Ser523 phosphorylation is MEK1-dependent and GH/EGF/PMA-inducible; Ser523 mutation enhances JAK2 kinase activity and downstream signalling, indicating the modification is inhibitory. Direct for sign and for direction at the MEK/ERK-module level; indirect for an ERK1-specific, direct event.
- PMID 16705160 (DOI: 10.1128/MCB.01589-05): Human HEK293 cells and mouse spleen; tandem mass spectrometry and mutagenesis; experimental. Ser523 phosphorylation inhibits Jak2 activity; mutation sensitises and prolongs leptin-receptor-driven Jak2 signalling, independent of Tyr570-mediated inhibition. Supports the inhibitory consequence; indirect for ERK1 involvement, which is not tested.

### Conflicting or context-specific evidence
- Neither reference discriminates ERK1 (MAPK3) from ERK2 (MAPK1). Assigning the same inhibition independently to both paralogs duplicates a single experimental observation, and under OR-combination it would make the ERK -| JAK2 feedback twice as easy to satisfy in the Boolean model.
- Contexts are growth hormone and leptin receptor signalling in preadipocyte/HEK293/COS systems; no NSCLC or ALK-positive evidence was retrieved. EGF inducibility makes the feedback potentially relevant to the EGF/NRG1 perturbations modelled here, but this is not shown in epithelial cancer cells in these abstracts.
- Together with the already-modelled JAK2 -> MAPK3 edge this forms a negative loop; a hard inhibition encoding could blunt the STAT3 survival readout whenever ERK is ON, which the dampening-level evidence does not justify.

### Excluded references
- None.

### Open questions for researcher judgment
- Whether to keep ERK1 -> JAK2 and ERK2 -> JAK2 as two independent edges, collapse them into one ERK-module input, or AND-gate them, given the paralog-agnostic, MEK-inhibitor-based experiment.
- Whether ERK1 phosphorylates JAK2 Ser523 directly; abstract-level evidence is insufficient to decide.
- Whether this negative feedback is strong enough in ALK-driven NSCLC to materially affect the STAT3 readout; no context-matched data were found.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "low", "supporting_pmids": ["16705159", "16705160"], "excluded_pmids": [], "edge": ["MAPK3", "inhibition", "JAK2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
