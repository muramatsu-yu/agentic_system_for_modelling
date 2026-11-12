## Edge: AKT1 -> MAPK1

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** low

Review scope: literal OmniPath edge [AKT1, stimulation, MAPK1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links one reference [20693286], which was retrieved. No search_articles call was made: the single reference addressed direction and sign directly, and the conflicting AKT -| RAF crosstalk is already reviewed in this session (AKT1__RAF1.md). Access was abstract-level only; no full text was read.

### Evidence summary
The one linked study supports AKT1 -> ERK2 activation in a specific context. In human neutrophil-like HL-60 cells stimulated with the formyl peptide fMLP (a GPCR agonist), the AKT inhibitor AKTib1/2 almost completely prevented ERK1/2 activation. In cell-free systems AKT1 phosphorylated ERK2 as a substrate (Km about 1 uM) and stimulated phospholipase D through ERK. AKT1 or AKT2 antisense depletion partly reduced fMLP-induced ERK activation. Within that system this is direct and positive. However, it is a single study in a myeloid GPCR context, not growth-factor/RTK signalling in epithelial cells. In RTK-driven epithelial cancer cells the abstracts reviewed for this session's AKT1 -> RAF1 edge describe AKT restraining the RAF-MEK-ERK pathway (RAF1 Ser259 phosphorylation), the opposite net effect on ERK. The abstracts available here do not show which sign dominates in EML4-ALK NSCLC. Proposed sign for the model: none (remove edge). The only support is a myeloid GPCR study; ERK activation in the model already runs through RAF/MEK; and an AKT1 -> MAPK1 OR-input would make ERK2 partly independent of the RAS-RAF-MEK axis, blunting MEK/ALK-inhibitor responses. Directness: direct in the cited study (AKT1 phosphorylates ERK2 in vitro). Boolean role: amplifying/permissive at most; the study shows AKT is needed for fMLP-induced ERK activation in HL-60 cells, not that it suffices.

### Supporting evidence
- PMID 20693286 (DOI: 10.1074/jbc.M110.171058): Human HL-60 cells differentiated to neutrophil-like cells, fMLP stimulation; experimental (AKT inhibitor AKTib1/2, antisense AKT1/AKT2, co-immunoprecipitation, cell-free kinase assays). AKT inhibition prevented fMLP-induced ERK1/2 and PLD activation (but not p38). Phospho-AKT, ERK and PLD2 formed an fMLP-induced complex, and AKT1 phosphorylated ERK2 as a substrate in vitro. Direct; activation; myeloid GPCR context.

### Conflicting or context-specific evidence
- Context: the only evidence comes from a myeloid, GPCR (formyl-peptide receptor) setting. No reviewed abstract shows AKT1 activating ERK2 in epithelial or RTK-driven cancer cells.
- Opposing crosstalk: this session's AKT1 -> RAF1 report (evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/AKT1__RAF1.md) supports AKT inhibiting RAF1 via Ser259 phosphorylation in growth-factor-stimulated cells, which lowers ERK output. AKT1 -| RAF1 and AKT1 -| BRAF are already in the network. Adding AKT1 -> MAPK1 gives AKT1 opposite-sign paths onto ERK2 (incoherent feedforward). Only one of them, the RAF inhibition, has epithelial-context support in the reviewed literature.
- Whether AKT1 phosphorylation of ERK2 in vitro reflects physiologically meaningful ERK2 activation in vivo, independent of MEK, is not resolved by the abstract.

### Excluded references
- None. The single linked reference was retrieved and used.

### Open questions for researcher judgment
- Remove the edge (preferred on context grounds), or keep it with a low-confidence, database-default tag. If kept, it should not be OR-sufficient for MAPK1 activation.
- No search was made for AKT -> ERK activation in epithelial or NSCLC cells; a targeted re-review would be needed if the researcher wants to keep the edge as literature-derived.

```yaml
{"verdict": "context-dependent", "interaction_type": "activation", "confidence": "low", "supporting_pmids": ["20693286"], "excluded_pmids": [], "edge": ["AKT1", "stimulation", "MAPK1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
