## Edge: MT_stabilization -> NEK9

**Verdict:** contradicted
**Interaction type:** unclear
**Confidence:** medium

Candidate-edge review (manual node cluster MT_stabilization / NEK9-NEK7-Eg5 axis). Literal queued edge: [MT_stabilization, candidate, NEK9]. This is the previously proposed orchestrator direction and is evaluated here on its own merits. Source access: full text for Papageorgiou 2024 and Pashley 2024; abstract only for O'Regan 2020 (PMC body empty).

### Evidence summary
No study tests whether stabilised microtubules activate or recruit NEK9, and the published causal ordering runs the other way. Papageorgiou 2024 (full text) shows that what NEK9 recruitment depends on is the *presence of the EML4-ALK V3 fusion on microtubules*, not the stability state of the polymer: displacing FKBP-V3 to mitochondria with rapamycin, or using V3 phosphomimetic mutants with reduced microtubule affinity, releases NEK9 into the cytoplasm and abolishes the V3-NEK9 co-immunoprecipitation, while the microtubule network itself remains present. The authors propose that microtubule binding by the EML4 basic region stabilises a conformation of the fusion that exposes a NEK9-binding site, i.e. the permissive input is fusion-microtubule binding, not microtubule stabilisation. Conversely, O'Regan 2020 places stabilisation downstream: V3 promotes microtubule stabilisation through NEK9 and NEK7, and constitutively active NEK9 reproduces the phenotypes without V3. The one observation that superficially favours the proposed direction — that active-NEK9 effects are microtubule-dependent (abolished by microtubule disruption) — shows a requirement for intact microtubules as a substrate/platform, which is a different statement from stabilisation acting as an upstream signal on NEK9.
Proposed sign for the model: none (remove edge). If a permissive requirement must be encoded, encode "fusion is microtubule-associated" as an input condition on the EML4 -> NEK9 edge, not as MT_stabilization -> NEK9.
Directness: not applicable — the relation as stated is unsupported; the demonstrated dependency is on fusion-microtubule binding.
Variant specificity: not applicable; the permissive microtubule-binding condition it is confused with is V3-specific.
Status in V1 base model: omit.

### Supporting evidence
- PMID 39682703 (DOI: 10.3390/cells13231954): human Beas-2B and U2OS cells; experimental; full text. NEK9 microtubule localisation and the NEK9-V3 complex are lost within minutes of relocating V3 to mitochondria, and with V3 phosphomimetic mutants that bind microtubules poorly, while the microtubule network persists. The proposed mechanism is a microtubule-binding-dependent conformation of the fusion exposing a NEK9 site. Direct evidence that the fusion's microtubule association, not microtubule stability, gates NEK9.
- PMID 32184261 (DOI: 10.1242/jcs.241505): human NSCLC and bronchial epithelial cell models; experimental; abstract only. Places microtubule stabilisation downstream of NEK9 and NEK7 and shows that constitutively active NEK9 drives the morphology and migration phenotypes without the fusion, requiring NEK7. Direct evidence for the reverse ordering of the proposed edge.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): human NSCLC and bronchial epithelial lines; experimental; full text. Describes NEK9 as upstream of NEK7 within the V3-nucleated complex and treats the stabilised/mesenchymal cell state as the output of the complex, consistent with stabilisation being an effect rather than a cause.

### Conflicting or context-specific evidence
- PMID 32184261 (DOI: 10.1242/jcs.241505): partial counterweight. The abstract reports that active NEK9 perturbs morphology and accelerates migration "in a microtubule-dependent manner", so intact microtubules are permissive for the NEK9-driven phenotype. This is a requirement for microtubules as a platform; it is not evidence that the stabilised state feeds back to activate NEK9, and the experiment distinguishing the two (e.g. measuring NEK9 recruitment/activity under taxol-stabilised versus normal microtubules) has not been reported.
- Because the current proposal and the evidence differ only in what "microtubule" means (polymer present and fusion-bound versus polymer hyper-stabilised), the edge could be salvaged as a permissive condition; stated as a signed activation edge from the MT_stabilization cell-state node, it is not supported.

### Excluded references
- none

### Open questions for researcher judgment
- If the orchestrator wants the permissive microtubule requirement in the model, should it be a separate input node (microtubule network intact / fusion microtubule-bound) rather than reusing MT_stabilization?
- Would a feedback MT_stabilization -> NEK9 create a self-sustaining loop in the asynchronous Boolean model that is not justified by any experiment? This should be checked before any such edge is considered.

```yaml
{"verdict":"contradicted","interaction_type":"unclear","confidence":"medium","supporting_pmids":["39682703","32184261","38458397"],"excluded_pmids":[],"edge":["MT_stabilization","candidate","NEK9"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
