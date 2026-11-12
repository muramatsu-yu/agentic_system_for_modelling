## Edge: STAT3 -> HSP90AA1

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

Review scope: literal OmniPath edge [STAT3, stimulation, HSP90AA1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 4 unique references, and all 4 were retrieved. They described HSP90 acting on STAT3 or STAT3-HSP90 binding, so one search_articles call was made: STAT3 AND hsp90/HSP90AA1/HSP90A in title, with promoter/transcription/expression. It returned 29 hits; the first 10 were screened by metadata. Access was abstract-level only; no full text was read. Model note: HSP90AA1 stands for chaperone availability for clients (HSP90AA1 -> AKT1, EGFR, ERBB2, RAF1, EML4 already exist).

### Evidence summary
The linked references describe HSP90 as upstream of STAT3. HSP90 binds STAT3 through its N-terminal region and is needed for IL-6-induced STAT3 activation and STAT3 protein stability; HSP90 inhibitors suppress STAT3 signalling. That is HSP90 -> STAT3, the reverse of the database direction, plus binding. The search found limited evidence in the stated direction. In mutant-p53 glioblastoma and pancreatic cancer cells, STAT3 inhibition lowered HSP90 protein levels [32754441]. In fish cells, IL6-STAT3 signalling raised HSP90 expression [37099596]. Neither abstract shows direct STAT3 binding to the HSP90AA1 promoter, names the isoform (HSP90AA1 vs HSP90AB1), or shows the effect in epithelial RTK-driven cancer cells. Proposed sign for the model: none (remove edge). Directness: n.a. for the database record (reverse direction/binding); the forward-direction observations are of undetermined directness and isoform. Boolean role: n.a. No abstract shows that STAT3-driven changes make HSP90 limiting for its clients. With HSP90AA1 -> clients -> STAT3 paths present, the edge would close unsupported positive loops.

### Supporting evidence
- PMID 12559950 (DOI: 10.1016/s0006-291x(02)02941-8): Human Hep3B hepatoma and HEK293T cells, IL-6 stimulation; experimental (geldanamycin, HSP90 overexpression, binding assays). HSP90 inhibition suppressed IL-6-induced STAT3 activation and gene expression, which HSP90 overexpression reversed. HSP90 bound STAT3 directly. HSP90 -> STAT3 (reverse direction); binding.
- PMID 34987637 (DOI: 10.7150/thno.63788): Human NSCLC cell lines, resistant sublines, patient-derived xenografts; experimental. N-terminal HSP90 inhibitors induced compensatory Akt/ERK-mediated STAT3 activation. A C-terminal HSP90 inhibitor disrupted HSP90-STAT3 interaction and degraded STAT3. HSP90 -> STAT3 (reverse direction) in lung cancer; no STAT3 -> HSP90 effect reported.
- PMID 32754441 (DOI: 10.3389/fonc.2020.01102): Human glioblastoma and pancreatic cancer cells carrying mutant p53; experimental (pharmacological and genetic STAT3 inhibition). Inhibiting STAT3 lowered mutant p53 by down-regulating HSP90 (isoform not stated in the abstract) and mevalonate-pathway components. Forward direction (STAT3 -> HSP90 level), positive sign, in a mutant-p53 context. Mechanism (transcriptional or not) not given in the abstract.
- PMID 37099596 (DOI: 10.1371/journal.ppat.1011320): Grass carp (fish) cells and reovirus infection, temperature-dependent; experimental. Temperature-dependent IL6-STAT3 activation increased HSP90 expression, which the virus exploited for entry. Forward direction, positive sign, but in a non-mammalian ectotherm infection context.

### Conflicting or context-specific evidence
- The dominant, best-characterised relationship is HSP90 -> STAT3 (chaperone-client), not STAT3 -> HSP90 [12559950, 34987637].
- Forward-direction evidence is context-restricted (mutant-p53 tumour cells; fish cells), does not resolve the isoform, and does not show direct transcriptional control of HSP90AA1. Whether it applies to EML4-ALK NSCLC cells is not addressed.
- In the model, STAT3 -> HSP90AA1 -> {AKT1, EGFR, ERBB2, RAF1, EML4} -> ... -> STAT3 would form positive loops. The abstracts give no evidence that HSP90 availability is limiting enough to justify them.

### Excluded references
- PMID 16189514 (DOI: 10.1038/nature04209): Yeast two-hybrid human interactome map. Binding only.
- PMID 18266962 (DOI: 10.1111/j.1582-4934.2008.00273.x): Review of heat shock proteins in apoptosis regulation. Off-topic for STAT3 -> HSP90.
- PMID 24735367 (DOI: 10.2174/0929867321666140414100831): Review: IL-6/JAK/STAT3 activation and HSP90-inhibitor sensitivity in myeloma. Review; describes HSP90 supporting STAT3 pathway proteins; background only.
- PMID 35504805 (DOI: 10.1016/j.dld.2022.04.009): HCC; core-fucosylated Hsp90 in a FUT8/MUC1/STAT3 loop. STAT3 regulated FUT8 and MUC1 transcription, not HSP90 expression; off-topic.
- PMID 30703411 (DOI: 10.1016/j.canlet.2019.01.029): Triple-negative breast cancer; a C-terminal HSP90 inhibitor suppressed STAT3. HSP90 -> STAT3 direction; not used.
- PMID 27205876 (DOI: 10.1111/bph.13520): HEK293/SH-SY5Y and rat; HSP90 required for leptin-induced JAK2/STAT3 activation. HSP90 -> STAT3 direction; not used.
- PMID 18347418 (DOI: 10.4161/cbt.7.1.5458): Review of HIF-1alpha and STAT3 as HSP90 clients. Background only.
- PMID 28739485 (DOI: 10.1016/j.cellsig.2017.07.014): HEK and primary lung adenocarcinoma cells; HSP90 is upstream of ACK1-dependent STAT1/STAT3 phosphorylation. HSP90 -> STAT3 direction; not used.

### Open questions for researcher judgment
- Whether to treat HSP90AA1 as a constant permissive input (no incoming regulation) rather than a dynamically regulated node. The reviewed abstracts do not justify dynamic STAT3 control of chaperone availability in ALK-positive NSCLC.
- Older literature on IL-6/STAT3 control of HSP90 promoters (possibly the HSP90AB1 isoform) was not surfaced by the bounded search and was not reviewed.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["12559950", "34987637", "32754441", "37099596"], "excluded_pmids": ["16189514", "18266962", "24735367", "35504805", "30703411", "27205876", "18347418", "28739485"], "edge": ["STAT3", "stimulation", "HSP90AA1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
