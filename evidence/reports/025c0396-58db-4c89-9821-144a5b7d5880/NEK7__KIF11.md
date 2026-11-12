## Edge: NEK7 -> KIF11

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Database-edge review. Literal queued edge: [NEK7, stimulation, KIF11]. Four reference PMIDs were supplied; two are off-topic or review material and are excluded below, and additional full-text evidence from the EML4-ALK literature is used. Source access: full text for Pashley 2024 and Papageorgiou 2024; abstract only for the rest.

### Evidence summary
NEK7 phosphorylates Eg5/KIF11 at S1033 — the same site used by the closely related NEK6 — and this phosphorylation governs where Eg5 accumulates on microtubules and what it does there. In differentiating neurons, NEK7 kinase activity drives dendrite growth by promoting Eg5 accumulation on distal dendritic microtubules, and an Eg5-S1033D phosphomimetic rescues NEK7 loss. In the modelled disease context, NEK7 depletion in EML4-ALK V3 cells reduces Eg5 association with interphase microtubules and shortens the cells without changing total Eg5 levels, while Eg5-S1033D (but not S1033A) restores cell length in NEK7-depleted cells, and Eg5-S1033D alone makes V1 cells longer and more mesenchymal. The edge therefore exists, the direction NEK7 -> Eg5 is well established, and the sign is activation in the sense of functional recruitment/licensing rather than motor-rate stimulation.
Proposed sign for the model: activation.
Directness: direct — Eg5 is a NEK7 substrate at S1033, with phosphomutant rescue experiments.
Variant specificity: generic for the kinase-substrate relation; V3-specific for the interphase microtubule recruitment that makes it operative in NSCLC cells (Eg5 is not on interphase microtubules in V1 or parental cells).
Status in V1 base model: present-but-inactive — the relation exists generically, but in V1 cells NEK7 is not activated on interphase microtubules and Eg5 is not recruited there; the arm becomes active only if an Eg5-S1033D-like perturbation or a V3-type input is introduced.

### Supporting evidence
- PMID 29899413 (DOI: 10.1038/s41467-018-04706-7): mouse and rat neurons plus cell lines, in vitro and in vivo; experimental; abstract only. NEK7 kinase activity is required for dendrite growth, branching and spine morphology, and acts in part by phosphorylating Eg5/KIF11 and promoting its accumulation on distal dendritic microtubules, where Eg5 stabilises microtubules independently of motor activity. Direct kinase-substrate relation with functional consequence.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): human H3122 (V1), H2228 (V3) and isogenic BEAS-2B:V1/V3 lines; experimental; full text. Eg5 is recruited to interphase microtubules in V3 but not V1 or parental cells; two independent NEK7 siRNAs reduce that recruitment and shorten cells without altering Eg5 expression; Eg5-S1033D rescues cell length after NEK7 depletion while S1033A does not, and S1033A alone shortens V3 cells. Direct and in the modelled context.
- PMID 39682703 (DOI: 10.3390/cells13231954): human Beas-2B and U2OS cells; experimental; full text. Eg5 co-localises with interphase microtubules and with V3 in V3-expressing cells and dissociates from microtubules when V3 (and with it the NEK9-NEK7 complex) is relocated to mitochondria, consistent with NEK7-dependent recruitment of Eg5 to interphase microtubules.

### Conflicting or context-specific evidence
- PMID 29276125 (DOI: 10.1016/j.cub.2017.11.046): context-specific, counted as background rather than support. Prophase Eg5 localisation and centrosome separation depend on TPX2 and on NEK9 phosphorylation of the TPX2 nuclear localisation signal, i.e. a parallel NEK9-dependent route to Eg5 localisation that does not run through NEK7 phosphorylation of Eg5. It describes the NEK9/NEK6/NEK7 module generically and does not isolate NEK7.
- PMID 39682703 (DOI: 10.3390/cells13231954): scope caveat. The enhanced migration phenotype of V3 cells was reported to be independent of Eg5 phosphorylation, so Eg5 carries only part of the NEK7 output; other NEK7 substrates are implied but unidentified.
- The NEK7 and NEK6 contributions to S1033 are hard to separate; mitotic work attributes the site mainly to NEK6, neuronal and EML4-ALK interphase work to NEK7.
- The effect of phosphorylation is on Eg5 localisation/function, not on its catalytic motor rate; "activation" in the Boolean sense should be read as "licensed and correctly localised".

### Excluded references
- PMID 26615533 (DOI: 10.1007/s10577-015-9501-9): review of mitotic kinase cascades controlling centrosome disjunction and movement; background only, no primary NEK7-Eg5 data.
- PMID 30737284 (DOI: 10.1074/jbc.RA118.006597): shows the co-chaperone UNC45A promotes NEK7 expression via the glucocorticoid receptor in breast cancer cells; concerns regulation of NEK7 itself, not NEK7 action on Eg5. Off-topic for this edge.

### Open questions for researcher judgment
- Should KIF11 in this model read out mitotic spindle function (where NEK6 and PTEN also act) or the V3-type interphase morphology (where NEK7 is the relevant kinase)? The two readings imply different incoming logic.
- If KIF11 is kept, should its downstream target be a morphology/EMT readout rather than MT_stabilization, given that the Eg5 stabilisation link is unproven in these cells?

```yaml
{"verdict":"supported","interaction_type":"activation","confidence":"high","supporting_pmids":["29899413","38458397","39682703"],"excluded_pmids":["26615533","30737284"],"edge":["NEK7","stimulation","KIF11"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
