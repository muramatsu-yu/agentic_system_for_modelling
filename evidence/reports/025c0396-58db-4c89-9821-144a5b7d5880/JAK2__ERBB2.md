## Edge: JAK2 -> ERBB2

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

### Evidence summary
Both linked references were reviewed at abstract level, and they do not read the same way. One is a genuine demonstration in the stated direction: in human breast cancer cell lines and tumour samples with ERBB2 overexpression, autocrine prolactin activates JAK2, and neutralising anti-prolactin antibody, dominant-negative JAK2 or a JAK2 inhibitor each reduce constitutive ERBB2 tyrosine phosphorylation, GRB2 docking, Ras/MAPK activation and proliferation — so JAK2 can causally phosphorylate and activate ERBB2 when a prolactin-receptor input is present. The other reference supports the canonical opposite direction: ERBB2 activates STAT3alpha in a Src- and JAK2-dependent manner, with JAK2 associating with ERBB2 before receptor phosphorylation, i.e. JAK2 as an ERBB2 effector and constitutive binding partner. The edge therefore exists but is strictly conditional on an upstream cytokine/prolactin-type JAK2 activator, which this ALK-positive lung adenocarcinoma model does not include; its inputs are ALK fusion activity, EGF and NRG1, under which JAK2 sits downstream of ERBB2. Including the edge would close an ERBB2-JAK2 positive loop that, OR-combined, can latch both nodes ON independently of ALK TKI treatment and distort the survival readouts.
Proposed sign for the model: none (remove edge) in the current input configuration; the sign would be activation only if a prolactin-like JAK2 activator were explicitly modelled.
Directness: direct where it occurs (JAK2-mediated tyrosine phosphorylation of ERBB2), but conditional on autocrine prolactin/JAK2 activation upstream.
Boolean role: amplifying/permissive and not sufficient; JAK2 alone does not activate ERBB2 absent its own upstream cytokine input, and in this model JAK2 would itself be ON mainly because ERBB2 or EGFR turned it ON.

### Supporting evidence
- PMID 10938266 (DOI: 10.1074/jbc.M000743200): human breast carcinoma samples and ERBB2-overexpressing breast cancer cell lines; experimental, with neutralising antibody, dominant-negative JAK2 and Ras constructs, JAK2 and MEK inhibitors, and erbB-2 antisense. Autocrine prolactin secretion activates JAK2, which contributes to constitutive ERBB2 tyrosine phosphorylation, creates GRB2 docking sites and drives Ras-MAPK-dependent proliferation. DIRECT evidence in the stated source-to-target direction, but specifically in a prolactin autocrine-loop context.
- PMID 11940572 (DOI: 10.1074/jbc.M112438200): human and animal cell lines, experimental site-directed mutagenesis of ERBB2 autophosphorylation sites with reporter assays. Shows ERBB2 activating STAT3alpha with JAK2 and Src as required kinases, and that JAK2 associates with ERBB2 prior to receptor phosphorylation. Evidence for the canonical ERBB2-to-JAK2 direction plus constitutive JAK2-ERBB2 association; used here to show that the database record can equally reflect complex membership and the reverse direction.

### Conflicting or context-specific evidence
- The two sources support opposite causal orientations of the same physical association, which is the core of the audit flag: JAK2 and ERBB2 are constitutive partners, so co-immunoprecipitation-derived records are directionally ambiguous.
- The activating direction requires autocrine prolactin in breast cancer cells. No evidence was found at abstract level for JAK2-driven ERBB2 phosphorylation in lung adenocarcinoma, under ALK fusion signalling, or under EGF/NRG1 stimulation as used in this model.
- In growth-factor-driven epithelial cancer signalling generally, the dominant direction is receptor-to-JAK2 (ERBB2/EGFR activating JAK2-STAT3), already represented in this topology by ERBB2 -> STAT3, EGFR -> JAK2 and related edges.
- Dynamically, retaining both ERBB2 -> JAK2 and JAK2 -> ERBB2 creates a two-node positive loop whose latching behaviour would be an artefact of an unsupported-in-context edge rather than a modelled biological hypothesis.

### Excluded references
- (none) Both linked references were usable and are cited above.

### Open questions for researcher judgment
- Whether the project wants to model a prolactin/PRLR or other cytokine input at all; if it does, this edge becomes defensible as manual-literature with the autocrine prolactin condition stated explicitly.
- Whether any ALK-positive NSCLC study reports JAK2-dependent ERBB2 phosphorylation; not retrieved within this edge's retrieval budget and not assumed here.
- Whether the ERBB2-JAK2 loop should instead be represented with JAK2 strictly downstream, which is what the EGF/NRG1-driven evidence in this model supports.
- Abstract-level access only; no full text was retrieved for either reference.

```yaml
{
  "verdict": "context-dependent",
  "interaction_type": "activation",
  "confidence": "medium",
  "supporting_pmids": ["10938266", "11940572"],
  "excluded_pmids": [],
  "edge": ["JAK2", "stimulation", "ERBB2"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
