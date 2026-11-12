## Edge: PTEN -> EGFR

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

### Evidence summary
This edge shares its five linked references with PTEN -| GRB2 and PTEN -| SOS1, the typical signature of one pathway-level annotation expanded into several edges; all five were reviewed at abstract level only (PubMed metadata). One experimental source is genuinely on-topic for EGF signalling: in COS and HeLa cells, expression of PTEN dephosphorylates PtdIns(3,4,5)P3, blocks Gab1 translocation to the plasma membrane and thereby inhibits EGF-induced MAPK and JNK signalling within a Gab1-PI3K positive feedback loop. That is suppression of signalling downstream of, and fed back onto, the activated receptor — not a demonstration that PTEN inhibits EGFR itself, since receptor expression, dimerisation and autophosphorylation are not reported as PTEN-regulated in that abstract. The other four references are PI3K/PTEN reviews and a nuclear-PTEN chromosomal-integrity study with no EGFR-specific causal claim, so the effect actually documented is the lipid-phosphatase mechanism already encoded by PTEN -| PIK3CA and PTEN -| AKT1.
Proposed sign for the model: none (remove edge).
Directness: indirect via PtdIns(3,4,5)P3 and Gab1/PI3K feedback, not a direct action on EGFR.
Boolean role: amplifying/permissive at most (damping of a PI3K-dependent feedback amplifier); never sufficient to switch EGFR OFF.

### Supporting evidence
- PMID 10648629 (DOI: 10.1128/MCB.20.4.1448-1459.2000): human and monkey cell lines (HeLa, COS), experimental overexpression plus pharmacological study (wortmannin, dominant-negative p85), generic non-NSCLC context. PTEN expression inhibited EGF signalling and Gab1 membrane translocation by removing PtdIns(3,4,5)P3, interrupting a Gab1-PI3K positive feedback loop that potentiates EGFR-driven MAPK/JNK activation. INDIRECT with respect to the EGFR node: the target of PTEN action is the PIP3 pool and Gab1 recruitment, not the receptor, and no reduction of EGFR activity as such is claimed in the abstract.

### Conflicting or context-specific evidence
- The documented mechanism is feedback-level: PI3K acts as both upstream regulator and downstream effector of Gab1 in that system, so PTEN modulates signal amplitude rather than receptor activation. Encoding it as a Boolean PTEN -| EGFR edge would overstate it to "PTEN can turn EGFR OFF", which the abstract does not support.
- Context limits: overexpression and dominant-negative constructs in non-NSCLC lines; no ALK-positive lung adenocarcinoma data, and no EGF or NRG1 perturbation evidence relevant to this model's inputs.
- Where an effect is seen at all, the sign is inhibitory toward growth-factor signalling output in epithelial cells, but it is exerted at the PI3K/PIP3 level, which this model already represents.

### Excluded references
- PMID 12040186 (DOI: 10.1126/science.296.5573.1655): PI3K pathway review; background only, no causal PTEN-to-EGFR claim.
- PMID 15584861 (DOI: 10.1517/14728222.8.6.537): PTEN review describing PIP3 dephosphorylation and blocked PH-domain recruitment; no EGFR-specific causal claim.
- PMID 16288286 (DOI: 10.1038/sj.onc.1209089): nuclear PTEN review; off-topic for EGFR.
- PMID 17218262 (DOI: 10.1016/j.cell.2006.11.042): nuclear PTEN, CENP-C, Rad51 and chromosomal integrity; off-topic for EGFR.

### Open questions for researcher judgment
- Whether the orchestrator wants PTEN's damping of receptor-proximal PI3K feedback represented beyond PTEN -| PIK3CA and PTEN -| AKT1; if so it belongs on the PI3K node, not on EGFR.
- Abstract-level access only. Full text of the Gab1/EGFR study might quantify EGFR phosphorylation under PTEN expression, but the abstract makes no such claim and must not be read as if it did.
- Whether the OmniPath record type here is causal or complex/pathway-derived, given that the same five references serve three different targets.

```yaml
{
  "verdict": "insufficient evidence",
  "interaction_type": "unclear",
  "confidence": "medium",
  "supporting_pmids": ["10648629"],
  "excluded_pmids": ["12040186", "15584861", "16288286", "17218262"],
  "edge": ["PTEN", "inhibition", "EGFR"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
