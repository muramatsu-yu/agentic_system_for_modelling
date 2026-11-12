## Edge: CASP3 -> BCL2L11

**Verdict:** contradicted
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal database edge [CASP3, stimulation, BCL2L11] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. The database record carries no linked reference, so one bounded search_articles call was made for post-translational regulation of Bim by caspase-3, and a second for Bim-to-caspase apoptosis (the latter served the sibling edge BCL2L11 -> CASP3). Access was abstract-level only; no full text was read.

### Evidence summary
Feedback from caspase-3 onto BIM does exist in the literature, but it runs the opposite way to the database sign. In osteoclasts and in mouse embryonic fibroblasts, Bim is degraded after caspase-3 activation, through the ubiquitin/proteasome pathway and in association with the E3 ligase c-Cbl; knockdown of caspase-3, or caspase-3 knockout, blocks Bim degradation, while caspase-7 knockdown does not [17592965]. The authors describe this explicitly as a negative feedback loop in the Bim-caspase-3 axis. Caspase-3-null osteoclasts had a shorter lifespan and higher resorbing activity, so the loop has consequences in cells that are still alive, not only during execution. I found no evidence that caspase-3 increases BIM levels or activity. Proposed sign for the model: none (remove edge) — the recorded "stimulation" is not supported, and the opposite sign rests on one laboratory in a single non-epithelial lineage. Directness: indirect; caspase-3 promotes proteasomal degradation of Bim rather than cleaving it to an active form, with c-Cbl-dependent ubiquitination as the intermediate step. Boolean role: n.a. (the stated edge should not be encoded). Acts in a viable cell: unclear.

### Supporting evidence
- PMID 17592965 (DOI: 10.1359/jbmr.070619): Mouse osteoclasts, including caspase-3-/- bone marrow-derived osteoclasts and RNAi knockdowns; experimental (time-course, protease/proteasome inhibitors, genetic knockout). Bim was degraded after caspase-3 activation via ubiquitin/proteasome pathways; degradation was suppressed by caspase inhibitor, proteasome inhibitor, caspase-3 knockdown or caspase-3 deletion, but not by caspase-7 knockdown. Association of Bim with c-Cbl required caspase-3. Caspase-3-null osteoclasts lived shorter and resorbed more bone. Indirect (degradation route); direction CASP3 -> BCL2L11 confirmed; sign is inhibition, contradicting the database record.
- PMID 17584989 (DOI: 10.1196/annals.1402.001): Mouse embryonic fibroblasts with Tet-off-regulated Bcl-2 and overexpressed Bim, plus osteoclasts; indexed as a review but reports the group's own in-vitro system. Lowering Bcl-2 induced caspase-3 and caspase-7 activation followed by Bim degradation; caspase-3 knockdown suppressed Bim degradation, caspase-7 knockdown did not. Same direction and same inhibitory sign. Treated as corroborating background rather than as an independent dataset, since it describes the same laboratory's work.

### Conflicting or context-specific evidence
- The evidence base is narrow: one group, mouse, osteoclast and fibroblast lineages, nothing in epithelial or lung tumour cells and nothing in a human oncogene-driven background. Transfer to an ALK-positive NSCLC cell is an assumption.
- The phase is genuinely ambiguous here. Bim degradation was measured during the course of osteoclast apoptosis (execution-phase), yet the caspase-3-null phenotype — shorter lifespan, higher activity — implies the loop also tunes survival of viable osteoclasts. Neither reading supports the recorded positive sign.
- Taken with the sibling edge BCL2L11 -> CASP3, the database as recorded creates a positive feedback loop (BIM raises caspase-3, caspase-3 raises BIM). The literature instead supports a negative feedback loop, which is exactly the topology that would prevent a self-sustaining apoptotic oscillation at baseline.
- One review chapter summarising the same caspase-3/Bim axis was excluded as a secondary account of the same primary data.

### Excluded references
- PMID 19950021 (DOI: 10.1007/978-1-4419-1050-9_12): Book-chapter review by the same group summarising Bim degradation under caspase-3 control in osteoclasts; excluded as a secondary summary of the primary data already counted above, not an independent observation.

### Open questions for researcher judgment
- Whether to delete the edge outright or to replace it with an inhibitory CASP3 -| BCL2L11 edge. Replacement would be a new manual edge and would need its own candidate report, its own approval, and better-matched evidence than a single mouse osteoclast study.
- Whether any epithelial or NSCLC system shows caspase-3-dependent Bim turnover. Not resolvable from the abstracts reviewed here.

```yaml
{"verdict": "contradicted", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["17592965", "17584989"], "excluded_pmids": ["19950021"], "edge": ["CASP3", "stimulation", "BCL2L11"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
