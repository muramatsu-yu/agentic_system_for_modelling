## Edge: HSP90AA1 -> BCL2

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** low

### Evidence summary
The single reference linked to this OmniPath record is a review of heat-shock proteins in apoptosis regulation whose abstract describes HSPs generally interacting with caspase-dependent machinery, AIF and lysosomal pathways; it makes no HSP90AA1-specific, BCL2-specific chaperone-client claim, so the record reads as a co-mention rather than a curated causal statement. One bounded supplementary search returned no abstract showing HSP90 acting as a chaperone that directly folds or stabilises BCL2 protein; what it returned instead are indirect routes with inconsistent sign: HSP90 inhibition in hepatocellular carcinoma cells reduced ERK-mediated BCL2 phosphorylation and promoted MCL1 degradation (pro-apoptotic net effect, but via ERK and MCL1, both of which are separate nodes or already-modelled mechanisms), and two biochemical studies place HSP90 in ternary complexes with the immunophilin FKBP38, whose own effect on BCL2 is reported as negative in one system and stability-supporting in another. All sources were read at abstract level only; this is not sufficient to assert a direct HSP90AA1-to-BCL2 regulation in the stated direction.
Proposed sign for the model: none (remove edge).
Directness: indirect via ERK-dependent BCL2 phosphorylation, via MCL1, or via FKBP38-containing complexes; no direct chaperone-client stabilisation of BCL2 is documented in the abstracts reviewed.
Boolean role: amplifying/permissive at most, never sufficient; and because HSP90AA1 is a near-constant permissive input in this model, an OR-combined HSP90AA1 -> BCL2 edge would hold BCL2 ON unconditionally and suppress the apoptosis readout.

### Supporting evidence
- PMID 25196280 (DOI: 10.1016/j.yexcr.2014.08.039): human hepatocellular carcinoma cell lines, experimental pharmacology (17-AAG plus the BH3 mimetic gossypol). HSP90 inhibition suppressed ERK-mediated BCL2 phosphorylation and reduced MCL1 accumulation, sensitising cells to BCL2-targeted killing. INDIRECT and consistent with HSP90 supporting anti-apoptotic BCL2-family function, but the route is ERK and MCL1, not direct BCL2 chaperoning; BCL2 protein level itself is not reported as HSP90-dependent.
- PMID 17379601 (DOI: 10.1074/jbc.M611594200): human proteins, cell-free biochemistry. HSP90 binds the TPR domain of FKBP38 only when FKBP38-calmodulin-Ca2+ is preformed, and in that ternary complex the FKBP38 active site is blocked, preventing FKBP38-BCL2 interaction. INDIRECT; implies a positive net influence on BCL2 only if FKBP38 is a BCL2 antagonist, which this source asserts for neuroblastoma cells.
- PMID 24295050 (DOI: 10.1042/BJ20130924): human proteins and Huh-7 cells, in vitro binding plus overexpression. Ca2+/S100 proteins disrupt FKBP38 interaction with both BCL2 and HSP90, and loss of the FKBP38-BCL2 interaction suppressed BCL2 stability. INDIRECT and complex-level; here FKBP38 association supports BCL2 stability, the opposite polarity to the neuroblastoma report, leaving the sign of any HSP90 contribution undetermined.

### Conflicting or context-specific evidence
- The FKBP38 arm is internally inconsistent across the two biochemical studies: in one, FKBP38 is a negative effector of BCL2 (so HSP90 sequestering FKBP38 would favour BCL2); in the other, the FKBP38-BCL2 interaction maintains BCL2 stability (so HSP90 competing for FKBP38 would reduce BCL2). The net sign of an HSP90AA1-to-BCL2 edge cannot be resolved from these abstracts.
- The HCC pharmacology is inhibitor-based: it shows what HSP90 inhibition does to a drug-treated system, not that endogenous HSP90AA1 is a required activator of BCL2 under basal growth-factor signalling in epithelial cancer cells.
- Canonical HSP90 clients relevant to this model (kinases such as AKT, RAF, ERBB2, ALK) are already represented by separate HSP90AA1 edges, so the pro-survival consequence of HSP90 activity is captured without an additional BCL2 edge.
- No ALK-positive lung adenocarcinoma context was found for this relation at abstract level.

### Excluded references
- PMID 18266962 (DOI: 10.1111/j.1582-4934.2008.00273.x): the linked OmniPath reference; a review of heat-shock proteins in apoptosis regulation. The abstract discusses HSPs as a class interacting with caspases, AIF and lysosomal pathways and gives no HSP90AA1-to-BCL2-specific mechanism, direction or sign. Co-mention level, and a review rather than primary experiment.
- PMID 35503789 (DOI: 10.1371/journal.pone.0268235): retraction notice for a BCL2/HIF-1alpha/HSP90 paper, no abstract content; cannot be used as evidence and flags the retracted primary report as unusable.

### Open questions for researcher judgment
- Whether any primary study demonstrates BCL2 as a bona fide HSP90AA1 client (co-chaperone-dependent folding or inhibitor-induced BCL2 degradation) — not resolvable from the abstracts retrieved here; a targeted full-text review would be needed if the orchestrator wants to keep this edge.
- Whether the apoptosis readout in this model should instead receive HSP90 influence only indirectly through its already-modelled kinase clients.
- All assessments here are abstract-level; no full text was retrieved.

```yaml
{
  "verdict": "insufficient evidence",
  "interaction_type": "unclear",
  "confidence": "low",
  "supporting_pmids": ["25196280", "17379601", "24295050"],
  "excluded_pmids": ["18266962", "35503789"],
  "edge": ["HSP90AA1", "stimulation", "BCL2"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
