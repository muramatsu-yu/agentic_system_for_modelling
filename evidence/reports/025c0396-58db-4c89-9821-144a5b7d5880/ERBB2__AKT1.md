## Edge: ERBB2 -> AKT1

**Verdict:** contradicted
**Interaction type:** activation
**Confidence:** high

Review scope: literal OmniPath edge [ERBB2, inhibition, AKT1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links one reference [17496910], which was retrieved. It is a review of RTK-to-ERK signalling that does not address AKT. Because it did not resolve direction or sign, one search_articles call was made: ErbB2/HER2/neu AND Akt/PI3K AND ErbB3/HER3/activation, all in title. It returned 56 hits; the first 10 were screened by metadata. Access was abstract-level only; no full text was read.

### Evidence summary
No reviewed abstract supports ERBB2 inhibiting AKT1. The experimental literature shows ERBB2 activating PI3K/AKT. In the main mechanism, heregulin (NRG1) engages ERBB2/ERBB3 heterodimers; phosphorylated YXXM motifs on ERBB3 recruit the p85/p110 PI3K holoenzyme, which activates AKT. In one fibroblast study, ERBB2 alone could not activate PI3K without ERBB3. When ERBB2 is amplified or overexpressed, it can also activate PI3K/AKT without ERBB3: directly through its pTyr1139 site, and indirectly through Grb2/Ras. In ERBB2/ERBB3-overexpressing colorectal cancer and MET-amplified hepatocellular carcinoma, ERBB2 inhibition (lapatinib) or ERBB-kinase blockade reduced AKT signalling. Proposed sign for the model: activation (the database "inhibition" is contradicted). Directness: indirect via ERBB3 (heterodimer partner, YXXM-PI3K docking) -> PIK3CA -> PIP3 -> AKT1; also via GRB2/HRAS -> PIK3CA when ERBB2 is amplified. Boolean role: amplifying/permissive. At physiological levels ERBB2 needs a ligand-bound partner (ERBB3 with NRG1, or EGFR); it is sufficient alone only when highly amplified.

### Supporting evidence
- PMID 11546794 (DOI: 10.1074/jbc.M102079200): Monkey COS7 cells and mouse NIH-3T3 fibroblasts, ErbB3 YXXM mutants, heregulin stimulation; experimental. Heregulin-dependent PI3K recruitment occurred through ErbB3 YXXM motifs, and PI3K activity apparently associated with ErbB2 came from residual ErbB3 in ErbB2 immunoprecipitates. PI3K recruitment to ErbB3 was required for Akt membrane translocation and activation; ErbB2 activation alone was not sufficient in these cells. Indirect activation via ERBB3; ERBB2 is permissive.
- PMID 7535767 (DOI: 10.1074/jbc.270.13.7111): Mouse NIH3T3-derived DHFR/G8 cells overexpressing ErbB2/neu, transfected with ErbB3; experimental. Heregulin was mitogenic only when ErbB3 was co-expressed and stimulated PI3K association with both ErbB2/neu and ErbB3. Supports ERBB2/ERBB3 -> PI3K activation (positive sign) under NRG1.
- PMID 29760043 (DOI: 10.1158/0008-5472.CAN-18-0430): Human HER2-amplified breast cancer cell lines (HER3 knockout/knockdown) and xenografts; experimental. Without HER3, residual HER2-driven PI3K/Akt activation remained, through Grb2/Ras and through direct, low-affinity HER2 pTyr1139-PI3K binding that became significant at high expression. Mutating Y1139 impaired tumorigenicity. Direct and indirect activation; ERBB3-independent only when amplified.
- PMID 24205104 (DOI: 10.1371/journal.pone.0078086): Human colorectal cancer tissue (immunohistochemistry) and cell lines; experimental with lapatinib. ErbB2/ErbB3 overexpression was coupled to AKT pathway activation, and ErbB2 inhibition with lapatinib affected survival, supporting an ErbB2/ErbB3 -> AKT axis. Indirect; activation. The abstract summarises the AKT readouts only qualitatively.
- PMID 40991144 (DOI: 10.1007/s13402-025-01097-y): Human MET-amplified hepatocellular carcinoma models, CRISPR screen; experimental. MET inhibition caused adaptive ERBB2/ERBB3 upregulation that reactivated AKT, and combined MET plus ERBB blockade restored the response. Indirect; activation; adaptive-resistance context.

### Conflicting or context-specific evidence
- ERBB2 sufficiency is context-dependent: ERBB2 alone did not activate PI3K in NIH-3T3 fibroblasts [11546794], whereas amplified HER2 activated PI3K/AKT without HER3 [29760043]. Neither study reports an inhibitory effect.
- None of the studies is in NSCLC or ALK-fusion cells. In this model ERBB2 is relevant mainly as an NRG1/ERBB3 bypass partner, which matches the heterodimer mechanism.
- Possible double-counting: if the network already contains ERBB2/ERBB3 -> PIK3CA -> AKT1, a direct ERBB2 -> AKT1 activation edge would be redundant.

### Excluded references
- PMID 17496910 (DOI: 10.1038/sj.onc.1210394): Review of RTK -> Ras -> ERK signalling (scaffolds, compartments). Does not address ERBB2 regulation of AKT1; abstract insufficient for this edge.
- PMID 20581867 (DOI: 10.1038/onc.2010.257): Human MCF10A/HER2 cells with PIK3CA H1047R; mutant PI3K upregulates heregulin and HER3 signalling. Mainly concerns PI3K -> HRG/HER3 (the reverse direction); not used.
- PMID 26195282 (DOI: 10.1007/s00432-015-2012-4): HER2-positive breast cancer; amphiregulin (an EGFR ligand) sustains AKT/ERK during trastuzumab. Tests EGFR-ligand signalling, not ERBB2 -> AKT1 itself; off-topic.
- PMID 33723394 (DOI: 10.1038/s41416-021-01293-1): HER2-negative breast cancer; PI3K activation promotes eribulin resistance. Off-topic for ERBB2.

### Open questions for researcher judgment
- Replace the sign with activation, or remove the edge as redundant if ERBB2/ERBB3 -> PIK3CA -> AKT1 already exists in the topology. Removal would avoid a direct shortcut that bypasses PI3K and so stays insensitive to PI3K-level perturbations.
- Only one OmniPath reference was linked; where the original "inhibition" annotation came from could not be determined from it.

```yaml
{"verdict": "contradicted", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["11546794", "7535767", "29760043", "24205104", "40991144"], "excluded_pmids": ["17496910", "20581867", "26195282", "33723394"], "edge": ["ERBB2", "inhibition", "AKT1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
