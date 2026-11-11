## Edge: JAK2 -> MAPK3

**Verdict:** context-dependent
**Interaction type:** unclear
**Confidence:** low

Review scope: literal OmniPath edge [JAK2, undefined, MAPK3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 7 references, and all 7 were retrieved. None of the linked references shows JAK2 regulating ERK1, so one bounded search_articles call was made (JAK2 AND ERK1/ERK1/2/MAPK3 AND SHC/Ras/inhibitor, cancer in the title; 19 hits, top 6 retrieved). Three further PMIDs that test JAK2–ERK coupling directly are cited from sibling sources in this review batch (EGFR -> JAK2 linked set; MAPK3 -> STAT3 search). Access was abstract-level only.

### Evidence summary
The linked references do not support a JAK2 -> ERK1 regulation. They cover ERK1 cloning and in vitro phosphorylation by p56lck and MEK, ERK1 activation-loop mutants and MEK recognition, Tpl2/Cot activation of MEK/ERK, an AML phosphoproteomics study where JAK2 phosphorylates STAT5 (not ERK), a global EGF phosphoproteome, Ras-induced senescence, and a Vibrio cholerae epidemiology paper (a clear misattribution). The functional evidence surfaced by search is the same mixed picture as for the sibling MAPK1 edge. JAK2 promotes MAP kinase activation indirectly in GH (via EGFR/Grb2) and prolactin (via JAK1) receptor signalling. It restrains ERK1/2 in gastric cancer cells (JAK2 silencing activated ERK1/2) and in stressed renal epithelium (JAK2/STAT3 inhibition increased ERK activation). ERK1/2 can also act upstream of JAK2 (oral cancer). No reviewed study resolves ERK1 separately from ERK2. Proposed sign for the model: none (remove edge). Directness: indirect only (GH: JAK2 -> EGFR -> GRB2 -> MAPK; PRL: JAK2 -> JAK1 -> ERK; negative effects through JAK2/STAT3-dependent suppression, mechanism not specified).

### Supporting evidence
- PMID 24178240 (DOI: 10.1007/s11010-013-1881-6): Human gastric adenocarcinoma SGC7901 cells and xenografts; experimental (JAK2 shRNA, PD98059). JAK2 silencing activated ERK1/2; combined ERK inhibition increased apoptosis. Indirect negative (compensatory) relation in epithelial cancer cells. Abstract only. [Search result]
- PMID 38859859 (DOI: 10.62347/FLIM3367): Human oral squamous carcinoma cells; experimental. gamma-synuclein binds ERK1/2 and promotes its phosphorylation, which leads to JAK2/STAT5b activation, reversed by ERK1/2 inhibition. Reverse order (ERK -> JAK2); directional context. Abstract only. [Search result]
- PMID 9363897 (DOI: 10.1038/36369): Mouse liver and cell lines, growth hormone; experimental. JAK2 phosphorylates EGFR Tyr1068, creating Grb2 docking and MAP kinase activation. Indirect positive JAK2 -> MAPK; ERK isoform not stated. Abstract only. [Linked to sibling edge EGFR -> JAK2]
- PMID 17550976 (DOI: 10.1210/me.2007-0173): Human breast cancer cell lines, prolactin; experimental (JAK2 and JAK1 knockdown). JAK2-dependent JAK1 activation needed for prolactin activation of ERK and Stat3. Indirect positive; ERK isoform not specified. Abstract only. [Surfaced by the sibling MAPK3 -> STAT3 search]
- PMID 16788692 (DOI: 10.1038/sj.ki.5001604): Mouse proximal tubule cells, oxidant stress; experimental (AG490, dominant-negative STAT3). Blocking JAK2 or STAT3 increased EGFR-mediated ERK activation. Indirect negative. Abstract only. [Surfaced by the sibling MAPK3 -> STAT3 search]

### Conflicting or context-specific evidence
- Sign: positive in receptor-proximal GH/prolactin signalling [9363897; 17550976]; negative/compensatory in gastric cancer and stressed renal epithelium [24178240; 16788692]; reverse direction also reported [38859859].
- Isoform: none of the studies separates ERK1 (MAPK3) from ERK2 (MAPK1); this report and the sibling JAK2 -> MAPK1 report rest on the same evidence.
- No reviewed study is in NSCLC or ALK-driven cells.

### Excluded references
- PMID 11971971 (DOI: 10.1128/MCB.22.10.3389-3403.2002): Primary human fibroblasts; Ras -> MEK-ERK -> p38 senescence. No JAK2; off-topic.
- PMID 15466476 (DOI: 10.1074/jbc.M403716200): Tpl2/Cot Thr290 phosphorylation needed for MEK/ERK activation. No JAK2; off-topic.
- PMID 16464493 (DOI: 10.1016/j.leukres.2006.01.001): AML phosphoproteomics; JAK2 (HEL cells) phosphorylates STAT5. No ERK1 claim in the abstract.
- PMID 17081983 (DOI: 10.1016/j.cell.2006.09.026): Global EGF-stimulated phosphoproteome in HeLa cells. High-throughput; no JAK2 -> ERK1 claim in the abstract.
- PMID 7687743 (DOI: 10.1128/mcb.13.8.4679-4690.1993): Cloning of human ERK1; autophosphorylation, p56lck and MEK phosphorylation in vitro. No JAK2.
- PMID 7867743 (DOI: 10.1017/s0950268800051906): Vibrio cholerae non-O1 molecular epidemiology and antibiotic susceptibility. Off-topic; database misattribution.
- PMID 8626767 (DOI: 10.1074/jbc.271.8.4230): ERK1 activation-loop mutants and recognition by MEK1/MEK2. No JAK2.
- PMID 16574984 (DOI: 10.1152/ajpgi.00550.2005): Rat hepatocytes; GH-stimulated STAT5 and ERK1/2 phosphorylation, both blunted by TNF. Co-regulation; does not isolate JAK2 -> ERK1. [Search result]
- PMID 26806619 (DOI: 10.1016/j.cellsig.2016.01.006): CXCL12-induced migration in Jurkat and MCF-7 cells needs Src and Raf/MEK/ERK, not JAK2/STAT3. Does not test JAK2 -> ERK. [Search result]
- PMID 33582384 (DOI: 10.1016/j.tice.2021.101505): Systematic review of MSC-conditioned media effects on cancer lines. Review; off-topic. [Search result]
- PMID 31949699 (DOI: none): Esophageal EC109 cells; H2S activates JAK2/STAT3. No ERK readout tied to JAK2 in the abstract. [Search result]

### Open questions for researcher judgment
- As for JAK2 -> MAPK1: without a modelled cytokine/hormone receptor input to JAK2, this edge has no supported route in the ALK-NSCLC context. Removal is proposed, and the researcher should confirm.
- If both JAK2 -> ERK edges are kept, they should get the same sign, because the evidence does not separate the isoforms.

```yaml
{"verdict": "context-dependent", "interaction_type": "unclear", "confidence": "low", "supporting_pmids": ["24178240", "38859859", "9363897", "17550976", "16788692"], "excluded_pmids": ["11971971", "15466476", "16464493", "17081983", "7687743", "7867743", "8626767", "16574984", "26806619", "33582384", "31949699"], "edge": ["JAK2", "undefined", "MAPK3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
