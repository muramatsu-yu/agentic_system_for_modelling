## Edge: EGF -> EML4

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

Literal queued edge: [EGF, undefined, EML4]. The record has one linked reference (17081983). One bounded search_articles call was used: EML4 AND (EGF OR epidermal growth factor) AND (phosphorylation OR EGFR), excluding ALK in the title. It returned 128 records; the top 5 by relevance were screened. Source access: PubMed metadata and abstracts only. The linked reference has no PMC full text available through this server, so its dataset could not be checked.

### Evidence summary
The only linked reference is a global phosphoproteomics study that measured how roughly 6,600 phosphosites in HeLa cells changed over time after EGF stimulation. The abstract does not mention EML4. The OmniPath record most likely reflects an EML4 phosphosite that changed with EGF in that dataset (or in the associated Phosida database), but the abstract cannot confirm this, and such data would give neither a sign nor a functional consequence. EGF is an extracellular ligand, so any effect on EML4 would have to pass through EGFR and downstream kinases. The responsible kinase is not identified. The screened search results concern the EML4-ALK fusion and EGFR crosstalk, not EGF regulating wild-type EML4. Proposed sign for the model: none (remove edge). Directness: indirect via EGFR and unidentified downstream kinase(s), if real at all; no direct mechanism identified.

### Supporting evidence

### Conflicting or context-specific evidence
- Wild-type EML4 versus fusion: any EGF-dependent phosphosite in the linked dataset would be on wild-type EML4 in HeLa cells. Without the site position, it is unknown whether it lies in the EML4 N-terminal portion retained in EML4-ALK variant 1. Even if it did, no functional consequence for the fusion has been described.
- The best-documented relationship in this region of the network runs the other way and involves the fusion. EML4-ALK and other RTK fusions suppress EGFR signalling by sequestering GRB2, and ALK inhibition releases and potentiates EGFR (42574606, excluded below as off-topic for EGF -> EML4). This is relevant to the model's EGF perturbation and ALK-TKI response, but it would be a separate topology question (fusion -| EGFR pathway), not evidence for EGF -> EML4.

### Excluded references
- PMID 17081983 (DOI: 10.1016/j.cell.2006.09.026): HeLa cells; large-scale SILAC phosphoproteomics after EGF stimulation; experimental, high-throughput. Abstract insufficient: EML4 is not mentioned, and the study design gives at most stimulus-correlated phosphorylation, not a causal sign or function.
- PMID 42574606 (DOI: 10.1073/pnas.2529373123): Isogenic and patient-derived cancer cells; microscopy and optogenetics. RTK fusions, EML4-ALK among them, suppress EGFR signalling through GRB2 sequestration. Off-topic for EGF -> EML4 (fusion -> EGFR pathway, opposite direction).
- PMID 41332613 (DOI: 10.1101/2025.11.19.689362): Preprint version of the same study. Off-topic for EGF -> EML4; preprint.
- PMID 40673087 (DOI: 10.21037/tlcr-2025-469): Case series of lung squamous carcinoma treated with immunotherapy. Off-topic.
- PMID 38372666 (DOI: 10.1080/13543784.2024.2320710): Narrative review of resistance in targeted NSCLC therapy. Off-topic background.
- PMID 37686122 (DOI: 10.3390/ijms241713314): Review of NSCLC in never-smokers. Off-topic.

### Open questions for researcher judgment
- Does the model's EML4 seed represent wild-type EML4 or the EML4 moiety of the fusion? If it represents the fusion moiety, which is driven by a constitutive EML4 promoter and clamped as part of ALK activity, a growth-factor input to EML4 has no supported mechanism.
- Whether the specific EGF-responsive EML4 phosphosite (if any) in the Phosida dataset is known, and whether it lies within the V1 EML4 portion, would require checking the dataset or full text. This review did not access either.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": [], "excluded_pmids": ["17081983", "42574606", "41332613", "40673087", "38372666", "37686122"], "edge": ["EGF", "undefined", "EML4"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
