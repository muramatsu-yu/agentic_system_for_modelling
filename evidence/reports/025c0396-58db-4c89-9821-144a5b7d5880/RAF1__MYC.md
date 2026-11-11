## Edge: RAF1 -> MYC

**Verdict:** insufficient evidence
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [RAF1, undefined, MYC] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 1 reference, which was retrieved. It reports binding only, so one bounded search_articles call was made (Raf/c-Raf/Raf-1/RAF1 AND Myc/c-Myc in the title; 72 hits, top 6 retrieved, one of which was the linked reference). Access was abstract-level only.

### Evidence summary
The linked reference shows that c-Raf binds the N-terminal 50 amino acids of c-Myc in vitro, and that native c-Myc/Raf complexes can be co-precipitated from cell lysates. A kinase activity bound to the same Myc region phosphorylated Myc mainly on Thr8 in vitro, but the abstract does not identify that kinase as Raf. The authors suggest only that the physical interaction may underlie the known functional cooperation. So the OmniPath record reflects physical binding. Neither the linked reference nor the search hits show a direct causal effect of RAF1 on MYC activity, stability or expression. The search hits are co-amplification and co-expression reports, two reviews (one speculating that Raf might phosphorylate Myc), and a correlative pharmacology paper. RAF1 may regulate MYC indirectly through MEK/ERK, but that route was not reviewed here and is not established by these abstracts. Proposed sign for the model: none (remove edge). Directness: binding only (direct physical interaction); no direct causal regulation established; any functional effect would be indirect, plausibly via MAP2K1/2 -> MAPK1/3 (not reviewed here).

### Supporting evidence
- PMID 9315742 (DOI: 10.1016/s0014-5793(97)00992-7): Human cell lines (including HL-60 and T cells); biochemical (GST pull-down, co-immunoprecipitation, in vitro kinase assay). c-Raf binds the c-Myc N-terminal domain, and the complex is present in cell lysates. A Myc-N-terminus-bound kinase phosphorylates Thr8, but it is not identified as Raf. Physical binding only; no sign. Abstract only.

### Conflicting or context-specific evidence
- None found. The record is binding; no study tested a functional RAF1 -> MYC effect.

### Excluded references
- PMID 2496060 (DOI: 10.1111/j.1349-7006.1989.tb02236.x): Human osteosarcoma; c-myc and c-raf-1 co-amplification. Co-occurrence only; no mechanism. [Search result]
- PMID 28466200 (DOI: 10.1007/82_2017_4): Review of MYC and RAF as cancer drivers that are "functionally linked". Review; the abstract gives no specific direct RAF1 -> MYC mechanism. [Search result]
- PMID 2278633 (DOI: 10.1002/mc.2940030610): Rat pancreas regeneration and azaserine tumours; co-expression of c-myc, c-raf-1 and c-Ki-ras mRNA. Co-expression only. [Search result]
- PMID 3332021 (DOI: none): Symposium review; raf and myc cooperate in transformation; authors speculate raf might activate Myc by phosphorylation. Speculative; review. [Search result]
- PMID 38611876 (DOI: 10.3390/molecules29071597): HEL leukaemia cells; a dianilinopyrimidine lowers p-C-Raf, p-MEK, p-ERK, p-STAT3 and c-Myc. Correlative pharmacology; does not isolate RAF1 -> MYC. [Search result]

### Open questions for researcher judgment
- If the model needs ERK-driven MYC regulation for the proliferation readout, a MAPK1/MAPK3 -> MYC edge would need its own review (for example ERK phosphorylation of MYC Ser62 and protein stabilization). It was not covered by this bounded review.
- Removing RAF1 -> MYC should not disconnect MYC from MAPK signalling if a MAPK -> MYC or ERK-dependent transcriptional route already exists in the topology. Check this first.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["9315742"], "excluded_pmids": ["2496060", "28466200", "2278633", "3332021", "38611876"], "edge": ["RAF1", "undefined", "MYC"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
