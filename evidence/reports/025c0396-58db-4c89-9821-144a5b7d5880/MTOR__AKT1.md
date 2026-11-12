## Edge: MTOR -> AKT1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: literal OmniPath edge [MTOR, stimulation, AKT1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 73 unique references to this edge. This review covers a sample of 10 of those 73 (curated sources first), as supplied by the orchestrator. All 10 were retrieved. No search_articles call was made because the linked references resolved direction and sign. Access was abstract-level only; no full text was read.

### Evidence summary
The supporting abstracts concern mTOR in complex 2 (rictor-mTOR, mTORC2), not mTORC1. Rictor-mTOR directly phosphorylates AKT on the hydrophobic-motif site Ser473 and makes PDK1 phosphorylation of Thr308 easier [15718470]. mTORC2 also phosphorylates the AKT extreme C-terminus (S477/T479), which supports or compensates for S473 phosphorylation and promotes full activation [24670654]. Kinase-inactive mTOR reduced AKT activity in cells [14679009]. The direction (mTOR -> AKT1) and the positive sign are supported. Several linked references describe the reverse direction (AKT phosphorylating mTOR at Ser2448/Thr2446; [10910062], [14970221]) or binding/interactome data only. Proposed sign for the model: activation, on the understanding that it represents mTORC2. Directness: direct (mTORC2 phosphorylation of AKT1 Ser473 and S477/T479). Boolean role: amplifying/permissive, not sufficient. The abstracts state that AKT activation also requires PDK1 phosphorylation of Thr308, and PI3K-dependent membrane recruitment is a prerequisite. mTORC2 therefore adds to PI3K/PDK1 input rather than activating AKT1 on its own.

### Supporting evidence
- PMID 15718470 (DOI: 10.1126/science.1106148): Drosophila and human cell lines (including cancer lines), RNAi plus in vitro kinase assay; experimental. TOR and rictor were required for AKT Ser473 phosphorylation, and reducing rictor or mTOR lowered an AKT effector. Rictor-mTOR phosphorylated AKT Ser473 directly in vitro and facilitated PDK1-mediated Thr308 phosphorylation. Direct; activation; the abstract notes AKT activation needs both PDK1 (Thr308) and Ser473 phosphorylation, so mTORC2 is permissive/amplifying.
- PMID 24670654 (DOI: 10.1038/nature13079): Human and mouse cells, mouse olfactory bulb and embryonic stem cells; experimental. mTORC2 (or Cdk2/cyclin A, depending on conditions) phosphorylated AKT S477/T479, which promoted AKT activation by facilitating or compensating for S473 phosphorylation. Direct; activation.
- PMID 14679009 (DOI: none): Mammalian cell lines; experimental with rapamycin and kinase-inactive mTOR. Kinase-inactive mTOR enhanced the inhibitory effect of rapamycin on AKT kinase activity; AKT activity was identified as an mTOR-modulated function. Supports a positive mTOR -> AKT effect in cells; the abstract does not separate the complexes.

### Conflicting or context-specific evidence
- Complex conflation: the MTOR node merges mTORC1 and mTORC2. The positive effect on AKT1 is mTORC2-specific. mTORC1, through S6K1, restrains AKT signalling (S6K1 phosphorylation of IRS-1 and of rictor Thr1135; see the RPS6KB1 -> PIK3CA and RPS6KB1 -| MTOR reports). If MTOR in this model mainly represents mTORC1 (AKT1 -> MTOR -> RPS6KB1), the MTOR -> AKT1 activation edge mixes two opposing biological outputs into one node.
- Positive 2-cycle: AKT1 -> MTOR also exists. The reverse-direction references in this sample ([10910062], [14970221]) describe AKT phosphorylating mTOR at Ser2448/Thr2446, and one [10910062] places these sites in a repressor domain, so even that direction is not a simple activation. If both edges are OR-combined into the AKT1 and MTOR rules, the loop can latch ON independently of PI3K or ALK input, which would mask ALK TKI effects. Making MTOR -> AKT1 conditional (e.g., AKT1 requires PIK3CA AND (MTOR OR ...)) matches the permissive role described in [15718470].
- None of the studies is in NSCLC or ALK-fusion cells; the mechanism is generic.

### Excluded references
- PMID 10910062 (DOI: none): Mouse myeloid progenitors and HEK cells; AKT phosphorylates mTOR (Thr2446/Ser2448). Reverse direction (AKT1 -> MTOR); not evidence for MTOR -> AKT1.
- PMID 14970221 (DOI: 10.1074/jbc.C300534200): CHO-IR cells and mouse myotubes; PKB and AMPK phosphorylation of mTOR Ser2448/Thr2446. Reverse direction; not evidence for this edge.
- PMID 11438723 (DOI: 10.1073/pnas.131216098): Protein-fragment complementation mapping of the translation-initiation network. The abstract does not describe an mTOR -> AKT effect; binding/network data only.
- PMID 25241761 (DOI: 10.1021/pr5002737): In situ proximity ligation PPI survey in HeLa cells. Binding only; no direction or sign.
- PMID 35512704 (DOI: 10.1016/j.cell.2022.04.014): High-throughput mutation-directed neo-PPI screen. Binding only; no direction or sign.
- PMID 19844585 (DOI: 10.1371/journal.pone.0007523): NIH/3T3 redox study of Akt1 mitochondrial cycling. Mentions mTORC2 phosphorylation of Ser473 only as background; does not test it. Abstract insufficient for this edge.
- PMID 20489726 (DOI: 10.1038/cdd.2010.63): Triciribine mechanism. mTOR phosphorylation of AKT S473 appears only as an in vitro assay condition; the edge is not tested. Abstract insufficient.
- PMID 21157483 (DOI: 10.1038/nrm3025): Review of mTOR signalling (mTORC1/mTORC2 regulate S6K and Akt). Background only, consistent with the mTORC2 -> AKT mechanism; not used as primary evidence.

### Open questions for researcher judgment
- Whether MTOR in this model should stand for mTORC1, mTORC2 or both. The supported positive effect on AKT1 is mTORC2-specific; the downstream MTOR -> RPS6KB1 edge is mTORC1-specific.
- How to encode the permissive role in the AKT1 rule so that the AKT1 <-> MTOR positive cycle does not latch ON after ALK TKI.
- The remaining 63 OmniPath-linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["15718470", "24670654", "14679009"], "excluded_pmids": ["10910062", "14970221", "11438723", "25241761", "35512704", "19844585", "20489726", "21157483"], "edge": ["MTOR", "stimulation", "AKT1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
