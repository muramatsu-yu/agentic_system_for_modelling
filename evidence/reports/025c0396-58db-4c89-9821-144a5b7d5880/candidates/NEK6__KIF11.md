## Edge: NEK6 -> KIF11

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Candidate-node review (shortlist B, candidate NEK6). Literal queued edge: [NEK6, stimulation, KIF11]. Source: PubMed metadata/abstracts only.

### Evidence summary
NEK6 is constitutively associated with Eg5 (KIF11) and phosphorylates it at Ser1033 during mitosis. This site helps Eg5 accumulate at centrosomes and is needed for full mitotic function: a phosphomimetic S1033D mutant rescues Eg5 depletion almost as well as wild type, while S1033A rescues only partially. The sign is activation (functional enhancement), so the edge exists and the direction is supported. The context is mitotic and generic. In EML4-ALK V3 cells, interphase Eg5 S1033 phosphorylation has been attributed to NEK7, and V1 cells do not show this phenotype unless a phosphomimetic Eg5 is expressed.

### Supporting evidence
- PMID 19001501 (DOI: 10.1242/jcs.035360): HeLa and other mammalian cells plus Xenopus egg extracts; experimental. NEK6 bound Eg5 and phosphorylated it at several sites in vitro, including Ser1033, which is phosphorylated in vivo in mitosis (about 3% of Eg5, mainly at spindle poles). S1033A only partly rescued Eg5 depletion, while S1033D was nearly as effective as wild type. Direct; sign = activation.
- PMID 21642957 (DOI: 10.1038/emboj.2011.179): HeLa cells; experimental. The NEK6/7 site Ser1033, together with the CDK1 site Thr926, helps Eg5 accumulate at centrosomes and is needed for prophase centrosome separation downstream of PLK1 -> NEK9. Direct for site function; NEK6 and NEK7 are not separated.
- PMID 27240320 (DOI: 10.1038/ncb3369): Mouse models and mammalian cells; experimental. Docking of Dlg1-Eg5 complexes to Pten at centrosomes depended on Eg5 being phosphorylated by the NEK9-NEK6 cascade and CDK1, and was needed for symmetric bipolar spindles. Supports a functional, activating NEK6 -> Eg5 relationship in mitosis.
- PMID 35977011 (DOI: 10.1126/sciadv.abp9457): Human cells, including cells derived from a xeroderma pigmentosum patient; experimental. Confirms that NEK6 phosphorylates Eg5 at S1033, which in turn weakens the XPD-Eg5 partnership on mitotic spindles. Supports the existence of the phosphorylation; the functional consequence depends on context.

### Conflicting or context-specific evidence
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): Reviewed, not counted as support. In EML4-ALK V3 cells, Eg5 recruitment to interphase microtubules and the mesenchymal morphology depended on NEK7, and a phosphomimetic Eg5 at S1033 (the NEK7 site) rescued NEK7 depletion. Expressing Eg5-S1033D made EML4-ALK V1 cells more mesenchymal, which implies V1 cells do not normally have this phosphorylation-driven phenotype. NEK6 is not mentioned in the abstract.
- PMID 39682703 (DOI: 10.3390/cells13231954): Reviewed, not counted as support. In V3 cells, the phenotype needed a V3-NEK9-NEK7 complex on microtubules; NEK6 is not named.
- The supporting studies are mitotic. Whether the NEK6 -> KIF11 edge drives a proliferation output in the model depends on whether KIF11 is mapped to mitotic progression (generic, supported) or to V3-like interphase morphology (NEK7-specific, not V1).

### Excluded references
- PMID 22472437 (DOI: 10.1083/jcb.201108006): Review of centrosome biology; background only, no primary data in the abstract on NEK6-Eg5.
- PMID 26615533 (DOI: 10.1007/s10577-015-9501-9): Review of mitotic kinase cascades at centrosomes; background only.

### Open questions for researcher judgment
- In the current seeds KIF11 sits downstream of NEK7. Adding NEK6 would create a parallel NEK9 -> NEK6 -> KIF11 path with the same logic. Is the extra redundancy wanted?
- Under A3, what does KIF11 read out in the V1 model: mitotic spindle function (where NEK6 is relevant) or the V3 interphase phenotype (where NEK6 has not been shown)?

```yaml
{"verdict":"supported","interaction_type":"activation","confidence":"high","supporting_pmids":["19001501","21642957","27240320","35977011"],"excluded_pmids":["22472437","26615533"],"edge":["NEK6","stimulation","KIF11"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
