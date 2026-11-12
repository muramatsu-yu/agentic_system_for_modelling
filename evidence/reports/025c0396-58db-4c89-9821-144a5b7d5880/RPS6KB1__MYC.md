## Edge: RPS6KB1 -> MYC

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: literal database edge [RPS6KB1, stimulation, MYC] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. The database record carries no linked reference, so one bounded search_articles call was made for S6K1/p70 S6 kinase and Myc. Access was abstract-level only; no full text was read.

### Evidence summary
Primary literature supports a positive S6K1-to-MYC link despite the absent database reference, and the best-matched study is in lung cancer. S6K1 phosphorylates the Myc antagonist Mxi1 at Ser160, which triggers beta-TrCP-mediated ubiquitination and degradation of Mxi1; a non-phosphorylatable Mxi1-S160A mutant is more stable and more effective at suppressing Myc transcriptional activity, and S6K1 and Mxi1 levels are inversely correlated in human lung tumours [29507620]. A second study shows S6K1 activity and MYC are jointly required for amino-acid-responsive rDNA transcription, consistent with S6K1 operating upstream of Myc output, though it establishes co-requirement rather than causation [27385002]. Proposed sign for the model: activation. Directness: indirect — S6K1 does not act on the MYC promoter or protein directly; it phosphorylates Mxi1, whose beta-TrCP-dependent destruction de-represses Myc transcriptional activity. A separate, widely cited translational route (S6K1 -> eIF4B -> Myc translation) was reported in a paper that has since been retracted and cannot be used. Boolean role: amplifying/permissive — relieving a repressor raises Myc output but does not create it; MYC in this model also receives ERK-driven input. Acts in a viable cell: yes; this is growth-factor/nutrient signalling in proliferating cells, with no apoptotic-phase component.

### Supporting evidence
- PMID 29507620 (DOI: 10.7150/thno.22552): Human lung cancer cell lines and matched lung tumour/normal tissue; experimental (mass spectrometry, immunoprecipitation, kinase assays, ubiquitination assays, phospho-mutant stable lines, immunohistochemistry). S6K1 phosphorylates Mxi1 at Ser160, after which beta-Trcp ubiquitinates and degrades it; Mxi1-S160A resisted degradation, was more stable, and more strongly suppressed Myc transcriptional activity and radioresistance; S6K1 and Mxi1 expression were inversely correlated in patient tissue. Indirect but mechanistically complete; direction and positive sign supported; lung cancer context, which is the closest available match to this project.
- PMID 27385002 (DOI: 10.18632/oncotarget.10346): Human HeLa cells and rat material, amino acid and growth factor modulation; experimental (rDNA transcription initiation/elongation and processing assays, dominant-negative constructs, siRNA). Modulation of rDNA transcription by amino acid availability was dependent on both mTORC1 activation of S6K1 and on MYC activity. Weak support only: it shows the two act in the same growth-control axis and that S6K1 is required, but it does not demonstrate that S6K1 raises Myc level or activity.

### Conflicting or context-specific evidence
- The cleanest mechanistic claim in the field — that S6K1 enhances Myc translation by phosphorylating eIF4B to unwind the Myc 5' UTR — comes from a paper that PubMed flags as a retracted publication. It is excluded below and is not used in this assessment. Researchers should not rely on that route unless independently re-established.
- The supported route changes MYC transcriptional activity by removing a repressor (Mxi1), not by increasing MYC transcription. If the model's MYC node is meant to represent transcript level, this edge is a poorer fit than if it represents Myc activity. The model's existing MAPK1/3 -> MYC edges act on a different layer again, so the two should not be assumed interchangeable.
- The lung cancer study is not ALK-specific, and the functional readouts are radioresistance and Mxi1 stability rather than proliferation under ALK TKI.
- MXI1 and beta-TrCP are not nodes in this model, so the intermediate is compressed into the edge; this is acceptable for a Boolean abstraction but should be recorded as such.

### Excluded references
- PMID 25220053 (DOI: 10.1016/j.cub.2014.08.007): Human cell lines, mTORC1/S6K1 control of glutamine metabolism via eIF4B-dependent c-Myc translation; excluded because PubMed indexes it as a retracted publication. Despite being the most direct statement of S6K1 raising Myc, it cannot support a model edge.

### Open questions for researcher judgment
- Whether the independent, non-retracted evidence base is strong enough to retain an otherwise unreferenced edge: it rests mainly on one lung cancer study with a repressor-degradation mechanism.
- Whether this edge is distinct enough from the existing MAPK1/3 -> MYC edges to be load-bearing. It is a different pathway arm (PI3K/mTOR versus MAPK), so it is non-redundant in topology, but whether it changes model behaviour should be tested.
- Whether the MYC node represents transcript or activity. This determines whether the Mxi1-mediated route is correctly represented at all.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["29507620", "27385002"], "excluded_pmids": ["25220053"], "edge": ["RPS6KB1", "stimulation", "MYC"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
