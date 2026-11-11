## Edge: AKT1 -> BCL2

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

### Evidence summary
All 10 linked references were reviewed at abstract level, plus one bounded PubMed search (10 results). None of the 10 linked references reports any regulation of BCL2 by AKT1. Four are general PI3K/AKT/mTOR reviews whose abstracts do not mention BCL2. The rest concern AKT effects on NFAT/Homer, MST1/FOXO3 and beta-catenin, which suggests the database record may rest on misattributed references. The search returned only correlative pharmacology papers, retraction notices, a retracted article and errata, with no mechanistic AKT perturbation linked to a BCL2 readout. One cross-edge reference (10669763) found that mutating the consensus AKT site in BCL2 does not affect BCL2 stability, which argues against a direct phosphorylation-based effect on BCL2 stability. Proposed sign for the model: none (remove edge), unless the researcher wants a transcriptional AKT->BCL2 arm supported by a dedicated review. Directness: no direct mechanism identified. AKT's functional effect on BCL2 activity in this network is already represented by the indirect route AKT1 -| BAD -| BCL2 (see the companion reports).

### Supporting evidence
- PMID 10669763 (DOI: 10.1128/MCB.20.5.1886-1896.2000): Human endothelial cells. Experimental study (site-directed mutagenesis of BCL2 phospho-sites, pulse-chase). Mutating the consensus PKB/AKT site in BCL2 did not change BCL2 stability, whereas mutating the MAP kinase sites caused BCL2 degradation. Cross-edge reference (linked to MAPK1/MAPK3 -> BCL2). It is negative evidence: it does not support a direct AKT-site effect on BCL2 levels.

### Conflicting or context-specific evidence
- Literature outside this retrieval reports that AKT can raise BCL2 transcription through transcription factors such as CREB or NF-kB. No reference retrieved here establishes this at abstract level, so it is not cited as evidence. If the researcher wants such an arm, it needs a dedicated review, and it would be indirect (AKT1 -> TF -> BCL2).
- Several search hits report AKT phosphorylation and BCL2 levels falling together after drug treatment (e.g. 37680227). These are correlations under multi-target perturbations and do not show that AKT regulates BCL2.

### Excluded references
- PMID 11882383 (DOI: 10.1016/s0898-6568(01)00271-6): review of PKB/AKT in human malignancy. The abstract does not mention BCL2, so it is insufficient.
- PMID 12040186 (DOI: 10.1126/science.296.5573.1655): review of the PI3K pathway. The abstract does not mention BCL2, so it is insufficient.
- PMID 17680028 (DOI: 10.1038/cr.2007.64): review of mTOR signalling. Off-topic for BCL2.
- PMID 18218901 (DOI: 10.1126/science.1151227): AKT antagonises Homer-NFAT binding in T cells. Off-topic; no BCL2.
- PMID 20028971 (DOI: 10.1074/jbc.M109.038570): JNK phosphorylation of MST1 and FOXO3. Off-topic; no AKT-BCL2 data.
- PMID 20214616 (DOI: 10.2174/138161210789941865): review of the PKB/AKT pathway in cancer. The abstract does not mention BCL2, so it is insufficient.
- PMID 20398329 (DOI: 10.1186/bcr2558): review of AKT in mammary gland. The abstract does not mention BCL2, so it is insufficient.
- PMID 21303971 (DOI: 10.1158/0008-5472.CAN-10-2480): PIPKIgamma and beta-catenin. Off-topic; no BCL2.
- PMID 21506126 (DOI: 10.1002/jcp.22527): CK2-AKT regulation of beta-catenin activity and survivin. Off-topic; no BCL2.
- PMID 22094462 (DOI: 10.1074/jbc.M111.274589): CaSR and beta-catenin phosphorylation in colon. Off-topic; no BCL2.
- PMID 42527192 (DOI: 10.1016/j.ijbiomac.2026.153727): search hit. Retraction notice; no evidence.
- PMID 42404973 (DOI: 10.1007/s13205-026-04943-4): search hit. Compound effects on FAK/PI3K/AKT and Bax/Bcl-2 in thyroid cancer cells; correlative, with no AKT-specific perturbation.
- PMID 41684518 (DOI: 10.3389/fphar.2025.1728908): search hit. Rat neurotoxicity model with pathway co-modulation; correlative and off-context.
- PMID 40280046 (DOI: 10.1016/j.ijbiomac.2025.143475): search hit. Retracted publication; excluded.
- PMID 39862637 (DOI: 10.1016/j.intimp.2025.114110): search hit. Correlative pathway modulation in a rat diet model; off-context.
- PMID 39177105 (DOI: 10.1096/fj. [truncated in the PubMed record]): search hit. Retraction notice for an alpha-synuclein/AKT/Bcl-2 paper; no evidence.
- PMID 38218500 (DOI: 10.1016/j.jep.2024.117747): search hit. Correlative pathway modulation by a plant extract in rats; off-context.
- PMID 37680227 (DOI: 10.21037/tau-23-376): search hit. Lobaplatin lowers p-AKT and Bcl-2 together in bladder cancer cells; correlative, with no AKT perturbation.
- PMID 36988871 (DOI: 10.1007/s12640-023-00641-8): search hit. Erratum; no abstract.
- PMID 35416623 (DOI: 10.1007/s12640-022-00491-w): search hit. Erratum; no abstract.

### Open questions for researcher judgment
- Whether to drop AKT1 -> BCL2 and rely on AKT1 -| BAD -| BCL2 for AKT's anti-apoptotic effect on BCL2 activity, or to keep a transcriptional arm after a dedicated candidate-edge review (e.g. AKT -> CREB/NF-kB -> BCL2).
- The linked references for this OmniPath record appear unrelated to BCL2. The provenance of the database "bimodal" annotation cannot be resolved from this sample.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["10669763"], "excluded_pmids": ["11882383", "12040186", "17680028", "18218901", "20028971", "20214616", "20398329", "21303971", "21506126", "22094462", "42527192", "42404973", "41684518", "40280046", "39862637", "39177105", "38218500", "37680227", "36988871", "35416623"], "edge": ["AKT1", "bimodal", "BCL2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
