## Edge: AKT1 -> STAT3

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

### Evidence summary
The single linked reference is a primary study in human breast cancer cells that dissects an EGF-AKT-mTOR-STAT3 axis controlling CCR1 transcription, and it does test the causal step at issue: pharmacological inhibition and shRNA knockdown showed that AKT-dependent mTOR activation drives phosphorylation of STAT3 at serine-727, which is required for EGF-induced CCR1 promoter activity. Direction is therefore as stated (AKT1 upstream of STAT3) and the sign is activation, but the mechanism is indirect through mTOR and concerns the S727 site that modulates STAT3 transcriptional output, not the Y705 site that drives STAT3 dimerisation and nuclear translocation. Only the abstract was reviewed. This is a mechanistically distinct, additive input compared with the already-modelled JAK2 -> STAT3 and ALK -> STAT3 edges, which supply canonical Y705 activation, so it should be treated as an amplifier rather than an independent switch.
Proposed sign for the model: activation.
Directness: indirect via MTOR (a node already present in this model), acting on STAT3 S727.
Boolean role: amplifying/permissive, not sufficient; STAT3 activation in this model should still require a tyrosine-kinase input (JAK2 or ALK), with AKT1 contributing additively rather than through an OR that could latch STAT3 ON.

### Supporting evidence
- PMID 29212252 (DOI: 10.18632/oncotarget.21813): human breast cancer cell lines plus human invasive ductal carcinoma tissue comparison; experimental, using promoter-reporter analysis, pharmacological inhibitors and shRNA knockdown of STAT3 and pathway components. Showed that EGF stimulation activates AKT, that AKT-dependent mTOR activation mediates STAT3 serine-727 phosphorylation, and that STAT3 is required for EGF-induced CCR1 transcription, invasion and metastasis phenotypes. Supports edge existence and an activating sign in the stated direction; INDIRECT (via mTOR) and site-restricted (S727).

### Conflicting or context-specific evidence
- Context is EGF-stimulated breast carcinoma cells, not ALK-positive lung adenocarcinoma; the edge is plausible as generic epithelial growth-factor signalling but has not been shown in this model's disease context at abstract level.
- The mechanism is routed through mTOR, which is an explicit node in this topology. Encoding AKT1 -> STAT3 directly risks double-counting if an AKT1 -> MTOR -> STAT3 path is or becomes represented; alternatively the regulation could be attached to MTOR rather than AKT1.
- S727 phosphorylation modulates STAT3 transcriptional activity and in some systems can even restrain Y705-driven signalling, so a Boolean activation edge is an approximation; no abstract reviewed here reports AKT inhibiting STAT3.
- Single primary source; no independent replication was retrieved within the retrieval budget for this edge.

### Excluded references
- (none) The single linked reference was usable and is cited above.

### Open questions for researcher judgment
- Whether to attach this regulation to MTOR instead of AKT1, given that mTOR is the proximal kinase in the documented mechanism and is already a node.
- Whether the model's STAT3 rule should combine AKT1 conjunctively with JAK2/ALK (amplifier semantics) rather than disjunctively, to avoid AKT-driven latching of the STAT3 survival readout under ALK TKI perturbation.
- Whether S727-only activation is a meaningful ON state for the STAT3 node as defined in MODEL_SPEC; this is a modelling-semantics decision, not a literature question.
- Abstract-level access only; no full text was retrieved.

```yaml
{
  "verdict": "supported",
  "interaction_type": "activation",
  "confidence": "medium",
  "supporting_pmids": ["29212252"],
  "excluded_pmids": [],
  "edge": ["AKT1", "stimulation", "STAT3"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
