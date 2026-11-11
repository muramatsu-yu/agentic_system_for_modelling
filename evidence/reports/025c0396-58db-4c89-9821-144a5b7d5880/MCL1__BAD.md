## Edge: MCL1 -> BAD

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** medium

### Evidence summary
All 4 linked references were reviewed at abstract level, plus two cross-edge references from the BAD -> BCL2 set (15694340, 7834748); no search was performed. The database record reflects physical binding only. Yeast two-hybrid studies with a non-phosphorylatable or underphosphorylated BAD mutant detected MCL1-BAD binding (10579309, 11483855), while wild-type BAD bound only selected partners (11483855). Quantitative affinity measurements found no BAD binding to MCL1 (15694340), and the original BAD-cloning study found no BAD-MCL1 dimerisation (7834748). No reference shows a causal regulation of BAD by MCL1 in the stated direction. Where BH3-protein/MCL1 binding does occur, the functional direction described in the literature is the BH3-only protein neutralising the anti-apoptotic protein, not the reverse. Proposed sign for the model: none (remove edge). Directness: no causal regulation identified; the record is a weak, contested binding annotation.

### Supporting evidence
- PMID 15694340 (DOI: 10.1016/j.molcel.2004.12.030): Biosensor affinity measurements of BH3 peptides against five BCL2-like proteins, plus mouse/human cell assays. BAD binds BCL2, BCL-XL and BCL-W tightly but does not bind MCL1. Direct quantitative evidence against a BAD-MCL1 interaction.
- PMID 7834748 (DOI: 10.1016/0092-8674(95)90411-5): Yeast two-hybrid, lambda cloning and mammalian cells. BAD selectively dimerised with BCL-XL and BCL2 but not with MCL1. Evidence against binding.
- PMID 10579309 (DOI: 10.1210/endo.140.12.7171): Rat ovary cDNA library, yeast two-hybrid. An MCL1 ortholog was isolated as a binder of a BAD mutant that cannot bind 14-3-3 (hypophosphorylated mimic); MCL1 otherwise preferred other pro-apoptotic partners. Binding only, in yeast, with mutant bait; no causal direction or functional sign. Supports the binding-only character of the database record.
- PMID 11483855 (DOI: 10.1023/a:1011319901057): Yeast two-hybrid and recombinant proteins. Wild-type BAD bound only selected anti-apoptotic proteins, whereas an underphosphorylated BAD mutant bound all tested, MCL1 included. Binding only, with no MCL1 -> BAD functional readout. Supports the binding-only character of the record.

### Conflicting or context-specific evidence
- The binding evidence itself conflicts: positive in yeast two-hybrid with mutant BAD (10579309, 11483855), negative in quantitative affinity and mammalian assays (15694340, 7834748). Even if some binding occurred, it would describe sequestration, not MCL1 regulating BAD activity in a signalling sense.
- MCL1 is the main anti-apoptotic partner of NOXA and BIM rather than BAD (15694340). In ALK-positive NSCLC, MCL1's anti-apoptotic role would be better captured through those partners or a downstream apoptosis readout than through BAD.

### Excluded references
- PMID 11571294 (DOI: 10.1074/jbc.M106386200): TNF-induced BAX-BAK interaction and adenovirus E1B 19K. Off-topic; no MCL1-BAD data in the abstract.
- PMID 10837489 (DOI: 10.1074/jbc.M909826199): characterises the pro-apoptotic MCL1-S splice variant and its dimerisation with MCL1-L. Off-topic for BAD.

### Open questions for researcher judgment
- If the model has an apoptosis readout, should MCL1 feed it directly (e.g. MCL1 -| apoptosis or MCL1 -| BAX/BAK, if those nodes exist) rather than through BAD? That would be a separate topology decision requiring its own candidate-edge review.
- The OmniPath "bimodal" sign likely comes from mixed binding annotations. No signed mechanistic source was found.

```yaml
{"verdict": "contradicted", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["15694340", "7834748", "10579309", "11483855"], "excluded_pmids": ["11571294", "10837489"], "edge": ["MCL1", "bimodal", "BAD"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
