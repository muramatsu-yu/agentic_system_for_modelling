## Edge: AKT1 -> MYC

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

### Evidence summary
Resolution category: RESOLVED-AFTER-SEARCH. Neither linked reference addresses AKT regulation of MYC. One concerns rapamycin/mTOR control of c-MYC induction; the other concerns let-7a microRNA repression of MYC. One bounded PubMed search found several experimental studies with a consistent picture. PI3K/AKT signalling inhibits GSK3-beta, which reduces MYC Thr58 phosphorylation and the resulting ubiquitin-proteasome degradation. AKT activity therefore stabilises MYC protein, and PI3K/AKT/mTOR inhibition causes GSK3-beta-dependent Thr58 phosphorylation and MYC loss. The net sign is activation (post-translational stabilisation). The effect is indirect, routed through GSK3B, not direct phosphorylation of MYC by AKT. Much of the support is pharmacological (compounds or broad PI3K/mTOR inhibitors) in non-ALK contexts; one study is in NSCLC cell lines. Evidence is abstract-level only.

### Supporting evidence
- PMID 36476848 (DOI: 10.1016/j.celrep.2022.111759): Human/mouse breast cancer stem cells; IRS2-PI3K signalling; experimental (genetic loss of Irs2, T58A-MYC rescue). IRS2-PI3K signalling inhibited GSK3-beta and suppressed MYC Thr58 phosphorylation, reducing proteasomal MYC degradation. Stable T58A-MYC rescued the phenotype. Mechanistic support for PI3K/AKT -> (GSK3B) -> MYC stabilisation; indirect; AKT not isolated from PI3K in the abstract.
- PMID 35468223 (DOI: 10.1111/bjh.18187): Human AML cell lines; PI3K, mTOR and dual PI3K/mTOR inhibitors (ZSTK474, WYE132, BEZ235); experimental. Inhibiting the PI3K/AKT/mTOR pathway caused GSK3-beta-dependent MYC Thr58 phosphorylation and degradation. Indirect; supports a positive net sign; AKT not isolated from mTOR.
- PMID 34832894 (DOI: 10.3390/ph14111112): Human lung cancer cells (cancer stem cell-enriched); natural-product derivative and wortmannin; experimental. AKT/mTOR inhibition induced c-MYC ubiquitination and degradation; wortmannin confirmed that AKT signalling regulates c-MYC stability. Indirect; positive sign; lung cancer (not ALK-defined).
- PMID 36674871 (DOI: 10.3390/ijms24021357): Human NSCLC cell lines (H460, A549, H292); diarylurea compound; experimental plus docking. Reduced AKT activity coincided with lower pSer9-GSK3-beta, beta-catenin and c-MYC, and G1/S arrest. Correlative; consistent with AKT -| GSK3B -| MYC; NSCLC but not ALK-driven.
- PMID 38282581 (DOI: 10.1002/tox.24159): Human oesophageal epithelial cells; arecoline exposure; experimental. AKT-c-MYC signalling was activated, and GSK3-beta-mediated MYC Thr58 phosphorylation was reduced, preventing MYC ubiquitination and degradation. Indirect; positive sign; non-lung context.

### Conflicting or context-specific evidence
- AKT's positive effect on MYC is indirect and depends on GSK3-beta (Thr58). In contexts where GSK3 is controlled by other kinases (e.g., S6K1 under mTORC1 feedback, as reported elsewhere), MYC stability may decouple from AKT activity. The supporting abstracts do not test this.
- MYC is also controlled at the transcriptional level (e.g., by MAPK/ERK pathways, STAT3, and microRNAs such as let-7). AKT -> MYC captures only one input.
- None of the supporting studies is in ALK-fusion cells. Several rely on broad pathway inhibitors (PI3K/mTOR), so the specific contribution of AKT1, as opposed to mTORC1, is not isolated.

### Excluded references
- PMID 9804616 (DOI: 10.1124/mol.54.5.815): Rhabdomyosarcoma/childhood tumour cell lines; rapamycin inhibition of c-MYC induction correlates with rapamycin sensitivity. Concerns mTOR, not AKT; does not test AKT -> MYC. Off-topic for this edge.
- PMID 17942906 (DOI: 10.1158/0008-5472.CAN-07-2462): Burkitt lymphoma; let-7a microRNA downregulates MYC; no AKT involvement in abstract. Off-topic.
- PMID 33856720 (DOI: 10.1002/ptr.7087): Hepatocellular carcinoma cells; ginsenoside metabolite and LY294002 reduced p-AKT and c-MYC. Pharmacological correlation only (LY294002 is a PI3K inhibitor); redundant with stronger evidence; not used.
- PMID 31969334 (DOI: 10.1158/1078-0432.CCR-19-2485): HNSCC; PI3K-alpha inhibitor BYL719 disrupts mutant p53/MYC/YAP binding at MYC target promoters; concerns MYC transcriptional output, not AKT regulation of MYC protein. Off-topic.
- PMID 39223679 (DOI: 10.1186/s41065-024-00330-2): Small cell lung cancer; GRB10 silencing modulates VEGFR2/AKT/mTOR and AKT/GSK3-beta/c-MYC; correlative drug-combination study; not used.

### Open questions for researcher judgment
- If GSK3B is added as a node with AKT1 -| GSK3B -| MYC, the direct AKT1 -> MYC edge becomes a parallel path with the same net sign. GSK3B adds logic only if it receives other model inputs (e.g., S6K1/RPS6KB1, ERK, Wnt) or regulates other model targets (MCL1, CCND1, CTNNB1).
- No EML4-ALK-specific evidence for AKT-dependent MYC stabilisation was found within the search allowance.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["36476848", "35468223", "34832894", "36674871", "38282581"], "excluded_pmids": ["9804616", "17942906", "33856720", "31969334", "39223679"], "edge": ["AKT1", "bimodal", "MYC"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
