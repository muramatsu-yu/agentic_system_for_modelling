## Edge: MAPK1 -> CCND1

**Verdict:** supported
**Interaction type:** transcriptional
**Confidence:** medium

Review scope: literal database edge [MAPK1, stimulation, CCND1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. The database record carries no linked reference, so two bounded search_articles calls were made: one for ERK/MEK and cyclin D1 transcription via AP-1/Fos, one for ERK1/ERK2 and cyclin D family. Access was abstract-level only; no full text was read.

### Evidence summary
Primary experimental literature supports ERK driving cyclin D1 expression even though the database lists no reference, and — this is the point that matters for the topology — it does so through an AP-1/CREB route that does not require MYC. In serum-stimulated lung epithelial cells, cyclin D1 expression during the G0-to-G1 transition required an ERK1/2-dependent program in which c-Fos is recruited to chromatin and phosphorylated at ERK1/2 sites and is then exchanged for Fra-1; blocking the program blocked cyclin D1 [15143165]. In human embryonic lung fibroblasts, dominant-negative ERK abolished induction of cyclin D1 and CDK4, as did an AP-1 inhibitor [21314641]. In human A549 lung adenocarcinoma and MCF7 cells, loss of phospho-ERK1/2 was accompanied by reduced cyclin D1 promoter activity through AP-1 elements and G1 arrest [19622016]. A separate promoter study maps cyclin D1 induction downstream of ERK, p38 and JNK to a CREB/ATF-2 binding site [10066798]. Proposed sign for the model: activation. Directness: indirect/transcriptional — ERK2 does not act on cyclin D1 protein; it phosphorylates AP-1 components (c-Fos, and Fra-1 recruitment) and, with other MAPKs, CREB/ATF-2, which occupy the cyclin D1 promoter. Boolean role: amplifying/permissive (necessary in the systems tested, sufficiency not demonstrated). Acts in a viable cell: yes — this is cell-cycle re-entry signalling in growing cells.

### Supporting evidence
- PMID 15143165 (DOI: 10.1128/MCB.24.11.4696-4709.2004): Mouse lung epithelial cells, serum stimulation with and without oxidative stress; experimental (chromatin recruitment, phospho-site analysis, ERK1/2 inhibition, immunostaining). Cyclin D1 expression at the G0-to-G1 transition required an ERK1- and ERK2-dependent program of c-Fos and Fra-1 chromatin trafficking; prolonged nuclear phospho-ERK1/2 with phospho-c-Fos retained on chromatin blocked cyclin D1, and ERK1/2 inhibition in that setting restored Fra-1 recruitment and cyclin D1 expression. Transcriptional, AP-1-mediated, explicitly MYC-independent in the reported mechanism; lung epithelium.
- PMID 21314641 (DOI: 10.1042/CBI20100298): Human embryo lung fibroblasts, silica exposure; experimental (dominant-negative ERK and JNK mutants, AP-1 inhibitor curcumin, antisense constructs). Cyclin D1 and CDK4 overexpression and the associated cell cycle changes were blocked by dominant-negative ERK and by AP-1 inhibition. Causal, human lung cells, AP-1 route; the stimulus is a particulate toxicant rather than a growth factor.
- PMID 19622016 (DOI: 10.1089/ars.2009.2623): Human A549 lung adenocarcinoma and MCF7 cells, thioredoxin RNAi, EGF stimulation; experimental (promoter assays, phospho-ERK and nuclear translocation, cell cycle analysis). Reduced phospho-ERK1/2 and reduced EGF-induced nuclear ERK translocation accompanied reduced cyclin D1 mRNA and protein and suppressed cyclin D1 promoter activity through AP-1 elements, with G1 arrest. Closest cell-type match (lung adenocarcinoma, EGF-driven); indirect because ERK is manipulated via thioredoxin knockdown rather than directly.
- PMID 10066798 (DOI: 10.1074/jbc.274.11.7341): Human MCF7 breast cancer cells and mouse mammary tumours; experimental (promoter-reporter assays, dominant-negative transcription factors, MAPK inhibitors). Optimal induction of cyclin D1 protein and promoter activity by pp60(v-src) required ERK together with p38 and JNK, acting through a CREB/ATF-2 binding site on the cyclin D1 promoter. Supports a second MYC-independent transcriptional route; breast context and an oncogenic Src stimulus.

### Conflicting or context-specific evidence
- ERK activation does not always raise cyclin D1. In one in-vivo rodent model, ERK2 phosphorylation and activity were elevated while c-fos, c-myc and cyclin D1 messages and proliferation all fell, attributed to MKP-1 overexpression; that study was excluded as correlative, but it shows the edge is conditional on phosphatase tone and on sustained versus transient ERK kinetics. The same conditionality appears in the supporting work, where prolonged nuclear phospho-ERK1/2 under oxidative stress blocked rather than induced cyclin D1 [15143165].
- Isoform resolution is poor. The strongest mechanistic study is "ERK1- and ERK2-dependent" and the others use pan-ERK reagents, so none of them separates MAPK1 (ERK2) from MAPK3 (ERK1). The edge is supported for ERK activity in aggregate; isoform-specific attribution to MAPK1 is an assumption.
- Independence from MYC: the AP-1 (c-Fos/Fra-1) and CREB/ATF-2 routes documented here do not pass through Myc, which answers the specific question posed. Keeping MAPK1 -> CCND1 alongside the existing MAPK1 -> MYC and MYC -> CCND1 edges is therefore justified rather than duplicative, although in Boolean terms the two routes will often be redundant in effect.
- None of the supporting studies is in an ALK-driven cell.

### Excluded references
- PMID 11758828 (DOI: 10.1016/s0024-3205(01)01409-6): Rat portal hypertensive gastric mucosa; excluded as correlative — it measures increased ERK2 phosphorylation alongside decreased c-fos, c-myc and cyclin D1 and reduced proliferation, with no intervention establishing causality, and the tissue is not relevant to this model.
- PMID 27279381 (DOI: 10.3892/ijo.2016.3564): Published erratum/corrigendum notice correcting a figure in an ovarian cancer study; contains no primary data usable as evidence.

### Open questions for researcher judgment
- Whether to keep both the direct MAPK1 -> CCND1 edge and the MAPK1 -> MYC -> CCND1 route. The literature justifies the direct edge mechanistically; whether both change model behaviour is a simulation question.
- Whether the model needs an AP-1/FOS node. Compressing c-Fos/Fra-1 into the edge hides the kinetic dependence (transient versus sustained ERK) that determines the sign in at least one supporting study.
- Whether ERK2 specifically, as opposed to ERK1/2 jointly, drives cyclin D1 in NSCLC. Not resolvable from the reviewed abstracts.

```yaml
{"verdict": "supported", "interaction_type": "transcriptional", "confidence": "medium", "supporting_pmids": ["15143165", "21314641", "19622016", "10066798"], "excluded_pmids": ["11758828", "27279381"], "edge": ["MAPK1", "stimulation", "CCND1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
