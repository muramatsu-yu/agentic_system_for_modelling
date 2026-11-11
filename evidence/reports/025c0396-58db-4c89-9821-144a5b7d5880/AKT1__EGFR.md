## Edge: AKT1 -> EGFR

**Verdict:** insufficient evidence
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [AKT1, undefined, EGFR] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 5 references to this edge, and all 5 were retrieved. None addresses causal regulation of EGFR by AKT1, so one bounded search_articles call was made (Akt AND EGFR in the title, AND degradation/trafficking/endocytosis/feedback; 71 hits, top 6 retrieved). Access was abstract-level only; no full text was read.

### Evidence summary
The 5 linked references are protein-protein interaction resources or screens: a membrane two-hybrid method, a computational interaction predictor, a KRAS-driven interactome rewiring map, a neo-interaction screen, and a scaffold study. Where they describe signalling, it is the canonical reverse direction (EGF/EGFR -> PI3K/PDK1 -> AKT). None of the 6 search hits showed that AKT1 activity changes EGFR activity, abundance or trafficking. They describe EGFR -> AKT signalling, upstream regulators of both proteins, or correlated pathway inhibition. The OmniPath record therefore seems to reflect physical association or high-throughput interaction data plus co-mention, not a directed AKT1 -> EGFR regulation. Proposed sign for the model: none (remove edge). Directness: not established (no direct or indirect AKT1 -> EGFR mechanism shown in the reviewed abstracts).

### Supporting evidence
- None. No reviewed abstract supports a causal AKT1 -> EGFR regulation.

### Conflicting or context-specific evidence
- The reviewed abstracts support only the reverse direction (EGFR -> AKT) and EGFR–AKT co-regulation by third factors (scaffolds, ISGylation-driven EGFR recycling, ADAM17/miR-145, PRMT5). None of this is evidence for AKT1 acting on EGFR.
- One neuroblastoma preprint abstract describes EGFR and AKT as a "compensatory feedback loop" for EMT transcription factor expression. It does not show AKT changing EGFR, and it is a preprint, so it is excluded.

### Excluded references
- PMID 18662999 (DOI: 10.1128/MCB.00114-08): Human cell lines; experimental. Freud-1/Aki1 scaffold associates with EGFR after EGF and is needed for EGF-induced Akt activation. Reverse direction (EGFR -> AKT); scaffold association only.
- PMID 24658140 (DOI: 10.1038/nmeth.2895): Mammalian membrane two-hybrid (MaMTH) method paper; CRKII as an EGFR(L858R) interactor in NSCLC cells. No AKT1 -> EGFR regulation in the abstract; interaction-screen record.
- PMID 25402006 (DOI: 10.1038/nmeth.3178): FpClass computational PPI prediction. Computational prediction; no directed regulation.
- PMID 31980649 (DOI: 10.1038/s41467-019-14224-9): Colorectal cancer cells; >6000 PPIs in the EGFR network rewired by mutant KRAS. High-throughput interactome; no edge-specific causal evidence in the abstract.
- PMID 35512704 (DOI: 10.1016/j.cell.2022.04.014): BRET-based neo-PPI screen of cancer variants (example BRAF V600E–KEAP1). High-throughput binding screen; no AKT1 -> EGFR evidence in the abstract.
- PMID 39446525 (DOI: 10.1093/neuonc/noae222): Glioblastoma; glutaminolysis/alpha-KG raises PDPK1 transcription and activates PI3K/AKT/mTOR. Upstream regulation of the pathway; no AKT -> EGFR effect. [Search result]
- PMID 32170633 (DOI: 10.1007/s11060-020-03453-4): Glioblastoma; ADAM17 knockdown lowers EGFR/Akt/C/EBP-beta signalling and raises miR-145, which targets ADAM17. Describes an ADAM17/EGFR/miR-145 loop; the abstract does not isolate an AKT-dependent effect on EGFR. [Search result]
- PMID 38260418 (DOI: 10.1101/2024.01.03.574104): Neuroblastoma preprint; PRMT5 regulates EGFR transcription and AKT separately; EGFR and AKT described as a compensatory loop for EMT TFs. Preprint; no AKT -> EGFR mechanism in the abstract. [Search result]
- PMID 26447856 (DOI: 10.1002/jcb.25404): Oral squamous carcinoma; esculetin inhibits EGFR/PI3K/Akt. Pharmacological co-inhibition; off-topic. [Search result]
- PMID 31562290 (DOI: 10.18632/aging.102298): Kidney clear-cell carcinoma; TIP-B1 binds EGFR, suppresses EGFR degradation and promotes EGF-induced AKT. Reverse direction (EGFR -> AKT). [Search result]
- PMID 34556814 (DOI: 10.1038/s41388-021-02017-8): Breast cancer; ISGylation of GDI2 enhances EGFR recycling and sustains Akt signalling. Reverse direction (EGFR -> AKT). [Search result]

### Open questions for researcher judgment
- AKT-dependent effects on EGFR endocytic trafficking or degradation may have been reported elsewhere. No such study was found within the bounded search, so none is cited. A dedicated candidate review would be needed before encoding any AKT1 -> EGFR edge.
- If the edge is removed, check that EGFR -> PI3K -> AKT1 (the reverse, canonical route) is still represented by other edges in the topology.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": [], "excluded_pmids": ["18662999", "24658140", "25402006", "31980649", "35512704", "39446525", "32170633", "38260418", "26447856", "31562290", "34556814"], "edge": ["AKT1", "undefined", "EGFR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
