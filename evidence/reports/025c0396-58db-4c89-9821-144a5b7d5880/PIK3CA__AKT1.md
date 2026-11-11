## Edge: PIK3CA -> AKT1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

### Evidence summary
Category: RESOLVED-FROM-LINKED. Among the linked database references, three experimental studies agree that PI3K activity promotes Akt phosphorylation/activation through PIP3 (16787925, 19117013, 21041639). None of the linked references shows PI3K inhibiting Akt, so the "bimodal" label has no support in these abstracts and is most likely a database annotation artifact. The sign resolves to activation. One context search, run before the linked references had been assessed, added an EML4-ALK NSCLC case in which an activating PIK3CA mutation was interpreted as constitutively turning on PI3K-Akt downstream of ALK (34130229). Limitations: the evidence works at the level of generic class I PI3K rather than the p110alpha isoform specifically, and the effect is biochemically indirect (via PIP3 and PDK1). Only abstracts were reviewed.

### Supporting evidence
- PMID 16787925 (DOI: 10.1074/jbc.M600987200): Human umbilical vein endothelial cells, VEGF stimulation; experimental (Gab1 mutants, PTEN overexpression, PI3K inhibitors). Blocking Gab1-dependent PI3K recruitment lowered PIP3 and stopped Akt phosphorylation. PI3K -> Akt is positive. Isoform not specified; indirect through PIP3.
- PMID 19117013 (DOI: 10.1002/jcp.21684): Mouse skeletal muscle and cell lines; experimental (immunoprecipitation, wortmannin, purified G-beta-gamma). Laminin/G-beta-gamma-driven PI3K activation led to Akt phosphorylation and activation. Positive sign; not NSCLC, isoform not specified.
- PMID 21041639 (DOI: 10.1073/pnas.1004522107): Human tumour cell lines and mouse xenografts; experimental (small-molecule antagonists of PIP3 binding to PH domains). Blocking PIP3 binding to the Akt and PDK1 PH domains suppressed PI3K-PDK1-Akt signalling. This confirms the PI3K product (PIP3) as a required positive input to Akt. Mechanistic, indirect for PIK3CA.
- PMID 34130229 (DOI: 10.1016/j.cancergen.2021.05.010): Human ALK-positive lung cancer (EML4-ALK variant 3, not v1); autopsy case report with NGS. A co-occurring activating PIK3CA E542K mutation was interpreted as constitutively activating PI3K-Akt downstream of ALK and causing primary ALK-TKI resistance. Disease-context support for a positive PIK3CA -> AKT sign, but inferential (no direct Akt measurement in the abstract).

### Conflicting or context-specific evidence
- No linked or retrieved abstract reports an inhibitory PIK3CA -> AKT1 effect. The "bimodal" annotation could not be traced to any specific finding in these references.
- In ALK-rearranged NSCLC, PI3K-AKT reactivation after ALK inhibition has been tied to the PI3K-beta isoform (36423211, excluded below). The p110alpha contribution in EML4-ALK v1 cells is therefore not established by this evidence set.

### Excluded references
- PMID 21816939 (DOI: 10.1164/rccm.201103-0447OC): Mouse lung injury and human pulmonary endothelial cells. It addresses GADD45a/TRAF6/UCHL1 control of Akt ubiquitination and stability, not PI3K; off-topic for the PIK3CA -> AKT1 sign.
- PMID 25793261 (DOI: 10.1371/journal.pone.0119872): Human glioblastoma cells, IL-22 stimulation. It reports raised phospho-Akt and names PI3K/Akt among survival pathways, but the abstract does not causally test PI3K -> Akt; abstract insufficient.
- PMID 36423211 (DOI: 10.1002/1878-0261.13342): ALK-rearranged NSCLC patient-derived cultures. Relevant context, but it concerns PI3K-beta (PIK3CB), not PIK3CA, so it is off-target for this isoform-specific edge.
- PMID 35159046 (DOI: 10.3390/cancers14030779): EML4-ALK v1 and v3 cells. Combined treatment blocked PI3K/AKT signalling, but the abstract does not test PIK3CA -> AKT1; abstract insufficient.

### Open questions for researcher judgment
- Is a generic class I PI3K -> AKT activation an acceptable basis for a PIK3CA-specific node in an EML4-ALK v1 model, given that PI3K-beta may dominate in some ALK-rearranged settings?
- The edge is biochemically indirect (PIP3, PDK1, mTORC2). Whether to keep it as a direct Boolean activation is a modelling-abstraction decision.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["16787925", "19117013", "21041639", "34130229"], "excluded_pmids": ["21816939", "25793261", "36423211", "35159046"], "edge": ["PIK3CA", "bimodal", "AKT1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
