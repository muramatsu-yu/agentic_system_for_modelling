## Edge: JAK2 -> MAPK1

**Verdict:** context-dependent
**Interaction type:** unclear
**Confidence:** low

Review scope: literal OmniPath edge [JAK2, undefined, MAPK1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 8 references. 7 were retrieved; 1 identifier (91184134) returned no PubMed record. None of the retrieved linked references mentions JAK2, so one bounded search_articles call was made (JAK2 in the title AND ERK/ERK1/2/ERK2/MAPK in the title; 70 hits, top 6 retrieved). Four further PMIDs that test JAK2–ERK coupling directly are cited from sibling searches in this review batch (EGFR -> JAK2 linked set; JAK2 -> MAPK3 and MAPK3 -> STAT3 searches). Access was abstract-level only.

### Evidence summary
The linked references are about ERK2/ERK tyrosine phosphorylation by other kinases or processes (autophosphorylation of recombinant p42 MAPK at Tyr185, direct ERK2 Tyr187 phosphorylation by oncogenic RET) or are phosphoproteomic surveys. None implicates JAK2. The record most likely reflects kinase–substrate or site-mapping annotation that does not name JAK2 in the abstracts. Functional studies found by search show that JAK2 can raise ERK activity indirectly in cytokine/hormone receptor signalling. Growth hormone-activated JAK2 phosphorylates EGFR to create Grb2 docking sites for MAP kinase activation, and prolactin-activated JAK2 is needed to activate JAK1, which in turn is needed for ERK activation in breast cancer cells. In other contexts JAK2 restrains ERK. JAK2 silencing activated ERK1/2 in gastric cancer cells, and blocking JAK2/STAT3 increased EGFR-driven ERK activation in renal tubule cells under oxidant stress. One oral cancer study shows the reverse order (ERK1/2 -> JAK2/STAT5b). None of these studies resolves ERK2 separately from ERK1. Proposed sign for the model: none (remove edge). Directness: indirect only; via cytokine-receptor adaptors (GH: JAK2 -> EGFR -> GRB2 -> RAS/MAPK; PRL: JAK2 -> JAK1 -> ERK) for activation, or via JAK2/STAT3-dependent suppression for inhibition.

### Supporting evidence
- PMID 9363897 (DOI: 10.1038/36369): Mouse liver and CHO/cell lines, growth hormone; experimental (EGFR mutants). GH-activated JAK2 phosphorylates EGFR (Tyr1068), creating Grb2 docking and MAP kinase activation independent of EGFR kinase activity. Indirect positive JAK2 -> MAPK; ERK isoform not stated. Abstract only. [Linked to sibling edge EGFR -> JAK2]
- PMID 17550976 (DOI: 10.1210/me.2007-0173): Human breast cancer cell lines (T47D, MCF7, SKBR3), prolactin; experimental (JAK2 shRNA, dominant-negative JAK2, AG490, JAK1 shRNA). Prolactin activates JAK1 through a JAK2-dependent mechanism, and JAK1 knockdown blocked prolactin activation of ERK and Stat3. Indirect positive (JAK2 -> JAK1 -> ERK); ERK isoform not specified. Abstract only. [Surfaced by the sibling MAPK3 -> STAT3 search]
- PMID 24178240 (DOI: 10.1007/s11010-013-1881-6): Human gastric adenocarcinoma SGC7901 cells and xenografts; experimental (JAK2 shRNA, PD98059). JAK2 silencing activated ERK1/2, and adding ERK inhibition increased apoptosis. Indirect negative (compensatory) relation in an epithelial cancer line. Abstract only. [Surfaced by the sibling JAK2 -> MAPK3 search]
- PMID 16788692 (DOI: 10.1038/sj.ki.5001604): Mouse proximal tubule cells and kidney ischemia/reperfusion, H2O2 stress; experimental (AG490, dominant-negative STAT3). Blocking JAK2 or STAT3 increased EGFR-mediated ERK activation and survival. Indirect negative (JAK2/STAT3 suppress ERK). Abstract only. [Surfaced by the sibling MAPK3 -> STAT3 search]
- PMID 38859859 (DOI: 10.62347/FLIM3367): Human oral squamous carcinoma cells; experimental (ERK1/2 inhibitor, STAT5b knockdown). gamma-synuclein binds ERK1/2 and promotes its phosphorylation, which leads to JAK2/STAT5b activation. Reverse order (ERK -> JAK2); recorded as directional context. Abstract only. [Surfaced by the sibling JAK2 -> MAPK3 search]

### Conflicting or context-specific evidence
- Sign: positive in GH/prolactin receptor signalling [9363897; 17550976]; negative/compensatory in gastric cancer cells and stressed renal epithelium [24178240; 16788692]. Direction: ERK can also act upstream of JAK2 [38859859].
- All positive routes run through components (GH receptor, prolactin receptor, JAK1) that are probably not modelled here. In the ALK-NSCLC context, JAK2's main known role is upstream of STAT3.
- No reviewed study separates ERK2 (MAPK1) from ERK1 (MAPK3).

### Excluded references
- PMID 11971971 (DOI: 10.1128/MCB.22.10.3389-3403.2002): Primary human fibroblasts; oncogenic Ras -> MEK-ERK -> MKK3/6-p38 senescence. No JAK2; off-topic.
- PMID 1378617 (DOI: 10.1073/pnas.89.13.5779): Recombinant p42 MAPK (ERK2) autophosphorylates Tyr185 in E. coli/in vitro. No JAK2; describes the site only.
- PMID 15592455 (DOI: 10.1038/nbt1046): Phosphotyrosine immunoaffinity profiling method in cancer cell lines. High-throughput; no JAK2 -> ERK2 claim in abstract.
- PMID 15935618 (DOI: 10.1016/j.cellsig.2005.03.015): Oncostatin M receptor Tyr861 drives ERK1/2, p38 and JNK; Jak1 essential for p38. JAK2 not implicated in the abstract.
- PMID 15972258 (DOI: 10.1016/j.cellsig.2005.05.023): Endothelial cells, TNF-alpha; p38/PP2A suppress MEK-ERK and regulate Bad. No JAK2; off-topic.
- PMID 16094384 (DOI: 10.1038/nmeth776): Dendrimer-based quantitative phosphoproteomics in human T cells. High-throughput method; no JAK2 -> ERK2 claim.
- PMID 16153436 (DOI: 10.1016/j.surg.2005.04.007): Medullary thyroid cancer cells; RET directly phosphorylates ERK2 Tyr187 and other effectors. The kinase is RET, not JAK2.
- PMID 91184134 (DOI: none): retrieval_failed; get_article_metadata returned no record for this identifier (it may not be a valid PMID).
- PMID 35082276 (DOI: 10.1038/s41408-022-00609-5): Review (MPN): MEK/ERK activation contributes to persistence under JAK2 inhibitor therapy. Review; abstract does not establish JAK2 -> ERK causality. [Search result]
- PMID 37338759 (DOI: 10.1007/s10517-023-05801-6): Rat heart reperfusion; deltorphin II cardioprotection depends on PI3K and ERK1/2 but not JAK2. Does not test JAK2 -> ERK. [Search result]
- PMID 41785239 (DOI: 10.1371/journal.pone.0343403): Mouse heart failure, H9C2 cells; gastrin co-suppresses JAK2/STAT3 and ERK1/2 phosphorylation. Correlative co-regulation. [Search result]
- PMID 25116684 (DOI: 10.3390/ijms150813833): Human lens epithelial cells, HGF; rapamycin inhibits AKT/mTOR, ERK and JAK2/STAT3 in parallel. Correlative; does not isolate JAK2 -> ERK. [Search result]
- PMID 42112129 (DOI: 10.1016/j.jgr.2026.100984): Rat allergic rhinitis; ginsenoside Rg5 suppresses JAK2/STAT3 and MAPK. Correlative pharmacology; off-context. [Search result]
- PMID 14749700 (DOI: 10.1038/sj.leu.2403266): BaF3 cells; TEL-Syk activates MAPK and STAT5 without JAK2 activation. Does not test JAK2 -> ERK. [Search result]

### Open questions for researcher judgment
- If the model has no cytokine/hormone receptor input driving JAK2, a JAK2 -> MAPK1 edge has no supported causal route in this cell context. Removal is proposed, and the researcher should confirm.
- If retained, the researcher must choose a sign. Evidence in epithelial cancer cells (gastric) points to a compensatory negative relation, while receptor-proximal mechanistic studies point to activation.

```yaml
{"verdict": "context-dependent", "interaction_type": "unclear", "confidence": "low", "supporting_pmids": ["9363897", "17550976", "24178240", "16788692", "38859859"], "excluded_pmids": ["11971971", "1378617", "15592455", "15935618", "15972258", "16094384", "16153436", "91184134", "35082276", "37338759", "41785239", "25116684", "42112129", "14749700"], "edge": ["JAK2", "undefined", "MAPK1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
