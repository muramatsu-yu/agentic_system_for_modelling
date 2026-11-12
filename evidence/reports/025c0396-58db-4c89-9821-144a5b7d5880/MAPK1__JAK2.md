## Edge: MAPK1 -> JAK2

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** low

Review scope: literal OmniPath edge [MAPK1, inhibition, JAK2] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. Both unique linked references were retrieved and reviewed; they are the same two references that back MAPK3 -| JAK2 and were adjudicated from one fetch. No search_articles call was needed. Access was abstract/metadata-level only; no full text was read. Source: PubMed.

### Evidence summary
The linked references establish a MEK/ERK-dependent inhibitory input onto JAK2 acting through phosphorylation of JAK2 Ser523: growth hormone, EGF and PMA stimulate Ser523 phosphorylation, the MEK1 inhibitor U0126 blocks it, and mutation of Ser523 enhances JAK2 kinase activity and downstream JAK2/STAT5 tyrosine phosphorylation [16705159]. An independent study confirms that Ser523 phosphorylation restrains JAK2 activity, with mutation sensitising and prolonging signalling [16705160], though it does not attribute the phosphorylation to ERK. Direction (ERK module -> JAK2) and negative sign therefore match the database record, but the responsible kinase is explicitly left open as "ERK1 and/or ERK2 or another as-yet-unidentified kinase downstream of MEK1", so paralog specificity and directness are unresolved at abstract level. Proposed sign for the model: inhibition. Directness: indirect via an unidentified MEK1-downstream kinase cannot be excluded; direct ERK2 phosphorylation of JAK2 Ser523 is hypothesised but not demonstrated (candidate intermediates include RSK-family kinases, which the abstracts do not test). Boolean role: amplifying/permissive — ERK dampens JAK2 output rather than abolishing it (Ser523-mutant JAK2 signals more strongly, but wild-type JAK2 still signals while ERK is active), so it should not be encoded as a sufficient standalone inhibitor.

### Supporting evidence
- PMID 16705159 (DOI: 10.1128/MCB.01591-05): Mouse 3T3-F442A preadipocytes and COS cells (MeSH lists human, mouse and Chlorocebus material); phosphopeptide enrichment/mass spectrometry, site-directed mutagenesis and pharmacological MEK1 inhibition; experimental. JAK2 Ser523 phosphorylation is rapid and transient after growth hormone and is also induced by EGF and PMA; U0126 suppresses it; Ser523 mutation increases JAK2 kinase activity and GH-dependent JAK2 and Stat5 tyrosine phosphorylation, indicating the modification is inhibitory. Direct for sign and for direction at the MEK/ERK-module level; indirect for a specifically ERK2-catalysed event.
- PMID 16705160 (DOI: 10.1128/MCB.01589-05): Human HEK293 cells and mouse spleen; tandem mass spectrometry and mutagenesis; experimental. Ser523 is phosphorylated in intact cells and in vivo; mutation of Ser523 sensitises and prolongs Jak2 signalling downstream of the leptin receptor intracellular domain, independent of Tyr570-mediated inhibition. Supports the inhibitory consequence of Ser523 phosphorylation; indirect for ERK involvement, which is not tested in this study.

### Conflicting or context-specific evidence
- Contexts are growth hormone and leptin receptor signalling in preadipocyte, HEK293 and COS systems, not ALK-positive lung adenocarcinoma. No NSCLC or ALK-fusion evidence was retrieved.
- EGF is reported as a stimulus of Ser523 phosphorylation [16705159], which makes the feedback relevant to the EGF/NRG1 perturbations in this model, but the magnitude of JAK2 suppression in epithelial cancer cells is not quantified in the abstracts.
- The two papers agree on sign; the open disagreement concerns attribution of the kinase, not direction.
- Encoding ERK -| JAK2 as a hard Boolean inhibition would create a negative loop with the already-modelled JAK2 -> MAPK1 edge and could suppress the STAT3 survival readout whenever ERK is ON; the evidence supports only a dampening effect, so a permissive or AND-gated encoding is more faithful.

### Excluded references
- None.

### Open questions for researcher judgment
- Whether ERK2 phosphorylates JAK2 Ser523 directly or through a MEK1-downstream intermediate; abstracts cannot settle this, and in vitro kinase data from full text would be needed.
- Whether both paralog edges (MAPK1 -| JAK2 and MAPK3 -| JAK2) should be retained, since they rest on the same paralog-agnostic experiment and would, under OR-combination, double the apparent feedback strength.
- Whether this feedback is operative in ALK-driven NSCLC, where JAK2/STAT3 is a key survival arm; no context-matched evidence was found.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "low", "supporting_pmids": ["16705159", "16705160"], "excluded_pmids": [], "edge": ["MAPK1", "inhibition", "JAK2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
