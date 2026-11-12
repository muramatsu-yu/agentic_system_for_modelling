## Edge: PTEN -> GRB2

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

### Evidence summary
All five references linked to this OmniPath record are shared verbatim with PTEN -| SOS1 and PTEN -| EGFR, which is the signature of one pathway- or complex-level annotation expanded into three separate edges. All five were reviewed at abstract level only (PubMed metadata; no full text consulted), and none names GRB2 as a PTEN substrate, binding partner or regulated target: two are experimental papers (Rodrigues et al. 2000 on Gab1/PI3K feedback in EGFR signalling; Shen et al. 2007 on nuclear PTEN and chromosomal integrity) and three are reviews of PI3K/PTEN biology. The only PTEN mechanism these sources substantiate is dephosphorylation of PtdIns(3,4,5)P3, antagonising PH-domain membrane recruitment and AKT activation — already represented in this model by PTEN -| PIK3CA and PTEN -| AKT1 — whereas GRB2 is an SH2/SH3 adaptor recruited by receptor phosphotyrosines, a step none of these abstracts links to PIP3 levels.
Proposed sign for the model: none (remove edge).
Directness: indirect via PtdIns(3,4,5)P3 / PI3K / AKT at best; no PTEN action on GRB2 itself is shown.
Boolean role: n.a. (no causal source-to-target regulation established).

### Supporting evidence
- (none) No linked reference provides evidence for a causal, sign-specific regulation of GRB2 by PTEN.

### Conflicting or context-specific evidence
- No source contradicts a PTEN-GRB2 relation either; the linked set is simply silent on GRB2. This is absence of evidence at abstract level, not a demonstrated absence of effect.
- The one PTEN mechanism that is documented in this reference set (PIP3 dephosphorylation, blocking PH-domain protein recruitment) does not predict a GRB2-specific effect, because GRB2 membrane recruitment is phosphotyrosine-driven rather than PIP3-driven.
- Context of the available sources is generic (COS, HeLa, mouse fibroblasts); no ALK-positive lung adenocarcinoma data are present in this set.

### Excluded references
- PMID 10648629 (DOI: 10.1128/MCB.20.4.1448-1459.2000): off-topic for this edge — COS/HeLa experiments on Gab1-PI3K positive feedback in EGFR signalling, where PTEN expression inhibits EGF signalling and Gab1 membrane translocation via PIP3 dephosphorylation; GRB2 is not examined.
- PMID 12040186 (DOI: 10.1126/science.296.5573.1655): review of the PI3K pathway; background only, no GRB2-specific PTEN claim.
- PMID 15584861 (DOI: 10.1517/14728222.8.6.537): review of PTEN as lipid phosphatase and tumour suppressor; background only, no GRB2-specific claim.
- PMID 16288286 (DOI: 10.1038/sj.onc.1209089): review of nuclear PTEN with nuclear PI3K/PDK1/AKT; off-topic for GRB2.
- PMID 17218262 (DOI: 10.1016/j.cell.2006.11.042): experimental, mouse and human cells; nuclear PTEN, CENP-C association, Rad51 regulation, chromosomal integrity. Off-topic for GRB2.

### Open questions for researcher judgment
- Whether the underlying OmniPath record is a curated causal statement or a complex/pathway-membership expansion; this can only be settled by inspecting the source record type, not the literature.
- Abstract-level access only. Full text of the Gab1/EGFR paper could in principle contain GRB2 data not mentioned in its abstract, but nothing in the abstract suggests such an experiment.
- Recommendation for topology: treat as unsupported database-default and drop; PTEN's influence on the RAS/MAPK arm in this model is already carried through PTEN -| PIK3CA and PTEN -| AKT1.

```yaml
{
  "verdict": "insufficient evidence",
  "interaction_type": "unclear",
  "confidence": "medium",
  "supporting_pmids": [],
  "excluded_pmids": ["10648629", "12040186", "15584861", "16288286", "17218262"],
  "edge": ["PTEN", "inhibition", "GRB2"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
