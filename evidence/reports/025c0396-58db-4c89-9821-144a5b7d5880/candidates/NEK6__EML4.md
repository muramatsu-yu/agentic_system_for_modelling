## Edge: NEK6 -> EML4

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Candidate-node review (shortlist B, candidate NEK6). Literal queued edge: [NEK6, bimodal, EML4]. Source: PubMed metadata/abstracts only. The bounded search for NEK6 with EML4 or EML4-ALK returned a single record (31409757, below).

### Evidence summary
NEK6 and NEK7 phosphorylate the N-terminal domain of EML4 (wild-type EML4) at two serines (S144/S146) in vitro. In cells, depleting these kinases increases EML4 binding to mitotic microtubules, and constitutively active NEK6 or NEK7 reduces EML4 association with interphase microtubules. The supported sign is inhibition, meaning NEK6 lowers EML4's microtubule association and stabilising function. The bimodal label is not supported. One study supports the edge, it concerns wild-type EML4 rather than the EML4-ALK fusion, and NEK6 and NEK7 act redundantly. Confidence is medium.

### Supporting evidence
- PMID 31409757 (DOI: 10.1126/scisignal.aaw2939): HeLa and HEK293 cells, in vitro kinase assays, cryo-EM; experimental. NEK6 and NEK7 phosphorylated the basic N-terminal domain of EML4 at S144/S146. Depleting both kinases increased EML4 binding to mitotic microtubules. A non-phosphorylatable S144A/S146A mutant bound mitotic microtubules inappropriately, stabilised them and impaired chromosome congression. Constitutively active NEK6 or NEK7 reduced EML4 association with interphase microtubules. Direct; sign = inhibition of EML4 microtubule binding. Wild-type EML4; not lung cancer.

### Conflicting or context-specific evidence
- PMID 25740311 (DOI: 10.1042/BJ20150039): Reviewed, not counted as support. Of the EML4-ALK fusions examined, only variant 3 (which keeps the trimerisation domain and basic region but no WD40 repeats) localised to microtubules, both recombinantly and in H2228 cells. V1 did not. If the model's EML4 node stands for the fusion's microtubule-binding behaviour, NEK6 phosphorylation of EML4 has no evident function in V1.
- PMID 35656694 (DOI: 10.1158/1541-7786.MCR-21-1010): Reviewed, not counted as support. EML4-ALK V3 but not V1 localised to spindle microtubules and caused mitotic errors, while wild-type EML4 behaved as a microtubule-stabilising protein. This is consistent with assumption A3.
- NEK6 and NEK7 were manipulated together in the supporting study, so NEK6's contribution cannot be separated from NEK7's in the abstract. NEK7 is already a seed, so this regulatory input to EML4 may already be representable through NEK7.

### Excluded references
- PMID 17145710 (DOI: 10.1093/nar/gkl958): Database resource paper (IntAct); not primary evidence for NEK6-EML4.
- PMID 17353931 (DOI: 10.1038/msb4100134): Large-scale mass-spectrometry interaction map. The abstract does not mention NEK6 or EML4, so any NEK6-EML4 association in the dataset cannot be evaluated from the abstract and would at most indicate binding, not sign.

### Open questions for researcher judgment
- What does the seed node EML4 represent: wild-type EML4 (the second, non-fused allele), the EML4 portion of the fusion, or both? The edge applies to wild-type EML4, and its relevance to V1 depends on that choice.
- Given NEK6/NEK7 redundancy, would an existing NEK7 -| EML4 edge (if present in the base network) make NEK6 unnecessary? The base-network edge list for this session was not available to this reviewer.

```yaml
{"verdict":"supported","interaction_type":"inhibition","confidence":"medium","supporting_pmids":["31409757"],"excluded_pmids":["17145710","17353931"],"edge":["NEK6","bimodal","EML4"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
