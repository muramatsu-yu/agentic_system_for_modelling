## Edge: MAPK3 -> GRB2

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** low

Review scope: literal OmniPath edge [MAPK3, stimulation, GRB2] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links no references to this edge. One bounded search_articles call was made: Grb2[Title] AND ERK1/MAPK3/ERK-1/p44 MAPK[Title/Abstract] or "MAP kinase"[Title] AND phosphorylation/phosphorylates/feedback/regulates[Title]. It returned 4 hits, all retrieved as metadata. One reference linked to the sibling edge SOS1 -> GRB2 (8816480) is also cited because it addresses MAP kinase feedback on the GRB2-SOS1 complex. No related-article lookup was made. Access was abstract-level only.

### Evidence summary
With no linked references, the edge has no database-provided literature support. The search found only papers in which GRB2-containing complexes act upstream of ERK1/2. c-ABL phosphorylation of GRB2 Tyr209 down-modulates ERK1/2 activation downstream of VEGFR-2, and a constitutive GRB2-SOS complex couples Src/Shc to MAP kinase activation. Both are the reverse direction (GRB2 -> ERK). No reviewed abstract shows ERK1 (MAPK3) phosphorylating, activating or otherwise regulating GRB2. The documented MAP kinase feedback on this module targets SOS1: MAP kinase phosphorylation of hSos1 reduces GRB2-SOS1 binding, which is inhibitory and acts via SOS1. The database "stimulation" is unsupported. Proposed sign for the model: none (remove edge); ERK feedback on the adaptor module is represented by MAPK3 -| SOS1 (reviewed separately). Directness: not established. Boolean role: n.a.

### Supporting evidence
These references support the verdict (reverse direction / ERK acts on SOS1, not GRB2), not a MAPK3 -> GRB2 edge.
- PMID 22327338 (DOI: 10.1007/s10456-012-9252-6): Primary human umbilical vein endothelial cells, VEGF-A stimulation; experimental (STI571, dominant-negative c-ABL, GRB2 Y209 mutant). c-ABL phosphorylation of GRB2 Tyr209 down-modulated ERK1/2 and JNK activation. Reverse direction (GRB2 state -> ERK1/2); no ERK effect on GRB2. Abstract only. [Search result]
- PMID 9096689 (DOI: 10.1038/sj.leu.2400605): Human U937 leukaemia cells, inducible antisense src; experimental. c-Src phosphorylates Shc, which binds a constitutive Grb2-Sos complex, coupled to MAP kinase activation. Reverse direction (GRB2 complex -> MAPK). Abstract only. [Search result]
- PMID 8816480 (DOI: 10.1128/MCB.16.10.5674): COS cells, hSos1 site mutants; experimental. MAP kinase phosphorylates hSos1 C-terminal sites, which reduces Grb2 binding affinity. MAP kinase feedback acts on SOS1 and is negative for the GRB2-SOS1 complex; MAPK isoform not specified. Abstract only. [Linked to sibling edge SOS1 -> GRB2]

### Conflicting or context-specific evidence
- No reviewed abstract supports MAPK3 activating GRB2. The only MAP kinase effect on the module [8816480] is inhibitory and is exerted on SOS1, which argues against a positive MAPK3 -> GRB2 edge.
- Context: endothelial, leukaemia and COS cells; no NSCLC or ALK-fusion data.

### Excluded references
- PMID 17202467 (DOI: 10.1523/JNEUROSCI.3825-06.2007): DISC1 recruits Grb2 to axon tips for NT-3-induced ERK1/2 activation in rat hippocampal neurons. Neuronal; reverse direction at most; does not address ERK1 acting on GRB2. [Search result]
- PMID 9009167 (DOI: 10.1002/(sici)1097-0215(19970117)70:2<248::aid-ijc17>3.0.co;2-e): Taxol induces Shc-Grb2 association and Raf-1/ERK activation in RAW 264.7 cells. Correlative co-mention. [Search result]

### Open questions for researcher judgment
- If retained, MAPK3 -> GRB2 (stimulation) would close a positive RAS-MAPK loop that opposes the documented negative ERK -> SOS1 feedback and could latch the cascade ON after ALK TKI treatment. There is no literature basis for it in the reviewed material.
- The edge has no database references, and only one bounded search was allowed. Confidence that no such regulation exists is therefore low rather than medium, although no positive evidence was found.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "low", "supporting_pmids": ["22327338", "9096689", "8816480"], "excluded_pmids": ["17202467", "9009167"], "edge": ["MAPK3", "stimulation", "GRB2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
