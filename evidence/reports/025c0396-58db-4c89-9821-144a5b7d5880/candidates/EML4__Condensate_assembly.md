## Edge: EML4 -> Condensate_assembly

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Candidate edge (manual non-gene node): [EML4, candidate, Condensate_assembly]. Claim under review: the EML4 moiety of the fusion (coiled-coil trimerisation domain, plus the partial TAPE/HELP region present in variant 1) is required for formation of the membraneless cytoplasmic EML4-ALK granule/foci compartment that concentrates GRB2/SOS1.

Source access: full text (PubMed Central) was read for 33848463, 34661367 and 39488530. No searches were needed for this edge; the three supplied primary studies address it directly with structure-function mutants. The review 37149843 was read at abstract level only and is recorded as background.

### Evidence summary
Three independent primary studies agree that the EML4 portion of the fusion provides the self-association scaffold without which no cytoplasmic granule forms. Deletion of the EML4 trimerisation domain or of the HELP motif inside the truncated TAPE domain converts EML4-ALK from a punctate to a diffuse cytosolic distribution and abolishes granule-dependent RAS/MAPK output (33848463, results on granule determinants and on forced clustering); the same trimerisation-domain deletion serves as a condensate-deficient control in the sequestration study (39488530, results on active assemblies and sequestration). Critically, 33848463 also shows the trimerisation domain alone is not sufficient: variant 5 retains it and still self-associates in co-immunoprecipitation, yet forms no visible higher-order granules and signals weakly, so EML4 contributes both a trimerisation module and additional TAPE-derived interaction surfaces. 34661367 independently shows that replacing the ALK kinase domain with an inducibly dimerising GyrB module on the EML4 N-terminal fragment suffices to drive foci, i.e. foci arise from a stoichiometric mismatch between the trimeric EML4 region and a dimerising partner domain, and that EML4 sub-regions (12N blade, blade 5) tune foci versus microtubule localisation in V1. V1 specifically forms foci endogenously in H3122 cells and on expression in Beas2B/HEK293 (34661367, 33848463) and in STE-1 and patient-derived V1 lines (39488530).
Proposed sign for the model: activation.
Directness: direct — EML4-moiety deletions inside the fusion change granule formation while the fusion protein is still expressed.
Role in Boolean rule: necessary (AND).

### Supporting evidence
- PMID 33848463 (DOI: 10.1016/j.cell.2021.03.031): human; non-transformed bronchial epithelial Beas2B, patient-derived EML4-ALK V1 lung adenocarcinoma H3122, HEK293T; experimental structure-function study (live imaging, structured illumination, FRAP, fractionation, RAS-GTP pulldowns, forced-clustering HOtag). Section "Protein granule formation by EML4-ALK is critical for RAS/MAPK signaling": deleting the EML4 trimerisation domain or the HELP motif gives diffuse cytosolic fusion protein, no granules, loss of ALK transphosphorylation and GRB2 association, and impaired RAS/MAPK. Section "Higher-order protein granule formation is functionally distinct from lower-order multimerization": variant 5 keeps the trimerisation domain, still self-associates, but forms no granules and signals less, so that domain is necessary but not sufficient. Variant 1 is the primary construct. Direct; activation.
- PMID 34661367 (DOI: 10.15252/embr.202153693): human; HEK293 transfected with YFP-EML4-ALK V1/V3, doxycycline-inducible Beas2B V1/V3, patient-derived H3122 (V1) and H2228 (V3); experimental imaging, FRAP, deletion mutants, chemically induced dimerisation. Sections "EML4-ALK V3 forms dynamic cytoplasmic foci while V1 foci are static" and "Dimerisation drives cytoplasmic foci formation": the isolated ALK region (residues 1058-1620) produces almost no foci, whereas V1 and V3 give tens of foci per cell; an EML4(1-222)-GyrB fusion forms abundant foci only when GyrB is chemically dimerised, showing the trimeric EML4 region supplies the cross-linking valency. The V1 deletion-mutant section shows the 12N blade and blade 5 regions of the partial TAPE domain, present only in V1, determine whether inactive V1 disperses or forms foci and prevent microtubule binding. V1 explicitly characterised. Direct; activation.
- PMID 39488530 (DOI: 10.1038/s41467-024-53451-7): human; STE-1 and H3122 (endogenous V1), Beas2B with endogenously tagged GRB2/SOS1, two patient-derived V1 lines; optogenetics, live imaging, co-immunoprecipitation. Section "Active EML4-ALK assemblies suppress EGFR through sequestration of RTK effectors": the trimerisation-domain deletion mutant is described as failing to form condensates, does not raise basal ERK and does not suppress EGF responses, confirming the requirement in a second laboratory in the V1 context. Section "Adapter sequestration and signal suppression is a common property of EML4-ALK variants": V1, V2 and V3 all form cytoplasmic condensates in Beas2B. Direct; activation.

### Conflicting or context-specific evidence
- Sufficiency versus necessity: the EML4 trimerisation domain is necessary but not sufficient on its own (variant 5 data, 33848463). In the model this matters only if an EML4-present/ALK-absent state is reachable; in a V1 fusion cell both moieties are constitutively present.
- Biophysical state differs by variant: V1 foci are static and solid-like (poor FRAP recovery, resistant to 1,6-hexanediol) while V3 foci are liquid-like and hexanediol-sensitive (34661367; FRAP in 33848463). Correspondingly, hexanediol dissolution lowered downstream phosphorylation in V3 but barely affected V1 signalling (34661367), so assembly and signalling output are not perfectly coupled in V1 at short timescales.
- Node semantics: EML4 and ALK are two nodes standing for one polypeptide, so this edge encodes an intramolecular structural requirement rather than a regulated intermolecular interaction.

### Excluded references
- PMID 37149843 (DOI: 10.1002/1878-0261.13446): review of EML4-ALK variant biology and drug resistance; abstract-level only. Consistent background (variants form compartments with distinct physical properties; the partial beta-propeller of V1 confers solid-like behaviour and Hsp90 dependence) but not a primary test of the EML4 requirement, which primary studies already cover.

### Open questions for researcher judgment
- Whether the Boolean node should represent granule presence or signalling-competent assembly; in V1 these can dissociate (hexanediol experiment).
- Whether the trimerisation-necessary / TAPE-also-needed distinction should be represented at all, given a single EML4 node for the V1 moiety.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["33848463", "34661367", "39488530"], "excluded_pmids": ["37149843"], "edge": ["EML4", "candidate", "Condensate_assembly"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
