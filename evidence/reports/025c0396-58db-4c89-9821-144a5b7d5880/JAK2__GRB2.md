## Edge: JAK2 -> GRB2

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** medium

### Evidence summary
Four of the five linked references were reviewed as usable (abstract level only); three of them document physical association rather than causal activation: oncostatin-M-induced association of the GRB2 SH2 domain with tyrosine-phosphorylated JAK2 in human myeloma cells, constitutive JAK1/JAK2 binding to GRB2 SH3 domains in insulin-receptor-overexpressing fibroblasts, and thrombopoietin-induced GRB2 complexes containing JAK2 in human myeloid cells. None of these shows GRB2 being switched into an active state by JAK2; they show GRB2 being recruited into JAK2-containing complexes, which is exactly the complex/co-immunoprecipitation pattern the structural audit suspected. The one reference that does test a functional consequence of JAK2 acting on GRB2 reports the opposite sign to the database record: in mammary epithelial cells, prolactin-driven JAK2 tyrosine-phosphorylates GRB2 and thereby attenuates Ras/MAPK activation and antagonises EGF-induced proliferation. The stimulation sign is therefore not supported, and the only functional evidence available points the other way.
Proposed sign for the model: none (remove edge).
Directness: direct physical association is established, and direct JAK2-dependent tyrosine phosphorylation of GRB2 is reported, but no direct activating regulation of GRB2 exists in these sources.
Boolean role: n.a.; JAK2 is certainly not sufficient to activate GRB2, and GRB2 recruitment in this model is driven by receptor phosphotyrosines (EGFR, ERBB2, ALK) that are already encoded.

### Supporting evidence
- PMID 7500025 (DOI: 10.1084/jem.182.6.1801): human U266B1 multiple myeloma cells, experimental immunoprecipitation. Oncostatin M induces tyrosine phosphorylation and activation of JAK2 and a direct interaction of the GRB2 SH2 domain with phosphorylated JAK2, with SOS present in the complex. BINDING/recruitment evidence in a haematological context; does not demonstrate activation of GRB2 as a node.
- PMID 8536716 (DOI: 10.1111/j.1432-1033.1995.656_b.x): murine fibroblasts overexpressing insulin receptors, experimental. JAK1 and JAK2 constitutively associate with GRB2 SH3 domains; insulin phosphorylates JAK1 but does not change JAK2 tyrosine phosphorylation. Constitutive BINDING, explicitly not a stimulus-regulated JAK2-to-GRB2 event.
- PMID 8950973 (DOI: none): human M-07e myeloid cells, experimental. Thrombopoietin stimulation produces a GRB2 complex containing JAK2, distinct from GRB2/SOS1 complexes. Co-complex BINDING evidence only.
- PMID 19273609 (DOI: 10.1128/MCB.00034-09): human and murine mammary epithelial cells, experimental (hormone stimulation, pathway analysis). Prolactin acting through JAK2 causes tyrosine phosphorylation of GRB2, which attenuates Ras/MAPK activation and antagonises EGF-induced proliferation. This is the only functional read-out of JAK2 acting on GRB2 in the linked set, and it CONTRADICTS the stimulation sign: the modification is inhibitory for GRB2-dependent signalling.

### Conflicting or context-specific evidence
- Directionality within the complexes is ambiguous: GRB2 binds phosphorylated JAK2 through its SH2 domain, i.e. JAK2 is the docking site and GRB2 the reader, which is the reverse of a JAK2-activates-GRB2 reading.
- The inhibitory functional result is specific to prolactin-driven mammary epithelial cross-talk; it should not be converted into a general JAK2 -| GRB2 edge for an ALK-positive lung model without dedicated evidence.
- Contexts available are myeloma, myeloid progenitors, insulin-receptor-overexpressing fibroblasts and mammary epithelium; none is lung adenocarcinoma, and none involves ALK, EGF or NRG1 perturbations as used in this model.
- For growth-factor and oncogenic signalling in epithelial cancer cells, the dominant documented relation is that GRB2 is recruited by receptor phosphotyrosines, not activated by JAK2; the one JAK2-dependent covalent modification reported is dampening rather than activating.

### Excluded references
- PMID 17474147 (DOI: 10.1002/pmic.200601006): high-throughput SH3-domain peptide-array interactome screen covering GRB2 among twelve domains, with validation focused on PLCgamma1 and HPK1. The abstract makes no JAK2-specific functional or binding claim, so it is proteome-scale prediction/screening rather than evidence for this edge.

### Open questions for researcher judgment
- Whether the Boolean GRB2 node is intended to mean "GRB2 recruited into an active receptor complex"; even under that permissive reading, the JAK2 association evidence comes from cytokine receptor systems not present in this model.
- Whether a JAK2 -| GRB2 inhibitory edge is worth considering instead; this report does not recommend it, since the evidence is single-context (prolactin, mammary epithelium) and would introduce a negative feedback not otherwise supported here.
- Abstract-level access only for all five references; no full text was retrieved.

```yaml
{
  "verdict": "contradicted",
  "interaction_type": "binding",
  "confidence": "medium",
  "supporting_pmids": ["7500025", "8536716", "8950973", "19273609"],
  "excluded_pmids": ["17474147"],
  "edge": ["JAK2", "stimulation", "GRB2"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
