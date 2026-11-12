## Edge: PTEN -> SOS1

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

### Evidence summary
This edge carries exactly the same five linked references as PTEN -| GRB2 and PTEN -| EGFR, consistent with a single pathway- or complex-level annotation expanded into three edges. All five were reviewed at abstract level only (PubMed metadata; no full text consulted), and none names SOS1 as a PTEN substrate, partner or regulated target. The experimental sources document PTEN acting as a PtdIns(3,4,5)P3 lipid phosphatase that suppresses Gab1/PI3K-dependent EGF signalling (Rodrigues et al. 2000) and a separate nuclear role in chromosomal integrity (Shen et al. 2007); the other three are reviews of PI3K/PTEN biology. SOS1 is a RAS guanine-nucleotide exchange factor recruited through GRB2 to receptor phosphotyrosines, a step not governed by PIP3 levels in any of these abstracts, so no independent PTEN-to-SOS1 mechanism is established beyond the already-modelled PTEN -| PIK3CA and PTEN -| AKT1.
Proposed sign for the model: none (remove edge).
Directness: indirect via PtdIns(3,4,5)P3 / PI3K at best; no PTEN action on SOS1 itself is shown.
Boolean role: n.a. (no causal source-to-target regulation established).

### Supporting evidence
- (none) No linked reference provides evidence for a causal, sign-specific regulation of SOS1 by PTEN.

### Conflicting or context-specific evidence
- No source contradicts a PTEN-SOS1 relation; the linked set is silent on SOS1. This is absence of evidence at abstract level, not a demonstrated absence of effect.
- Any PTEN influence on RAS-GEF output implied by these sources would be indirect and permissive (reduced PI3K/AKT-dependent amplification of receptor signalling), not a sign-specific regulation of the SOS1 node itself.
- Contexts available are generic (COS, HeLa, mouse cells); no ALK-positive lung adenocarcinoma evidence is present.

### Excluded references
- PMID 10648629 (DOI: 10.1128/MCB.20.4.1448-1459.2000): off-topic for this edge — PTEN inhibits EGF-induced signalling and Gab1 membrane translocation via PIP3 dephosphorylation in COS/HeLa cells; SOS1 is not examined.
- PMID 12040186 (DOI: 10.1126/science.296.5573.1655): PI3K pathway review; background only, no SOS1-specific claim.
- PMID 15584861 (DOI: 10.1517/14728222.8.6.537): PTEN review covering PIP3 to PIP2 conversion and PDK1/AKT; no SOS1-specific claim.
- PMID 16288286 (DOI: 10.1038/sj.onc.1209089): nuclear PTEN review; off-topic for SOS1.
- PMID 17218262 (DOI: 10.1016/j.cell.2006.11.042): nuclear PTEN, centromere/CENP-C, Rad51; off-topic for SOS1.

### Open questions for researcher judgment
- Whether the OmniPath record behind these three identical-reference edges is causal curation or complex/pathway-membership expansion; answerable only from the source record.
- Abstract-level access only; nothing in the abstracts suggests SOS1 data exist in these papers.
- Recommendation for topology: drop as unsupported database-default; PTEN's effect on the RAS/MAPK arm is already mediated by PTEN -| PIK3CA and PTEN -| AKT1.

```yaml
{
  "verdict": "insufficient evidence",
  "interaction_type": "unclear",
  "confidence": "medium",
  "supporting_pmids": [],
  "excluded_pmids": ["10648629", "12040186", "15584861", "16288286", "17218262"],
  "edge": ["PTEN", "inhibition", "SOS1"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
