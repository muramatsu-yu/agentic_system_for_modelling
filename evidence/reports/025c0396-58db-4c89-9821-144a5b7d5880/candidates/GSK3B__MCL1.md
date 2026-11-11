## Edge: GSK3B -> MCL1

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** high

Candidate-node review (shortlist B, candidate GSK3B). Literal queued edge: [GSK3B, inhibition, MCL1]. Source: PubMed metadata/abstracts only.

### Evidence summary
GSK3B phosphorylates MCL-1 at a conserved motif centred on S159, which targets MCL-1 for ubiquitination (by beta-TrCP or FBW7) and proteasomal degradation. The sign is inhibition, matching the queued label. The edge has been shown in an ALK-fusion cancer: ALK inhibition in ALCL caused MCL-1 degradation that GSK3B inhibition reversed. It has also been shown in NSCLC under EGFR/ALK-targeted therapy, where ERK and GSK3B jointly phosphorylate MCL-1 S159 to enable FBW7-mediated degradation. MCL-1 is a recognised determinant of ALK-TKI apoptosis in NSCLC.

### Supporting evidence
- PMID 16543145 (DOI: 10.1016/j.molcel.2006.02.009): IL-3-dependent mouse/human hematopoietic cell lines; experimental. GSK-3 phosphorylated MCL-1 at S159, increasing ubiquitination and degradation. An S159A mutant was stabilised and gave more protection from apoptosis. Direct; sign = inhibition. Generic context.
- PMID 17387146 (DOI: 10.1128/MCB.00620-06): Human cancer cell lines and mouse models; experimental. GSK-3B bound and phosphorylated Mcl-1 (motif 155-163), which recruited beta-TrCP for ubiquitination and degradation. A non-phosphorylatable Mcl-1 blocked GSK-3B-induced apoptosis and increased chemoresistance. Direct; sign = inhibition.
- PMID 22179823 (DOI: 10.1038/onc.2011.542): Human NPM-ALK+ ALCL cell lines; experimental. ALK inhibition (which lowers pS9, i.e. reactivates GSK3B) caused proteasomal Mcl-1 degradation, and GSK3B inhibition restored Mcl-1. GSK3B knockdown made cells resistant to ALK inhibition. Direct functional evidence in an ALK-fusion cancer (lymphoma, not NSCLC).
- PMID 28522751 (DOI: 10.1158/0008-5472.CAN-16-3470): Human NSCLC cell lines, xenografts and EGFR-TKI-resistant patient specimens; experimental. ERK and GSK3B together phosphorylated MCL-1 Ser159, which led to nuclear FBW7 binding and degradation. Losing FBW7 stabilised MCL-1 and caused resistance to EGFR and ALK inhibitors. Direct; NSCLC and targeted-therapy context. The abstract does not say which ALK-positive models were used.

### Conflicting or context-specific evidence
- PMID 40113795 (DOI: 10.1038/s41419-025-07513-3): Reviewed, not counted as support. In ALK-rearranged NSCLC cell lines and patient-derived cells, ALK-TKIs rapidly lowered NOXA, leaving cells dependent on MCL-1 (sometimes also on BCL-xL). This confirms MCL-1 matters for the ALK-TKI response, but the mechanism described (NOXA loss) is not GSK3B.
- PMID 31900393 (DOI: 10.1038/s41467-019-13771-5): Reviewed, not counted as support. In alectinib-treated ALK-rearranged lung cancer cells, YAP1 kept Mcl-1 and Bcl-xL expressed, which is a transcriptional route to MCL-1 unrelated to GSK3B.
- PMID 35301419 (DOI: 10.1038/s41698-022-00260-0): Reviewed, not counted as support. In lorlatinib-persister ALK-NSCLC cells GSK3 inhibition is anti-survival, which does not fit a simple GSK3B -> MCL-1 degradation logic in that state.
- MCL-1 is also degraded by other kinases, for example CDK1-cyclin B1 during mitotic arrest (see the excluded 20526282 below), so GSK3B is not its only negative regulator.

### Excluded references
- PMID 20526282 (DOI: 10.1038/emboj.2010.112): Off-topic for this edge. Mcl-1 degradation in mitotic arrest is driven by CDK1-cyclin B1 phosphorylation (Thr92) and APC/C-Cdc20, not GSK3B.

### Open questions for researcher judgment
- In ALK-positive NSCLC monotherapy, how much of the TKI-induced drop in MCL-1 is GSK3B-dependent and how much comes from NOXA or YAP1 changes? The abstracts reviewed cannot separate these.
- Should the model include ERK as a co-input to MCL-1 degradation, as 28522751 suggests? That would sit outside this candidate edge.

```yaml
{"verdict":"supported","interaction_type":"inhibition","confidence":"high","supporting_pmids":["16543145","17387146","22179823","28522751"],"excluded_pmids":["20526282"],"edge":["GSK3B","inhibition","MCL1"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
