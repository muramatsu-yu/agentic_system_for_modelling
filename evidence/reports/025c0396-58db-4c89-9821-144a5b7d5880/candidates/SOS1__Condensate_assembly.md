## Edge: SOS1 -> Condensate_assembly

**Verdict:** contradicted
**Interaction type:** unclear
**Confidence:** medium

Candidate edge (manual non-gene node): [SOS1, candidate, Condensate_assembly]. Claim under review: SOS1 contributes to formation of the EML4-ALK granule compartment, either as a prerequisite for the 0 -> 1 transition or as a reinforcing component. The directly contradicting experiment is a knockdown.

Source access: full text (PubMed Central) was read for 33848463, 34661367 and 39488530. No literature search was used; the decisive knockdown is in the supplied primary set. The review 37149843 was read at abstract level only.

### Evidence summary
The one study that depletes SOS1 and scores granule formation found no effect. In Beas2B cells expressing EML4-ALK V1, siRNA knockdown of GRB2 significantly impaired granule formation whereas knockdown of SOS1 (and of GAB1) did not (33848463, section "Protein granule formation by EML4-ALK is critical for RAS/MAPK signaling"). The same study reasons from this result that the partial granule rescue seen with a GRB2 SH3 double mutant must come from SH3-mediated recruitment of partners other than SOS1 and GAB1, or from intrinsic SH3 assembly properties. SOS1 is abundantly present in the compartment — it is recruited from the cytosol to granules on EML4-ALK expression and is listed among granule-enriched components, and it colocalises with V1 and V3 foci in patient-derived H3122 and H2228 cells and in inducible Beas2B cells (34661367) — but presence is not the same as a requirement for assembly. In V1 cancer cells SOS1 is sequestered in the assemblies and released within minutes of ALK inhibition (39488530), again a client behaviour. No retrieved study shows loss or reduction of assembly on SOS1 depletion.
Proposed sign for the model: none.
Directness: direct — SOS1 was depleted and granule formation was the measured endpoint.
Role in Boolean rule: not supported (SOS1 behaves as a downstream client; see the Condensate_assembly -> SOS1 report).

### Supporting evidence
- PMID 33848463 (DOI: 10.1016/j.cell.2021.03.031): human; Beas2B bronchial epithelial cells expressing EML4-ALK variant 1, with endogenously tagged adapters; experimental siRNA knockdown (ON-TARGET pools for GRB2, SOS1, GAB1 and non-targeting control) with imaging-based quantification of granule-containing cells. Knockdown of SOS1 did not significantly impair EML4-ALK granule formation, in contrast to GRB2 knockdown in the same experiment. The study separately shows SOS1 is recruited into granules and is part of the granule-enriched RAS-activating machinery, i.e. it is a component but not an assembly determinant. Direct; argues against an SOS1 -> assembly edge in the V1 context.

### Conflicting or context-specific evidence
- Partial and indirect counterweight: 39488530 shows that transiently expressing extra SOS1 further potentiated EGF-stimulated ERK responses in H3122 cells, consistent with SOS1 being limiting (it is stated to be expressed at roughly 10-100-fold lower concentration than endogenous GRB2). If SOS1 is scarce relative to GRB2, a knockdown may not change a structure whose valency is dominated by GRB2, so the negative knockdown result rules out a dominant role rather than any role. That study did not measure condensate formation as a function of SOS1 level.
- 34661367 shows SOS1 colocalises with both V1 and V3 foci but performs no SOS1 perturbation, so it is neutral on the requirement.
- Timing/level caveats: a single siRNA pool and a single endpoint; residual SOS1 protein was not reported in the retrieved text, so a partial-depletion escape cannot be excluded.

### Excluded references
- PMID 34661367 (DOI: 10.15252/embr.202153693): primary study, full text read; documents SOS1 colocalisation with V1/V3 foci in H3122, H2228 and inducible Beas2B cells, but performs no SOS1 depletion or mutation, so it cannot bear on a requirement for assembly. Cited above only as context.
- PMID 39488530 (DOI: 10.1038/s41467-024-53451-7): primary study, full text read; documents SOS1 sequestration in assemblies, its ALK-inhibitor-dependent release, and the effect of SOS1 overexpression on ERK responses, but does not test whether SOS1 is needed to form assemblies. Cited above only as conflicting context.
- PMID 37149843 (DOI: 10.1002/1878-0261.13446): review; abstract-level only; no adaptor-requirement data.

### Open questions for researcher judgment
- Whether the negative knockdown result should be read as "SOS1 is not needed" or "SOS1 is too scarce for its depletion to matter", which cannot be resolved from the retrieved text.
- Whether to include a weak reinforcing SOS1 term for symmetry with GRB2; the literature as retrieved does not justify it.

```yaml
{"verdict": "contradicted", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["33848463"], "excluded_pmids": ["34661367", "39488530", "37149843"], "edge": ["SOS1", "candidate", "Condensate_assembly"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
