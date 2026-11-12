## Edge: BCL2 -> MYC

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** low

Review scope: literal OmniPath edge [BCL2, stimulation, MYC] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. The single unique linked reference was retrieved and reviewed; it is also linked to MYC -| MAPK1 in this cluster. No search_articles call was made, because the linked reference does resolve direction and sign for the specific mechanism it reports. Access was abstract/metadata-level only; no full text was read. Source: PubMed.

### Evidence summary
The single linked reference does describe a causal effect running from Bcl2 to c-Myc, but a strictly conditional, post-translational one: in human lung cancer cells treated with the tobacco carcinogen NNK, ERK1/2 and PKCalpha phosphorylate Bcl2 at Ser70, and Ser70-phosphorylated Bcl2 interacts directly with c-Myc in the nucleus and on the outer mitochondrial membrane, significantly extending c-Myc protein half-life and cooperating with it to promote survival and proliferation [15210690]. So the stated direction is not a misreading: Bcl2 stabilises c-Myc protein. But the effect requires prior Bcl2 Ser70 phosphorylation (itself ERK/PKCalpha-dependent) and acts on pre-existing c-Myc protein; unphosphorylated Bcl2 is not shown to stabilise c-Myc, and Bcl2 is not shown to induce MYC expression. Evidence is one study, abstract-level. Proposed sign for the model: activation (protein stabilisation), if retained. Directness: direct — a physical Bcl2-c-Myc interaction with increased c-Myc half-life; but strictly conditional on the Ser70 phosphorylation event, so the functional path is ERK/PKCalpha -> Bcl2(pSer70) -> c-Myc stability. Boolean role: amplifying/permissive, not sufficient — Bcl2 alone cannot turn MYC ON; it prolongs MYC when MYC and active ERK/PKCalpha are already present.

### Supporting evidence
- PMID 15210690 (DOI: 10.1074/jbc.M404056200): Human lung cancer cell lines (including small-cell lung carcinoma lines per MeSH) stimulated with NNK; co-immunoprecipitation, phospho-site mapping, pharmacological inhibition (PD98059, staurosporine), RNA interference and half-life measurement; experimental. NNK stimulates Bcl2 Ser70 and c-Myc Thr58/Ser62 phosphorylation via ERK1/2 and PKCalpha; Ser70-phosphorylated Bcl2 interacts directly with c-Myc and significantly enhances c-Myc protein half-life, with the pair cooperating to drive survival and proliferation. Direct evidence for the stated direction and a positive sign, in a lung cancer context, but conditional on the phosphorylation state of Bcl2.

### Conflicting or context-specific evidence
- The effect is a post-translational stabilisation, not transcriptional induction; a Boolean "BCL2 activates MYC" edge overstates it unless the MYC node explicitly represents MYC protein activity and the rule keeps BCL2 as a non-sufficient, AND-type contributor.
- The stabilisation is conditional on Bcl2 Ser70 phosphorylation driven by ERK1/2 and PKCalpha. Since ERK is already upstream of MYC in this model, adding this edge can create a redundant or reinforcing positive path from ERK to MYC; under OR-combination the BCL2 -> MYC input could keep MYC ON when the ERK arm is pharmacologically shut off (for example under ALK TKI), which would be an artefact of dropping the Ser70 condition.
- The model already contains MYC -| BCL2. Combined with this edge the pair forms a negative loop rather than a latch, which limits but does not remove the dynamic risk noted above.
- Context is carcinogen-stimulated lung cancer cells, which is tissue-matched (lung) but not ALK-fusion-driven; no ALK-positive adenocarcinoma data were retrieved. Single-study, abstract-level support is why confidence is low.

### Excluded references
- None.

### Open questions for researcher judgment
- Whether the model should represent conditional protein stabilisation at all; if not, the cleanest option is to drop this edge as database-default and keep MYC driven by its canonical upstream signalling inputs.
- If retained, whether to AND-gate BCL2 with an ERK/PKC-active condition so that the Ser70 requirement is not silently discarded.
- Whether independent replication exists outside the NNK/lung cancer setting; this was not searched, since the single linked reference resolved direction and sign for the reported mechanism.

```yaml
{"verdict": "context-dependent", "interaction_type": "activation", "confidence": "low", "supporting_pmids": ["15210690"], "excluded_pmids": [], "edge": ["BCL2", "stimulation", "MYC"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
