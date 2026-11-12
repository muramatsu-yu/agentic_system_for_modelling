## Edge: MAPK1 -> GRB2

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK1, stimulation, GRB2] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 1 unique reference to this edge (8994038). It was retrieved and reviewed. It addressed only the reverse direction, so one bounded search_articles call was made: Grb2[Title] AND ERK2/MAPK1/ERK-2/p42 MAPK[Title/Abstract] AND phosphorylation/phosphorylates/feedback[Title]. It returned 3 hits, all retrieved as metadata. One reference linked to the sibling edge SOS1 -> GRB2 (8816480) is also cited because it addresses ERK feedback on the GRB2-SOS1 complex. Access was abstract-level only.

### Evidence summary
The single linked reference places GRB2 upstream of MAPK: Grb2, Sos, Ras, Raf and MEK mediate PI3K-gamma-dependent MAPK activation downstream of G protein-coupled receptors. That is the reverse of this edge. The search found only further reverse-direction or co-mention papers, in which Grb2-containing complexes promote ERK2 activation. No reviewed abstract shows ERK2 (MAPK1) phosphorylating, activating or otherwise regulating GRB2. The nearest documented ERK feedback onto this module targets SOS1, not GRB2. MAP kinase phosphorylates hSos1 C-terminal sites, and this lowers GRB2-SOS1 binding affinity, a negative effect on the complex mediated through SOS1. The database "stimulation" is therefore unsupported. It most likely reflects pathway co-membership or the reverse GRB2 -> ... -> MAPK1 relation. Proposed sign for the model: none (remove edge); ERK feedback on the adaptor module is represented by MAPK1 -| SOS1 (reviewed separately). Directness: not established; the only reviewed ERK-to-module mechanism is via SOS1 phosphorylation and is inhibitory. Boolean role: n.a.

### Supporting evidence
These references support the verdict (reverse direction / ERK acts on SOS1, not GRB2), not a MAPK1 -> GRB2 edge.
- PMID 8994038 (DOI: 10.1126/science.275.5298.394): COS-7 cells, PI3K-gamma overexpression, muscarinic m2 receptor; experimental. G-beta-gamma/PI3K-gamma signalling to MAPK needed a tyrosine kinase, Shc, Grb2, Sos, Ras and Raf. Reverse direction (GRB2 upstream of MAPK1). Abstract only.
- PMID 9566877 (DOI: 10.1128/MCB.18.5.2571): NIH 3T3 fibroblasts and 293T cells, fibronectin/integrin stimulation; experimental. Several Grb2-mediated interactions (with FAK pY925 and Shc) act as parallel pathways to ERK2 activation, which an SH3-inactivated Grb2 mutant inhibited. Reverse direction (GRB2 -> ERK2). Abstract only. [Search result]
- PMID 8816480 (DOI: 10.1128/MCB.16.10.5674): COS cells, hSos1 site mutants; experimental. MAP kinase phosphorylates hSos1 at C-terminal sites, and alanine replacement increased Grb2 binding affinity. ERK feedback acts on SOS1 and reduces GRB2-SOS1 association (negative, via SOS1); MAPK isoform not specified. Abstract only. [Linked to sibling edge SOS1 -> GRB2]

### Conflicting or context-specific evidence
- No reviewed abstract supports MAPK1 activating GRB2. The only ERK effect on the GRB2-SOS1 module [8816480] is inhibitory and is exerted on SOS1. If anything, it argues against a positive MAPK1 -> GRB2 edge.
- Context: COS-7, NIH 3T3 and 293T cells; no NSCLC or ALK-fusion data.

### Excluded references
- PMID 9720763 (DOI: 10.1016/s0898-6568(97)00139-3): Syk-dependent phosphorylation of the Grb2/PI3K-binding p36/38 in T cells. Off-topic; does not address ERK2 acting on GRB2. [Search result]
- PMID 9009167 (DOI: 10.1002/(sici)1097-0215(19970117)70:2<248::aid-ijc17>3.0.co;2-e): Taxol induces Shc phosphorylation, Shc-Grb2 association and Raf-1/ERK activation in RAW 264.7 cells. Correlative co-mention; reverse direction at most. [Search result]

### Open questions for researcher judgment
- If retained, MAPK1 -> GRB2 (stimulation) would close a positive loop (GRB2 -> SOS1 -> RAS -> RAF -> MEK -> MAPK1 -> GRB2). That loop would oppose the documented negative ERK feedback onto SOS1 and could latch the cascade ON after ALK TKI treatment or ligand withdrawal. The reviewed evidence does not support this loop.
- The single linked reference and the bounded search may have missed rare reports of ERK-dependent GRB2 regulation. None were found.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["8994038", "9566877", "8816480"], "excluded_pmids": ["9720763", "9009167"], "edge": ["MAPK1", "stimulation", "GRB2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
