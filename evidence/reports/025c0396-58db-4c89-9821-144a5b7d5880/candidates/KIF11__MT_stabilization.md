## Edge: KIF11 -> MT_stabilization

**Verdict:** insufficient evidence
**Interaction type:** activation
**Confidence:** low

Candidate-edge review (manual node cluster MT_stabilization / NEK9-NEK7-Eg5 axis). Literal queued edge: [KIF11, candidate, MT_stabilization]. Claim under test: Eg5/KIF11 is required for microtubule stabilisation, as opposed to being required only for the elongated/mesenchymal morphology. Source access: full text for Pashley 2024 and Papageorgiou 2024; abstract only for Freixo 2018 and O'Regan 2020.

### Evidence summary
In EML4-ALK V3 cells the tested Eg5 readout is morphology, not stabilisation. Pashley 2024 (full text) shows Eg5 is recruited to interphase microtubules in V3 but not V1 cells, that this recruitment depends on NEK7 and on the NEK7 site S1033, and that two chemically opposite Eg5 inhibitors (the L5 inhibitor filanesib, which weakens Eg5-microtubule binding, and the rigor inhibitor BRD9876, which locks Eg5 on microtubules and is itself microtubule-stabilising) both shorten V3 cells. Because a microtubule-stabilising rigor inhibitor reverses the morphology, the morphology phenotype requires Eg5 motor movement and cannot be equated with stabilisation; the same authors explicitly flag whether Eg5 phosphorylation contributes to microtubule stabilisation as an open question. The only positive evidence that Eg5 stabilises microtubules comes from differentiating neurons, where Eg5 limits retrograde microtubule polymerisation through microtubule stabilisation independently of its motor activity. No experiment in EML4-ALK cells measures acetylated tubulin or nocodazole resistance after Eg5 depletion or inhibition.
Proposed sign for the model: none (do not wire KIF11 -> MT_stabilization). If a KIF11 output is wanted, wire KIF11 to the morphology/migration readout instead, which is what the EML4-ALK data actually support.
Directness: unresolved for the modelled context; direct but in a different cell type (neuronal dendrites).
Variant specificity: V3-specific for interphase Eg5 recruitment; the Eg5 microtubule-stabilising property, where shown, is generic.
Status in V1 base model: omit — Eg5 is not on interphase microtubules in V1 cells, and the edge is unsupported even in V3.

### Supporting evidence
- PMID 29899413 (DOI: 10.1038/s41467-018-04706-7): mouse and rat neurons plus cell lines; experimental; abstract only. Eg5/KIF11, accumulated on distal dendritic microtubules after NEK7 phosphorylation, limits retrograde microtubule polymerisation through microtubule stabilisation, and does so independently of its motor activity. Direct evidence that Eg5 can stabilise microtubules, but in post-mitotic neurons rather than ALK-positive NSCLC.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): human H3122 (V1), H2228 (V3) and isogenic BEAS-2B:V1/V3 cells; experimental; full text. Eg5 is recruited to interphase microtubules in V3 but not V1 or parental cells (independently of total Eg5 levels); NEK7 depletion reduces that recruitment and shortens cells; Eg5-S1033D rescues cell length after NEK7 depletion and lengthens V1 cells, while S1033A shortens V3 cells. Both the L5 and the rigor Eg5 inhibitor shorten V3 but not V1 cells. Supports KIF11 -> morphology; the authors leave the stabilisation question open, and the rigor-inhibitor result argues against reading morphology as stabilisation.

### Conflicting or context-specific evidence
- PMID 39682703 (DOI: 10.3390/cells13231954): full text; reviewed and not counted as support for this edge. Eg5 co-localises with V3 on interphase microtubules and leaves them when V3 is displaced, and the enhanced migration phenotype was reported to be independent of Eg5 phosphorylation. Eg5 therefore appears to be one of several NEK7 substrates, carrying morphology but not the whole phenotype.
- PMID 32184261 (DOI: 10.1242/jcs.241505): abstract only; reviewed and not counted as support. Attributes V3-driven microtubule stabilisation to NEK9 and NEK7 without naming Eg5 as the effector, so the stabilisation branch downstream of NEK7 is not assigned to Eg5 by its original authors.
- Direction of the Eg5 effect is inhibitor-class dependent: locking Eg5 on microtubules (stabilising) and weakening its microtubule binding (destabilising) have the same morphological consequence, which no single-sign Boolean edge to a stabilisation node can represent.

### Excluded references
- none

### Open questions for researcher judgment
- Would the model be better served by a morphology/mesenchymal readout node fed by KIF11, leaving MT_stabilization fed by the NEK arm only?
- Does any unpublished or full-text figure in the 2020 study measure acetylated tubulin after Eg5 inhibition? The retrieved abstract does not, and the PMC full text was unavailable.
- The neuronal result involves motor-activity-independent stabilisation, whereas the NSCLC morphology result requires motor activity; whether both modes operate in V3 cells is unknown.

```yaml
{"verdict":"insufficient evidence","interaction_type":"activation","confidence":"low","supporting_pmids":["29899413","38458397"],"excluded_pmids":[],"edge":["KIF11","candidate","MT_stabilization"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
