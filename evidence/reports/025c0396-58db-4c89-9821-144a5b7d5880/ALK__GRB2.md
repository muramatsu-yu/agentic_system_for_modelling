## Edge: ALK -> GRB2

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

### Evidence summary
Category: RESOLVED-AFTER-SEARCH. The linked experimental reference (20554525) shows that active NPM-ALK, but not kinase-dead ALK, binds GRB2 at several sites and tyrosine-phosphorylates it, and that GRB2 is needed for NPM-ALK downstream signalling and lymphoma cell growth. That settles existence, direction (ALK to GRB2) and a positive sign, but only in the NPM-ALK lymphoma setting. One search added evidence from ALK-fusion/EML4-ALK cells. These studies show that the fusion forms cytoplasmic granules that concentrate GRB2/SOS1 and activate RAS without a membrane (33848463), and that EML4-ALK assemblies hold on to GRB2 and SOS1 (39488530). Together this supports a stimulatory ALK -> GRB2 edge feeding GRB2 -> SOS1 -> RAS. Mechanistically the edge is adaptor recruitment/binding plus phosphorylation, which a Boolean model abstracts as activation. Only abstracts were reviewed.

### Supporting evidence
- PMID 20554525 (DOI: 10.1074/jbc.M110.116327): Human ALCL cell lines and transfected cells; NPM-ALK fusion (not EML4-ALK); experimental (co-IP, mutagenesis, shRNA). Active but not kinase-dead NPM-ALK bound GRB2 and phosphorylated it on Tyr160. Binding used several NPM-ALK regions (Tyr152-156, Tyr567, Pro415-417). GRB2 knockdown reduced NPM-ALK-driven SHP2 phosphorylation and ALCL growth. Direct physical interaction; positive functional sign.
- PMID 33848463 (DOI: 10.1016/j.cell.2021.03.031): Human cells (HEK293 and cancer models) expressing RTK fusion oncoproteins, including ALK fusions; experimental. The cytoplasmic fusions form membraneless granules that concentrate GRB2/SOS1 and activate RAS/MAPK. Granule formation was needed for oncogenic RAS output. Direct recruitment; positive sign toward RAS. The abstract does not name the EML4-ALK variant.
- PMID 39488530 (DOI: 10.1038/s41467-024-53451-7): Human EML4-ALK-driven cancer cells (NSCLC-relevant); optogenetics and live-cell imaging. EML4-ALK condensates hold GRB2 and SOS1 and support oncogenic signalling. ALK inhibition releases these adapters. Direct recruitment of GRB2 by EML4-ALK. The abstract does not name the variant.

### Conflicting or context-specific evidence
- Holding GRB2/SOS1 in EML4-ALK assemblies (39488530) also dampens signalling from transmembrane RTKs. After ALK-TKI treatment, released GRB2/SOS1 can restart RTK-driven ERK signalling. So the positive ALK -> GRB2 sign applies to fusion-driven signalling. It does not mean GRB2 activity elsewhere in the cell rises.
- The best mechanistic mapping of binding sites is in NPM-ALK, not EML4-ALK v1. The abstracts reviewed do not name the EML4-ALK variant (v1 vs v3) used.

### Excluded references
- PMID 17145710 (DOI: 10.1093/nar/gkl958): IntAct database resource paper. It holds no edge-specific experimental content and is only the database provenance.
- PMID 29505033 (DOI: 10.1038/nm.4497): ALK-rearranged NSCLC patient-derived cells. It addresses SHP2 as a resistance node downstream of bypass RTKs and does not test ALK-GRB2 coupling, so it is indirect for this edge.

### Open questions for researcher judgment
- The abstract of 20554525 does not say whether GRB2 Tyr160 phosphorylation itself boosts or limits GRB2 adaptor function. The positive sign rests on GRB2 being required for downstream signalling, not on that phosphosite.
- Should the model also represent sequestration of GRB2/SOS1 away from other RTKs (relevant to TKI tolerance)? This needs extra topology and a separate decision.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["20554525", "33848463", "39488530"], "excluded_pmids": ["17145710", "29505033"], "edge": ["ALK", "undefined", "GRB2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
