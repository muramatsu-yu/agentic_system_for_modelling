## Edge: MAPK3 -> CCND1

**Verdict:** supported
**Interaction type:** transcriptional
**Confidence:** medium

Review scope: literal database edge [MAPK3, stimulation, CCND1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. The database record carries no linked reference. Two bounded search_articles calls covering ERK/MEK-to-cyclin D1 transcription and ERK1/ERK2-to-cyclin D were run for this ERK-to-cyclin-D1 pair; the retrieved evidence set is shared with the sibling edge MAPK1 -> CCND1 and is assessed here for ERK1 specifically. Access was abstract-level only; no full text was read.

### Evidence summary
The underlying biology — ERK driving cyclin D1 transcription through AP-1 (c-Fos/Fra-1) and CREB/ATF-2 elements rather than through Myc — is supported by primary experimental work, so an unreferenced database entry is not by itself a reason to delete this edge. The decisive study names ERK1 explicitly: cyclin D1 expression on cell cycle re-entry in lung epithelial cells required an ERK1- and ERK2-dependent program of c-Fos phosphorylation and Fra-1 chromatin recruitment [15143165]. Supporting work in human lung fibroblasts [21314641], human A549 lung adenocarcinoma cells [19622016] and a cyclin D1 promoter dissection [10066798] all point the same way but use pan-ERK reagents. The weakness specific to this edge is isoform attribution: no reviewed study separates ERK1 (MAPK3) from ERK2 (MAPK1), and the two are generally co-regulated downstream of the same MEK. Proposed sign for the model: activation. Directness: indirect/transcriptional — via AP-1 components (c-Fos, Fra-1) and CREB/ATF-2 acting on the cyclin D1 promoter, not by action on cyclin D1 protein. Boolean role: amplifying/permissive. Acts in a viable cell: yes.

### Supporting evidence
- PMID 15143165 (DOI: 10.1128/MCB.24.11.4696-4709.2004): Mouse lung epithelial cells, serum stimulation with and without oxidative stress; experimental (chromatin recruitment, phospho-site mapping, ERK1/2 inhibition). An ERK1- and ERK2-dependent program of c-Fos and Fra-1 chromatin trafficking was required for cyclin D1 expression at the G0-to-G1 transition; oxidative stress that prolonged phospho-ERK1/2 and phospho-c-Fos on chromatin blocked Fra-1 nuclear entry and cyclin D1, and ERK1/2 inhibition then restored cyclin D1. The one source that names ERK1 as part of the requirement; AP-1-mediated and MYC-independent; lung epithelium.
- PMID 21314641 (DOI: 10.1042/CBI20100298): Human embryo lung fibroblasts, silica exposure; experimental (dominant-negative ERK, AP-1 inhibition, antisense cyclin D1/CDK4). Cyclin D1 and CDK4 induction and the associated cell cycle changes were blocked by dominant-negative ERK and by AP-1 inhibition. Causal and in human lung cells; the dominant-negative construct does not discriminate ERK1 from ERK2.
- PMID 19622016 (DOI: 10.1089/ars.2009.2623): Human A549 lung adenocarcinoma and MCF7 cells, thioredoxin knockdown, EGF stimulation; experimental (promoter assays, phospho-ERK1/2, nuclear translocation, cell cycle). Reduced phospho-ERK1/2 and reduced EGF-induced ERK1/2 nuclear translocation coincided with lower cyclin D1 mRNA and protein and suppressed promoter activity through AP-1 elements, with G1 arrest. Best cell-type match; ERK is perturbed indirectly, and ERK1/2 are treated as a unit.
- PMID 10066798 (DOI: 10.1074/jbc.274.11.7341): Human MCF7 cells and mouse mammary tumours; experimental (promoter-reporter, dominant-negative CREB and ATF-2, MAPK inhibitors). Cyclin D1 promoter induction by pp60(v-src) required ERK alongside p38 and JNK and depended on a CREB/ATF-2 site. Second MYC-independent transcriptional route; breast context.

### Conflicting or context-specific evidence
- Isoform specificity is the main limitation. ERK1 and ERK2 are activated by the same upstream MEK and are usually assayed together; genetic work elsewhere in the field has suggested ERK2 carries more of the proliferative signal in some settings, but no reviewed abstract here tests ERK1 loss on its own. Treating MAPK3 -> CCND1 as a separate, independently supported edge rather than as one half of a jointly supported ERK1/2 -> CCND1 relationship would overstate the evidence.
- Sign is kinetics- and phosphatase-dependent: prolonged nuclear ERK1/2 signalling under oxidative stress suppressed cyclin D1 in the same system where transient signalling induced it [15143165], and a rodent in-vivo model with high MKP-1 showed elevated ERK with reduced cyclin D1 (excluded below as correlative). A static Boolean edge cannot capture this.
- Independence from MYC is established: the AP-1 and CREB/ATF-2 routes do not pass through Myc, so keeping this edge alongside MAPK3 -> MYC and MYC -> CCND1 is mechanistically justified rather than a duplicate path.
- No supporting study is in an ALK-positive NSCLC cell.

### Excluded references
- PMID 11758828 (DOI: 10.1016/s0024-3205(01)01409-6): Rat portal hypertensive gastric mucosa; excluded as correlative and off-context — increased ERK2 activity coincided with decreased c-fos, c-myc and cyclin D1 and lower proliferation, with no causal manipulation.
- PMID 27279381 (DOI: 10.3892/ijo.2016.3564): Corrigendum notice for an ovarian cancer paper; no primary data usable as evidence.

### Open questions for researcher judgment
- Whether the model should retain separate MAPK1 and MAPK3 nodes with parallel edges onto CCND1 when the evidence base cannot distinguish them. If both are kept, the shared provenance should be recorded so the two edges are not counted as independent support.
- Whether an explicit AP-1/FOS node would represent this biology better than a compressed ERK -> CCND1 edge, given the documented dependence on ERK signal duration.
- Whether ERK1 loss alone reduces cyclin D1 in NSCLC. Not resolvable from the reviewed abstracts.

```yaml
{"verdict": "supported", "interaction_type": "transcriptional", "confidence": "medium", "supporting_pmids": ["15143165", "21314641", "19622016", "10066798"], "excluded_pmids": ["11758828", "27279381"], "edge": ["MAPK3", "stimulation", "CCND1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
