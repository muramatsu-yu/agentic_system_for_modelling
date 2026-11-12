## Edge: MYC -> MAPK1

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [MYC, inhibition, MAPK1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. All 4 unique linked references were retrieved and reviewed. No search_articles call was needed. Access was abstract/metadata-level only; no full text was read. Note that 15210690 and 17093053 are each linked to more than one edge in this cluster. Source: PubMed.

### Evidence summary
The linked references do not show c-Myc regulating ERK2; they show the opposite relation. One study demonstrates that MAP kinase binds the N-terminal activation domain of c-Myc in a substrate-docking interaction [7957875], and another shows ERK1/2 (with PKCalpha) phosphorylating c-Myc at Thr58/Ser62 in human lung cancer cells [15210690]. Both are MAPK1 -> MYC events (kinase acting on substrate) — the reverse of the stated edge — and the first is explicitly a binding observation. The remaining references are a genome-wide Myc ChIP-PET survey whose abstract names no target gene list [17093053] and an unrelated MKK7/JNK cloning paper [9207092]. There is no evidence of causal inhibition of MAPK1 by MYC in the stated direction, and the canonical MAPK1 -> MYC edge is already in the model. Proposed sign for the model: none (remove edge). Directness: n.a. — no causal MYC -> MAPK1 relation is established; the underlying record reflects a MAPK1-MYC physical/kinase-substrate interaction read in the wrong orientation. Boolean role: n.a.

### Supporting evidence
- PMID 7957875 (DOI: 10.1016/0014-5793(94)01052-8): In vitro biochemistry with recombinant mammalian proteins; experimental binding study. MAP kinase binds c-Myc residues 1-100; binding is independent of MAP kinase activation state and is disrupted by ATP, consistent with substrate docking. Direct evidence for a binding/kinase-substrate relation with MAPK as the enzyme and MYC as the substrate, i.e. the reverse of the stated direction.
- PMID 15210690 (DOI: 10.1074/jbc.M404056200): Human lung cancer cell lines stimulated with the tobacco carcinogen NNK; biochemistry with pharmacological inhibition (PD98059, staurosporine) and RNA interference; experimental. ERK1/2 and PKCalpha phosphorylate c-Myc at Thr58/Ser62 (and Bcl2 at Ser70), and c-Myc depletion blocks NNK-induced proliferation. Places ERK upstream of c-Myc — direct evidence for the reverse direction; no effect of MYC on ERK activity is reported.

### Conflicting or context-specific evidence
- No retrieved reference reports MYC-dependent transcriptional repression of MAPK1, nor a MYC-driven phosphatase that would lower ERK2 activity indirectly; that possibility is untested here rather than refuted.
- Any such indirect route would require transcription of an intermediate and would not justify a direct inhibitory edge from MYC to MAPK1 in a signalling-layer Boolean model.
- Retaining the edge alongside the existing MAPK1 -> MYC edge would create a two-node negative loop driven entirely by a mis-oriented record, with real dynamic consequences for the ERK/MYC arm (damping or oscillation of the proliferation readout).

### Excluded references
- PMID 17093053 (DOI: 10.1073/pnas.0604129103): abstract insufficient — genome-wide c-Myc ChIP-PET with expression profiling in a human B-lymphoid tumour model identifies >4,000 occupied loci and 668 regulated targets, but the abstract names no individual targets; MAPK1 is neither named nor sign-assigned, and promoter occupancy alone would not establish repression. Non-epithelial, non-NSCLC context.
- PMID 9207092 (DOI: 10.1073/pnas.94.14.7337): off-topic — molecular cloning of MKK7 as a JNK activator; the abstract states MKK7 does not activate the ERK group, and c-Myc is not studied.

### Open questions for researcher judgment
- Whether the OmniPath consensus "inhibition" sign arose from automated orientation of the MAPK1-MYC kinase-substrate/binding record; the primary curated source should be inspected before the edge is retained in any form.
- Whether any MYC target gene within model scope (for example a DUSP-family phosphatase) would justify an explicitly indirect MYC-to-ERK negative feedback; that would be a new candidate edge needing its own report, not a rescue of this one.

```yaml
{"verdict": "contradicted", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["7957875", "15210690"], "excluded_pmids": ["17093053", "9207092"], "edge": ["MYC", "inhibition", "MAPK1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
