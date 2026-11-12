## Edge: Condensate_assembly -> SOS1

**Verdict:** supported
**Interaction type:** binding
**Confidence:** high

Candidate edge (manual non-gene node): [Condensate_assembly, candidate, SOS1]. Claim under review: the EML4-ALK assembly recruits SOS1 into the granule, where the concentrated GRB2/SOS1 complex activates RAS in a lipid-membrane-independent manner; and the same recruitment sequesters SOS1 from transmembrane RTKs.

Source access: full text (PubMed Central) was read for 33848463, 34661367 and 39488530. No literature search was needed. The review 37149843 was read at abstract level only.

### Evidence summary
SOS1 recruitment into the assembly is directly documented with endogenously tagged protein and by immunofluorescence in patient-derived V1 and V3 cells, and the functional consequence — RAS activation at the granule, off the membrane — is demonstrated with cytosol-restricted RAS mutants and a RAS-GTP live reporter (33848463). Granule formation is also required for the high RAS/MAPK output: assembly-deficient EML4-ALK mutants signal poorly and forced clustering restores signalling, and variant 5, which self-associates but does not form higher-order granules, gives substantially weaker RAS/MAPK output. The sequestration arm mirrors the GRB2 case: SOS1 is held in cytoplasmic puncta, fails to translocate to the membrane on EGF, is released within minutes of ALK inhibition, and then co-precipitates far more strongly with endogenous EGFR (39488530). Foci also contain PI3K p85, PLCgamma and phospho-KIT (34661367), and granule-dependent JAK/STAT and PI3K/AKT activation was shown, but with the important caveat that measured PI3K product accumulation and PLCgamma activation remained membrane-associated rather than granule-associated (33848463).
Proposed sign for the model: activation of the granule-associated SOS1/RAS-activating pool; simultaneously inhibition of the RTK-accessible SOS1 pool.
Directness: direct — endogenous-tag imaging, co-immunoprecipitation, translocation assays and RAS-GTP measurements with assembly-deficient controls.
Role in Boolean rule: downstream client, and the main route by which Condensate_assembly should feed RAS in the model; the sequestration arm is best expressed as a NOT Condensate_assembly gate on RTK-driven SOS1/RAS terms.

### Supporting evidence
- PMID 33848463 (DOI: 10.1016/j.cell.2021.03.031): human; Beas2B with endogenous split-mNeonGreen2 tags on GRB2, GAB1, SOS1 and H/N/KRAS, patient-derived H3122 (V1), HEK293T, HCC827 (EGFR control); live imaging, RAS-GTP pulldowns, cytosol-restricted RAS mutants, tandem GFP-RBD reporter, forced clustering. Section on granule recruitment: EML4-ALK relocalises endogenous SOS1 (with GRB2 and GAB1) from cytosol to granules, and crizotinib reduces this recruitment. Section "Cytoplasmic EML4-ALK protein granules locally activate RAS": EML4-ALK, but not membrane-localised oncogenic EGFR, raised GTP loading of membrane-targeting-deficient RAS mutants (for example KRAS C185S), the RAS-GTP reporter was enriched at granules and not at the membrane, and this enrichment was reduced by dominant-negative RAS or by RBD mutations. Section "Protein granule formation ... critical for RAS/MAPK signaling" plus the forced-clustering and variant-5 sections: assembly-deficient forms signal weakly and HOtag-forced clustering restores GRB2 recruitment, cytosolic RAS-GTP and MAPK output. The signalling-architecture section lists SOS1 and SHP2 as granule-enriched RAS activators with no enrichment of RAS GAPs. Direct; Q5 answered affirmatively for V1.
- PMID 34661367 (DOI: 10.15252/embr.202153693): human; H3122 (V1), H2228 (V3), inducible Beas2B V1/V3, HEK293; immunofluorescence with Pearson colocalisation, immunoblotting, 1,6-hexanediol dissolution. Section "Cytoplasmic EML4-ALK V1 and V3 foci act as signalling hubs": endogenous SOS1 colocalises with V1 and V3 foci, as do PI3K p85beta, phospho-PLCgamma2 (Y759) and phospho-KIT (Y721); dissolving V3 foci with 1,6-hexanediol reduced phospho-ALK, phospho-ERK, phospho-AKT, phospho-STAT3, phospho-PLCgamma2 and phospho-KIT, linking foci integrity to multi-pathway output in V3. Direct for co-localisation of MAPK, PI3K and PLCgamma components; relevant to Q5's second half.
- PMID 39488530 (DOI: 10.1038/s41467-024-53451-7): human; Beas2B with endogenously tagged SOS1, STE-1 and H3122 (endogenous V1), patient-derived V1 lines; live-cell translocation imaging, EGFR co-immunoprecipitation, optogenetic node mapping, SOS1 overexpression. Section "Active EML4-ALK assemblies suppress EGFR through sequestration of RTK effectors": SOS1 is sequestered in EML4-ALK puncta and fails to translocate to the membrane on EGF stimulation; ALK inhibition releases it and restores EGF-driven translocation; short ALK-inhibitor pre-incubation strongly increases EGF-stimulated co-precipitation of SOS1 with endogenous EGFR. Transient SOS1 expression further potentiated the ERK response in H3122, consistent with SOS1 being limiting (reported as roughly 10-100-fold less abundant than GRB2). Section on variants: crizotinib dissolved SOS1 puncta across V1, V2 and V3, and 60-90% of EML4-ALK puncta overlapped SOS1 puncta. Direct; sequestration and TKI-dependent release.

### Sequestration, RTK insulation and TKI behaviour (Q3, Q4 as they bear on SOS1)
- Optogenetic node mapping in 39488530 places the block between receptor phosphorylation and RAS: light-driven membrane recruitment of the SOS catalytic domain was not suppressed by EML4-ALK and was not potentiated by ALK inhibitor, whereas receptor-level stimulation was strongly suppressed and strongly potentiated. This is consistent with adaptor/exchange-factor availability, not with an intrinsic defect in RAS activation.
- On ALK inhibition SOS1 (with GRB2) leaves the condensates within minutes, EGFR regains both adapters, and EGF sensitivity rises by roughly an order of magnitude, enabling paracrine ERK pulses and acute drug tolerance.

### Conflicting or context-specific evidence
- Opposite signs again depend on the pool: granule-concentrated SOS1 activates RAS (33848463) while the same recruitment removes SOS1 from the RTK-accessible pool (39488530).
- Not all pathways are activated inside the granule: although PI3K subunits and PLCgamma1 are recruited, measured PI3K product accumulation was enriched at the plasma membrane and not at granules, and granule-localised PLCgamma1 activation was minimal compared with membrane-resident ALK (33848463). 34661367 nevertheless finds phospho-PLCgamma2 and PI3K p85beta in V1 and V3 foci, and foci dissolution lowers those phospho-signals in V3. Whether the foci are a site of PI3K/PLCgamma activation or only of recruitment is unresolved.
- Variant and biophysics caveats: V1 foci are solid-like and were not dissolved by 1,6-hexanediol, and V1 signalling was largely unaffected by that treatment (34661367), whereas V3 signalling dropped — so in the modelled V1 context the link between foci integrity and instantaneous MAPK output is weaker than in V3.
- SOS1 is dispensable for assembly (its knockdown did not impair granule formation, 33848463), reinforcing the client direction of this edge.

### Excluded references
- PMID 37149843 (DOI: 10.1002/1878-0261.13446): review; abstract-level only; adds no primary evidence on SOS1 recruitment or granule RAS activation.

### Open questions for researcher judgment
- Whether the model should route RAS activation exclusively through Condensate_assembly in the fusion-driven state, or allow a parallel membrane route; 33848463 explicitly does not exclude membrane-based RAS contributions.
- Whether PI3K/AKT and PLCgamma readouts should be made granule-dependent; the two primary studies differ in what they measured (recruitment versus product accumulation) and in variant.
- Whether RAS isoform differences (stronger cytosolic KRAS activation than HRAS/NRAS, 33848463) should be represented, given that the model has separate HRAS, KRAS and NRAS nodes.

```yaml
{"verdict": "supported", "interaction_type": "binding", "confidence": "high", "supporting_pmids": ["33848463", "34661367", "39488530"], "excluded_pmids": ["37149843"], "edge": ["Condensate_assembly", "candidate", "SOS1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
