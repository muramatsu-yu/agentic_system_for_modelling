## Edge: NEK9 -> NEK7

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Database-edge review. Literal queued edge: [NEK9, stimulation, NEK7]. Eight reference PMIDs were supplied with the edge; most are large-scale proteomics resources or reviews and are excluded below. Source access: full text for Pashley 2024 and Papageorgiou 2024; abstract only for the remainder.

### Evidence summary
The NEK9 -> NEK7 relation is a classical, biochemically defined kinase cascade: NEK9 (Nercc1) binds the short non-catalytic tails of NEK6 and NEK7 and directly phosphorylates the activation-loop serine, activating the downstream kinase roughly 20-25 fold in vitro, with NEK6 activity and activation-loop phosphorylation rising in mitosis. The relation is reused, with the same polarity, in the EML4-ALK V3 context: both recent full-text papers treat NEK9 as upstream of NEK7 within the V3-NEK9-NEK7 complex on interphase microtubules, and NEK7 activity is required for the V3 phenotypes. The edge therefore exists, the direction NEK9 -> NEK7 is correct, and the sign is activation. The main contextual caveat is timing: the canonical activation is a G2/M event, whereas the model uses it in interphase, where it is claimed to be mis-timed by the fusion scaffold.
Proposed sign for the model: activation.
Directness: direct — in vitro phosphorylation of recombinant NEK7 by NEK9 at the activation-loop site.
Variant specificity: generic (cell-cycle kinase cascade, not EML4-ALK-specific).
Status in V1 base model: active as a generic cascade, but with no V3 scaffold the upstream input to NEK9 is absent in V1, so the cascade carries no fusion-driven signal.

### Supporting evidence
- PMID 12840024 (DOI: 10.1074/jbc.M303663200): human and mouse cell lines plus recombinant protein biochemistry; experimental. Nercc1/NEK9 binds the C-terminal non-catalytic tails of NEK6 and NEK7; an activated NEK9 mutant stimulates NEK6 activation-loop phosphorylation (Ser206) in cells, and NEK9 directly phosphorylates bacterially expressed NEK6 at Ser206 in vitro with 20-25 fold activation, activating NEK7 similarly. NEK6 abundance and activity increase in mitosis. Direct; establishes existence, direction and activating sign.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): human bronchial epithelial and NSCLC lines; experimental; full text. States and relies on NEK9 being upstream of NEK7 and NEK6 at the G2/M transition, and shows that in EML4-ALK V3 cells NEK7 is the kinase whose depletion removes Eg5 from interphase microtubules and shortens cells. Supports the cascade polarity in the modelled disease context.
- PMID 39682703 (DOI: 10.3390/cells13231954): human Beas-2B, U2OS and HeLa cells; experimental; full text. Uses the NEK9 -> NEK6/NEK7 activation relation as the mechanistic basis for the complex, and shows with constitutively active and kinase-dead NEK7 that NEK7 activity is the effector arm downstream of the V3-NEK9-NEK7 assembly. Supports direction and sign in interphase.

### Conflicting or context-specific evidence
- PMID 39682703 (DOI: 10.3390/cells13231954): caveat from the same study. After relocating V3 to mitochondria, NEK9 moved to the cytoplasm while most NEK7 stayed with V3, which the authors describe as the first indication of a NEK9-independent NEK7-V3 interaction. NEK7 recruitment is therefore not strictly NEK9-dependent, even though its activation is attributed to NEK9.
- Timing: the biochemical activation is defined at G2/M. Its use as a constitutive interphase edge depends on the fusion-scaffold hypothesis of untimely NEK7 activation, which has not been confirmed with direct NEK7 kinase-activity measurements in V3 cells.
- NEK6 and NEK7 are 76% identical in their catalytic domains and are frequently not separated experimentally; some cascade results attributed to NEK7 were obtained with NEK6.

### Excluded references
- PMID 18452278 (DOI: 10.1021/pr800147u): phosphoproteomics method paper (motif-specific phosphopeptide sampling, HeLa/HEK nuclear extracts); provides site observations at best, no NEK9-NEK7 causal test. Off-topic for this edge.
- PMID 18691976 (DOI: 10.1016/j.molcel.2008.07.007): kinase-selective quantitative phosphoproteomics across the cell cycle; catalogues kinase phosphosites, does not test NEK9 -> NEK7. Off-topic.
- PMID 19369195 (DOI: 10.1074/mcp.M800588-MCP200): large-scale kinome affinity proteomics; expression and phosphosite survey only. Off-topic.
- PMID 20562859 (DOI: 10.1038/nature09204): human autophagy interaction network by affinity-purification mass spectrometry; co-purification evidence unrelated to NEK9-NEK7 regulation. Off-topic.
- PMID 32707033 (DOI: 10.1016/j.molcel.2020.07.001): proteome-scale kinase interaction network; physical association data without direction or sign for this pair. Insufficient for a signed edge.
- PMID 33961781 (DOI: 10.1016/j.cell.2021.04.011): BioPlex 3.0 affinity-purification interactome in 293T and HCT116 cells; physical interaction resource, no mechanism, direction or sign. Insufficient for a signed edge.
- PMID 32294979 (DOI: 10.3390/molecules25081778): review of the NEK family in human disease; background only, no primary data.

### Open questions for researcher judgment
- Should the model distinguish NEK7 recruitment (partly NEK9-independent) from NEK7 activation (NEK9-dependent)? A single Boolean edge merges them.
- Should NEK6 be represented in parallel with NEK7, given the shared activation mechanism and shared Eg5 site? A separate candidate report exists for NEK6 in this session.

```yaml
{"verdict":"supported","interaction_type":"activation","confidence":"high","supporting_pmids":["12840024","38458397","39682703"],"excluded_pmids":["18452278","18691976","19369195","20562859","32707033","33961781","32294979"],"edge":["NEK9","stimulation","NEK7"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
