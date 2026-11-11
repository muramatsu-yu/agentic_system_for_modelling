## Edge: NEK7 -> EML4

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Literal queued edge: [NEK7, bimodal, EML4]. The record has one linked reference (31409757). No search was performed, because the linked reference settles direction and sign. One sibling-edge reference retrieved in this cluster (25740311) is used for fusion-relevance context only. Source access: PubMed metadata and abstracts only.

### Evidence summary
NEK7 and NEK6 phosphorylate the basic N-terminal domain of wild-type EML4 at S144 and S146 in vitro. In cells, depleting these kinases increased EML4 binding to mitotic microtubules, and constitutively active NEK7 (or NEK6) reduced EML4 association with interphase microtubules. NEK7 therefore lowers EML4's microtubule affinity and, with it, EML4's microtubule-stabilising activity. This mitotic step is needed for efficient chromosome congression. The supported sign is inhibition of EML4 microtubule binding/function. The abstract does not support a positive sign, and the bimodal label likely reflects inconsistent curation of a phosphorylation event. Proposed sign for the model: inhibition. Directness: direct (kinase-substrate phosphorylation of EML4 S144/S146). The evidence concerns wild-type EML4, not the fusion.

### Supporting evidence
- PMID 31409757 (DOI: 10.1126/scisignal.aaw2939): Human HeLa and HEK293 cells, in vitro kinase assays, microtubule sedimentation and cryo-EM; experimental. NEK6 and NEK7 phosphorylated the EML4 N-terminal domain at S144/S146. Their depletion increased EML4 binding to mitotic microtubules, and a non-phosphorylatable S144A/S146A mutant bound mitotic microtubules inappropriately, over-stabilised them and impaired chromosome congression. Constitutively active NEK6 or NEK7 reduced EML4 association with interphase microtubules. Direct; sign = inhibition of EML4 microtubule binding. Wild-type EML4; non-lung cells; mitotic context.

### Conflicting or context-specific evidence
- Fusion relevance: the abstract addresses wild-type EML4 only. Based on the commonly reported EML4-ALK variant 1 breakpoint (EML4 exon 13), the EML4 N-terminal region containing S144/S146 would be expected in the V1 fusion. This was not tested in the reviewed abstract and is stated here as structural background, not as a finding.
- Even if the sites are retained, the functional readout (microtubule association) does not obviously transfer to V1. In 25740311 (Biochem J; DOI 10.1042/BJ20150039), of the fusions examined only EML4-ALK variant 3, which keeps the trimerisation domain and basic region but lacks the WD40/TAPE repeats, localised to microtubules, both recombinantly and in H2228 cells. V1 did not. So the consequence of NEK7 phosphorylation for V1 is unknown.
- NEK6 and NEK7 act redundantly in the supporting study. The two kinases' individual contributions cannot be separated from the abstract.

### Excluded references

### Open questions for researcher judgment
- Which entity does the EML4 seed represent: wild-type EML4 (the non-rearranged allele), the EML4 portion of the fusion, or both? The edge is supported for wild-type EML4. Its relevance to an EML4-ALK V1 model, where fusion activity is clamped through ALK, depends on that choice.
- If the EML4 node has no downstream function in the model beyond mitosis or microtubule readouts, the edge may have no effect on the proliferation, apoptosis or survival readouts.
- A parallel NEK6 -> EML4 candidate report already exists (candidates/NEK6__EML4.md) and rests on the same single study. Should only one of NEK6/NEK7 be retained to avoid redundant inputs?

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["31409757"], "excluded_pmids": [], "edge": ["NEK7", "bimodal", "EML4"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
