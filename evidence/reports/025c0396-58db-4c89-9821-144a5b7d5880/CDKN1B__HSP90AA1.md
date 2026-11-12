## Edge: CDKN1B -> HSP90AA1

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** low

Review scope: literal OmniPath edge [CDKN1B, inhibition, HSP90AA1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links no references to this edge. As authorised by the orchestrator, one search_articles call was made: p27/p27Kip1/CDKN1B/Kip1 in title AND Hsp90/heat shock protein 90/HSP90AA1 in title. It returned 0 hits. No related-article lookup was made, keeping to the orchestrator's one-search limit. No abstracts or full texts were available for this edge.

### Evidence summary
No literature was retrieved that links p27Kip1 (CDKN1B) to HSP90AA1 in either direction, as binding, regulation of HSP90 expression or activity, or effects on chaperone availability. The database record has no linked reference to trace. Without evidence, existence, direction and sign are all unresolved. Mechanistically, a cyclin-dependent kinase inhibitor directly suppressing an abundant cytosolic chaperone is not supported by anything reviewed here. Proposed sign for the model: none (remove edge). Directness: n.a. (no evidence). Boolean role: n.a.

### Supporting evidence
- None. The single bounded search returned no records, and the edge had no linked references.

### Conflicting or context-specific evidence
- None identified. The bounded title-field search could miss studies that mention p27 and HSP90 only in the abstract or body text; this is a limitation of the search, not evidence of absence.

### Excluded references
- None.

### Open questions for researcher judgment
- Whether to drop the edge. In this model HSP90AA1 stands for chaperone availability for clients (HSP90AA1 -> AKT1, EGFR, ERBB2, RAF1, EML4), so an unsupported CDKN1B -| HSP90AA1 edge would let cell-cycle-arrest states (high p27) switch off multiple survival clients without evidence.
- If the researcher wants a broader search (abstract-field terms or a related-article lookup), that would need explicit re-dispatch.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "low", "supporting_pmids": [], "excluded_pmids": [], "edge": ["CDKN1B", "inhibition", "HSP90AA1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
