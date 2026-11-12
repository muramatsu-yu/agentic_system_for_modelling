## Edge: EML4 -> NEK9

**Verdict:** context-dependent
**Interaction type:** binding
**Confidence:** high

Candidate-edge review (manual node cluster MT_stabilization / NEK9-NEK7-Eg5 axis). Literal queued edge: [EML4, candidate, NEK9]. Source access: full text obtained for Papageorgiou 2024 (PMC11639804) and Pashley 2024 (PMC11061729); the PMC7240300 record for O'Regan 2020 returned an empty full-text body, so only its abstract was available; Sampson 2021 and Richards 2015 were abstract only.

### Evidence summary
The microtubule-binding N-terminal region contributed by the EML4 partner is what brings NEK9 (and NEK7) onto interphase microtubules; the fusion is the scaffold and NEK9 is downstream of it. O'Regan 2020 reports that EML4-ALK V3 recruits NEK9 and NEK7 to microtubules via the N-terminal EML4 microtubule-binding region, independently of ALK catalytic activity (abstract only). Papageorgiou 2024 supplies the directional test in full text: rapamycin-triggered "knocksideways" relocation of FKBP-tagged V3 from microtubules to mitochondria, and phosphomimetic V3 mutants with reduced microtubule affinity, both release NEK9 from microtubules (Manders coefficient falls from ~0.6 to ~0.4, parental ~0.45), send NEK9 to the cytoplasm and abolish the V3-NEK9 co-immunoprecipitation. Microtubule binding requires the EML4 trimerisation domain plus the adjacent basic region (Richards 2015), and among common variants only V3 presents that module in a microtubule-competent configuration; V1 carries both elements but its partial TAPE domain keeps it off interphase microtubules (Pashley 2024) and it does not move onto microtubules even under ceritinib or lorlatinib, which do relocalise V3 (Sampson 2021). What is demonstrated is recruitment/complex assembly plus loss of the complex when the fusion leaves microtubules; constitutive activation of NEK9 within the complex is the authors' stated hypothesis, not a measured kinase-activity result.
Proposed sign for the model: activation (the EML4 node, gated on V3-type microtubule association, turns the NEK9 arm ON; the demonstrated molecular event is recruitment/binding).
Directness: direct — physical complex shown by co-immunoprecipitation and co-localisation and dependent on the EML4 microtubule-binding region, with no required intermediate.
Variant specificity: V3-specific for the recruitment step (the EML4 microtubule-binding module itself is generic to EML4).
Status in V1 base model: present-but-inactive — wire the edge only behind an explicit V3/microtubule-association switch; with V1 the fusion is not on interphase microtubules and NEK9 is not recruited, so this input is OFF.

### Supporting evidence
- PMID 32184261 (DOI: 10.1242/jcs.241505): human NSCLC and bronchial epithelial cell models (isogenic Beas-2B, patient-derived lines); experimental; abstract only. EML4-ALK V3 recruits NEK9 and NEK7 to microtubules via the N-terminal EML4 microtubule-binding region; constitutive NEK9 activation phenocopies the V3 morphology and migration changes in a microtubule-dependent, NEK7-dependent and ALK-activity-independent manner. Direct for recruitment and places the fusion upstream of NEK9.
- PMID 39682703 (DOI: 10.3390/cells13231954): human Beas-2B and U2OS cells; experimental; full text. Knocksideways relocation of FKBP-V3 to mitochondria and phosphomimetic V3 (S144D/S146D and S134D/S144D/S146D) both reduce V3-microtubule association; NEK9 then dissociates from microtubules, relocates to the cytoplasm, and the NEK9 co-immunoprecipitation with V3 is lost. Two independent anti-NEK9 antibodies and an inducible active-NEK9 line served as controls. Direct; establishes that NEK9 recruitment depends on the fusion being on microtubules rather than the reverse.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): human H3122 (V1), H2228 (V3) and isogenic BEAS-2B:V1/V3 lines; experimental; full text. Uses and restates the established finding that V3 but not V1 localises to interphase microtubules and assembles the V3-NEK9-NEK7 complex there, with NEK9 upstream of NEK7 and downstream effects independent of ALK catalytic activity. Supports the variant specificity of the recruitment step.
- PMID 25740311 (DOI: 10.1042/BJ20150039): human cells (HEK293, HeLa, H2228) plus crystallography; experimental; abstract only. EML self-association requires an N-terminal trimerisation domain and microtubule binding additionally requires the adjacent basic region; of the fusions tested only EML4-ALK V3 localised to microtubules, both recombinantly and in the patient-derived H2228 line. Direct for the structural basis of the EML4 microtubule-binding module.
- PMID 34661367 (DOI: 10.15252/embr.202153693): human cell models; experimental; abstract only. V1 and V3 both form cytoplasmic signalling foci; ceritinib and lorlatinib dissolve the foci and EML4-ALK V3 but not V1 relocalises to microtubules. Indirect for NEK9 but directly relevant to whether V1 can acquire the microtubule-associated state under ALK TKI.

### Conflicting or context-specific evidence
- The NEK9 recruitment step has been shown only for V3 and for overexpressed wild-type EML4; no experiment shows EML4-ALK V1 recruiting NEK9, and V1 stays off microtubules even under TKI pressure. Treating this as a constitutive EML4 -> NEK9 edge in a V1 model would overstate the evidence.
- PMID 39682703 (DOI: 10.3390/cells13231954): same study, caveat. A majority of NEK7 remained bound to V3 on mitochondria after relocation while NEK9 did not, implying a partly NEK9-independent V3-NEK7 interaction; the linear EML4 -> NEK9 -> NEK7 chain is therefore an approximation.
- Kinase-activity readouts for NEK9 inside the complex (phospho-specific antibodies, in vitro kinase assays) are named by the same authors as future work, so "activation" is inferred from phenotype rescue and from the generic NEK9 -> NEK7 cascade rather than measured in this context.

### Excluded references
- none

### Open questions for researcher judgment
- Should the V3 microtubule-association state be an explicit input node feeding EML4 -> NEK9 rather than being folded into the EML4 node, given that V1 and V3 share the EML4 N-terminal module but differ in localisation?
- Is the possible NEK9-independent NEK7 branch worth representing at this level of abstraction?
- All evidence is cell-line based (Beas-2B, U2OS, HeLa, H2228, H3122); no patient-tissue confirmation of the complex exists.

```yaml
{"verdict":"context-dependent","interaction_type":"binding","confidence":"high","supporting_pmids":["32184261","39682703","38458397","25740311","34661367"],"excluded_pmids":[],"edge":["EML4","candidate","NEK9"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
