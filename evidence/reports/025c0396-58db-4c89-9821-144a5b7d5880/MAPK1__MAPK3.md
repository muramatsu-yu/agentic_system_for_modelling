## Edge: MAPK1 -> MAPK3

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK1, stimulation, MAPK3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. All 8 unique linked references were retrieved and reviewed (not a sample). No search_articles call was needed. Access was abstract/metadata-level only; no full text was read. Source: PubMed.

### Evidence summary
None of the eight linked references reports a causal, directed regulation in which ERK2 (MAPK1) activates ERK1 (MAPK3). The references that plausibly generated this record are physical-interaction datasets and co-immunoprecipitation studies in which ERK1 and ERK2 appear as co-members of the same kinase complexes or interactomes [12975377, 32707033, 33961781, 23602568] — undirected binding/complex co-membership, not a kinase-substrate or activation relationship. The remaining linked papers treat "ERK1/2" as a single pan-phospho readout downstream of MEK, which is exactly the co-detection pattern that can be mis-parsed into a paralog-to-paralog causal edge. Both paralogs are already modelled as parallel MAP2K1 substrates, so this edge would introduce an unsupported mutual dependency between them. Proposed sign for the model: none (remove edge). Directness: n.a. — no causal relation established; the available evidence is complex co-membership, and even a direct MAPK1-MAPK3 physical contact is not asserted in any retrieved abstract. Boolean role: n.a.

### Supporting evidence
- PMID 12975377 (DOI: 10.1074/jbc.M306002200): Human cell lines (HeLa), co-immunoprecipitation and overexpression; experimental. hKSR-2 co-immunoprecipitates with Ras, Raf, MEK-1 and ERK-1/2 and negatively regulates Cot-mediated MAPK/NF-kappaB signalling. ERK1 and ERK2 appear only as joint co-precipitating partners of a scaffold protein; no ERK2 -> ERK1 causality is tested. Indirect for the edge; supports a binding/complex-co-membership reading of the record.
- PMID 32707033 (DOI: 10.1016/j.molcel.2020.07.001): Human cell lines, large-scale AP-MS kinase interaction network covering >300 kinases; experimental interactome mapping. Produces undirected protein-protein interactions among kinases, including MAPK family members; by design it assigns no direction or sign of regulation. Indirect; supports a binding-record interpretation.
- PMID 33961781 (DOI: 10.1016/j.cell.2021.04.011): Human HEK293T and HCT116 cells, proteome-scale AP-MS (BioPlex 3.0); experimental interactome mapping. Yields undirected, cell-line-specific physical interactions only, with no causal direction or sign. Indirect; supports a binding-record interpretation.
- PMID 23602568 (DOI: 10.1016/j.celrep.2013.03.027): Human cell lines, AP-MS interaction proteomics of the CMGC kinase group (which contains the MAPKs); experimental. Reports kinase-protein interactions and candidate substrates as a network; the abstract does not report ERK2-dependent activation of ERK1. Indirect; supports a binding-record interpretation.

### Conflicting or context-specific evidence
- No retrieved reference asserts the opposite direction (ERK1 -> ERK2) either; the sampled literature is direction-agnostic on the paralog pair.
- The canonical architecture already encoded in the model (MAP2K1 -> MAPK1 and MAP2K1 -> MAPK3) explains ERK1/ERK2 co-activation without a paralog-to-paralog edge. Keeping the edge makes ERK1 activity conditional on ERK2 activity and artificially couples the two arms of the ERK readout.
- ERK1/ERK2 heterodimerisation and pan-phospho-ERK antibody co-detection are plausible alternative origins of this record, but none of the retrieved abstracts tests either possibility, so neither can be confirmed here.

### Excluded references
- PMID 21707490 (DOI: 10.2174/187152011797655041): off-topic — narrative review of sphingosine-1-phosphate receptors in cancer; the abstract contains no ERK1-versus-ERK2 content, and it is a review rather than primary evidence.
- PMID 23397142 (DOI: 10.1074/mcp.O112.020404): off-topic — in situ proximity-ligation survey of cross-talk protein-protein interactions in hepatocellular carcinoma centred on CRKL-FLT1; ERK appears only as a downstream signalling readout, not as an ERK2 -> ERK1 relation.
- PMID 16424009 (DOI: 10.1158/0008-5472.CAN-05-1149): off-topic for this edge — Ang2/alphavbeta1/FAK-driven glioma invasion; ERK1/2 is measured jointly as a downstream module, which is co-detection rather than paralog causality.
- PMID 19058874 (DOI: 10.1016/j.ejcb.2008.05.003): off-topic for this edge — vitamin D3/Akt/Raf/MEK/ERK differentiation of HL-60 leukaemia cells; again treats ERK1/2 as a single downstream module.

### Open questions for researcher judgment
- Whether OmniPath's consensus sign derives from a specific curated kinase-substrate claim not represented in these eight references; if so, that primary source should be inspected before the edge is kept.
- Whether ERK should be one node or two in this model; if ERK1 and ERK2 remain separate, both should depend only on MAP2K1 and any documented phosphatase/feedback inputs, not on each other.
- Full text of the AP-MS datasets was not retrieved; even if a direct MAPK1-MAPK3 physical interaction is reported there, it would be binding, not activation.

```yaml
{"verdict": "contradicted", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["12975377", "32707033", "33961781", "23602568"], "excluded_pmids": ["21707490", "23397142", "16424009", "19058874"], "edge": ["MAPK1", "stimulation", "MAPK3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
