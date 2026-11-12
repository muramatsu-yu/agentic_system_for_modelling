## Edge: PIK3CA -> STAT3

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** low

### Evidence summary
The single reference linked to this OmniPath record is a SILAC phosphoproteomic survey of isogenic PIK3CA-knockin cells reporting that oncogenic PI3K activation increases phosphorylation of a wide range of kinases and validating new AKT1 substrates such as cortactin; its abstract makes no STAT3-specific claim, so the database record is best read as a global phosphoproteomic association rather than a demonstrated PIK3CA-to-STAT3 regulation. One bounded supplementary search did find independent support that PI3K activity can drive STAT3 activation, but always through intermediates and with marked context-dependence: in PI3K-transformed murine cells and glioblastoma stem cells, STAT3 Y705 phosphorylation is PI3K-dependent and mediated by the TEC-family kinase BMX, with dominant-negative STAT3 blocking PI3K-induced transformation, while in a panel of human glioblastoma lines the ability of PI3K/AKT signalling to transactivate JAK2 and STAT3 varied by cell line. All sources were read at abstract level only. For this model the relation is therefore real in some settings but indirect, and its documented routes are either a kinase absent from the topology (BMX) or JAK2, which is already an explicit STAT3 regulator here.
Proposed sign for the model: none (remove edge).
Directness: indirect via BMX (TEC-family kinase, not a node in this model) or via PI3K/AKT-dependent transactivation of JAK2, which the model already carries as JAK2 -> STAT3.
Boolean role: amplifying/permissive, not sufficient; no source shows PI3K activity alone switching STAT3 on in the absence of a tyrosine kinase such as BMX, JAK2 or ALK.

### Supporting evidence
- PMID 22348200 (DOI: 10.1158/2159-8290.CD-11-0218): review/commentary summarising primary proteomic data; murine PI3K-transformed cells and human glioblastoma stem cells. Reports PI3K-dependent STAT3 Y705 phosphorylation mediated by the TEC kinase BMX, with dominant-negative STAT3 interfering with PI3K-induced oncogenic transformation. Supports edge existence and an activating sign, but INDIRECT (BMX-dependent) and presented as a review rather than a primary experiment.
- PMID 29729901 (DOI: 10.1016/j.canlet.2018.04.040): human glioblastoma cell lines, experimental (PTEN re-expression, RNA-seq, PI3K/AKT inhibitors). PI3K/AKT pathway activity influenced expression of YKL-40 in a manner correlated with the cells' ability to transactivate JAK2 and STAT3, with tumour-cell-specific variation. Supports a context-dependent, INDIRECT PI3K-to-STAT3 link routed through JAK2 rather than a direct PIK3CA action on STAT3.

### Conflicting or context-specific evidence
- Context mismatch: the supporting data come from murine transformed fibroblast-like cells and glioblastoma, not from epithelial lung adenocarcinoma; in growth-factor-driven epithelial cells the dominant STAT3 activators are receptor-associated tyrosine kinases (JAK2, ALK, SRC), which this model already encodes.
- Cell-line-specific variability is explicitly reported, so the edge does not hold uniformly even within one tumour type.
- Evidence that PI3K-AKT and JAK2-STAT3 act as parallel EGFR branches rather than in series (see excluded references) argues against routing STAT3 activation through PIK3CA in a receptor-driven model.
- If the sign were to be used at all, it is activation; no abstract reports PI3K inhibiting STAT3.

### Excluded references
- PMID 25247763 (DOI: 10.1038/ncomms5961): the linked OmniPath reference; SILAC phosphoproteomics of isogenic PIK3CA-knockin human cells with AKT1 substrate validation. The abstract reports broad kinase phosphorylation changes and cortactin as an AKT1 substrate, but makes no STAT3-specific claim, so it cannot establish direction or sign for this edge.
- PMID 34391444 (DOI: 10.1186/s12964-021-00758-3): human MCF-10A mammary epithelial cells; EGF-induced maspin nuclear localisation requires PI3K-AKT and JAK2-STAT3. Treats the two as parallel EGFR-downstream pathways and does not test PI3K-dependent STAT3 activation; off-topic for the specific claim.
- PMID 33982666 (DOI: 10.18632/aging.203003): human melanoma lines; TRIM14 knockdown raises PTEN and inactivates AKT and STAT3 pathways. AKT and STAT3 are treated as parallel effectors of an upstream regulator, so this does not establish a PIK3CA-to-STAT3 causal edge.

### Open questions for researcher judgment
- Whether BMX or an equivalent TEC-family kinase is expressed and relevant in ALK-positive lung adenocarcinoma; without it, the documented mechanism may not transfer to this model.
- Whether any PI3K-to-STAT3 effect that does occur in this system is already captured by the existing JAK2 -> STAT3 and ALK -> STAT3 edges, making this edge redundant rather than merely weak.
- Abstract-level access only for all sources; no full text was retrieved, and the strongest supporting item is a commentary summarising someone else's primary data.

```yaml
{
  "verdict": "context-dependent",
  "interaction_type": "activation",
  "confidence": "low",
  "supporting_pmids": ["22348200", "29729901"],
  "excluded_pmids": ["25247763", "34391444", "33982666"],
  "edge": ["PIK3CA", "stimulation", "STAT3"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
