## Edge: Condensate_assembly -> GRB2

**Verdict:** supported
**Interaction type:** binding
**Confidence:** high

Candidate edge (manual non-gene node): [Condensate_assembly, candidate, GRB2]. Claim under review: the EML4-ALK assembly recruits and concentrates GRB2, creating a granule-local active GRB2 pool; and, as a consequence, withdraws GRB2 from the pool available to transmembrane RTKs (sequestration / RTK insulation).

Source access: full text (PubMed Central) was read for 33848463, 34661367 and 39488530. No literature search was needed. The review 37149843 was read at abstract level only.

### Evidence summary
Recruitment of GRB2 into the assembly is one of the best-supported statements in this cluster, shown in three independent laboratories, with endogenously tagged GRB2 as well as by immunofluorescence and proximity ligation. The same recruitment has two opposite-signed consequences that the model must keep apart: it creates a signalling-competent granule-local GRB2 pool that feeds RAS/MAPK activation off the membrane (33848463), and it depletes the diffuse GRB2 pool so that EGF can no longer drive GRB2 to the plasma membrane, suppressing transmembrane RTK signal transmission (39488530). Both effects require an active assembly: condensate-deficient mutants (trimerisation-domain deletion, kinase-dead K589M) neither recruit GRB2 nor suppress EGF responses, and ALK inhibition reverses recruitment within minutes.
Proposed sign for the model: activation of the granule-associated GRB2 pool; simultaneously inhibition of the RTK-accessible GRB2 pool (see "Sequestration and RTK insulation").
Directness: direct — colocalisation with endogenously tagged GRB2, co-immunoprecipitation, proximity ligation and live-cell translocation assays, all with assembly-deficient controls.
Role in Boolean rule: downstream client for the recruitment edge; for sequestration, the appropriate encoding is a NOT Condensate_assembly gate on RTK-driven GRB2 activation rather than a second edge into the same node.

### Supporting evidence
- PMID 33848463 (DOI: 10.1016/j.cell.2021.03.031): human; Beas2B with split-mNeonGreen2 knock-in at the endogenous GRB2 locus, patient-derived H3122 (V1), HEK293T; live imaging, FRAP, co-immunoprecipitation, RAS-GTP assays, forced clustering. Section "EML4-ALK membraneless cytoplasmic protein granules recruit the RAS-activating complex GRB2/SOS1/GAB1": EML4-ALK expression relocalises endogenous GRB2 (and GAB1, SOS1) from a diffuse cytosolic pattern to discrete granules and not to the plasma membrane, in contrast to the membrane relocalisation caused by oncogenic EGFR; 24 h crizotinib substantially reduces this recruitment without affecting viability. GRB2 at granules shows low, heterogeneous FRAP recovery, like the fusion itself. Section on signalling architecture lists GRB2 as a consensus granule component that co-precipitates in a granule-dependent manner. Forced clustering of assembly-deficient mutants restores GRB2 recruitment only when the kinase is intact. Direct; recruitment of an active, RAS-activating GRB2 pool.
- PMID 34661367 (DOI: 10.15252/embr.202153693): human; H3122 (endogenous V1), H2228 (endogenous V3), inducible Beas2B V1/V3; immunofluorescence with Pearson colocalisation quantification and proximity ligation assay. Section "Cytoplasmic EML4-ALK V1 and V3 foci act as signalling hubs": endogenous GRB2 colocalises with V1 and V3 foci in all three cell systems; proximity ligation signal between ALK and GRB2 is significantly reduced by ceritinib, alectinib and lorlatinib, as expected for an SH2-phosphotyrosine-dependent complex. Direct; recruitment is ALK-activity dependent. V1 covered via H3122 and Beas2B V1.
- PMID 39488530 (DOI: 10.1038/s41467-024-53451-7): human; Beas2B with endogenously mNeonGreen2-tagged GRB2, STE-1 and H3122 (endogenous V1), patient-derived V1 lines; live-cell translocation imaging, endogenous EGFR co-immunoprecipitation, optogenetic pathway mapping. Section "Active EML4-ALK assemblies suppress EGFR through sequestration of RTK effectors": GRB2 colocalises in EML4-ALK condensates; in untransfected cells GRB2 moves to the membrane within a minute of EGF, whereas in EML4-ALK-expressing cells it stays in cytoplasmic puncta and does not translocate; crizotinib causes adapters to diffuse out of condensates (about 17 minutes) after which EGF again drives robust GRB2 membrane translocation; a 20-minute ALK-inhibitor pre-incubation strongly increases EGF-induced co-precipitation of GRB2 with endogenous EGFR in both STE-1 and H3122. Condensate-deficient mutants (trimerisation-domain deletion, K589M) do not suppress EGF-driven ERK. Direct; recruitment plus sequestration, V1 focus with V2/V3 extension.

### Sequestration and RTK insulation (Q3)
- Mechanistic placement: optogenetic profiling in 39488530 localises the suppression downstream of receptor phosphorylation and upstream of RAS — light-driven FGFR signalling was strongly suppressed and restored by ALK inhibitor, whereas light-driven membrane recruitment of the SOS catalytic domain was not suppressed, and ALK inhibitor pre-incubation did not increase EGF-induced EGFR phosphorylation. This is exactly the adaptor step.
- Not classical feedback: suppression is relieved within about 5-15 minutes of ALK inhibition, and supplying optogenetic RAS/ERK signal during inhibition (to preserve ERK-dependent feedback) did not abolish the resensitisation; Spry2 levels were unchanged. So the mechanism is competitive adaptor availability, not ERK-dependent negative feedback.
- Rescue by supply: stable GRB2-GFP overexpression lowered basal ppERK and increased both the absolute and fold-change EGF response, consistent with GRB2 being a limiting shared resource.
- On TKI: adapters are released, EGFR regains GRB2/SOS1, cells become roughly ten-fold more sensitive to EGF, and paracrine EGFR/ERK pulses from dying neighbours appear within 1-2 h, promoting survival and drug tolerance; co-inhibition of EGFR, MMPs or SHP2 suppresses the pulses and increases killing.
- Generality: the same release-and-resensitise behaviour was seen in a CCDC6-RET line, and all three EML4-ALK variants suppressed GRB2 translocation (strongest for V1 and V3).

### Conflicting or context-specific evidence
- Sign depends on the pool, not on the edge: the identical recruitment event is activating for granule-local RAS/MAPK output (33848463) and inhibitory for EGFR-driven signalling (39488530). A single signed edge into a single GRB2 node cannot express both.
- Partial dissolution: ALK inhibition fully redistributes adapters but only partially reduces the oncogene assemblies in cancer cells (39488530), so adapter release is a faster and more complete event than assembly loss.
- Variant dependence: suppression of adapter translocation was strongest for V1 and V3 and milder for V2 (39488530). The model's V1 context corresponds to the strong case.
- Exchange dynamics: GRB2 in V1 granules shows low FRAP recovery (33848463), i.e. a relatively immobile pool, which is consistent with sequestration but complicates a picture of rapid granule-cytosol shuttling.

### Excluded references
- PMID 37149843 (DOI: 10.1002/1878-0261.13446): review; abstract-level only; does not add primary evidence on GRB2 recruitment or sequestration.

### Open questions for researcher judgment
- Whether the model needs two GRB2 pools (granule-bound and membrane-available) or whether a NOT Condensate_assembly gate on the RTK branch is a sufficient abstraction.
- Whether the post-TKI paracrine EGF/ERK reactivation observed in 39488530 is in scope for this model, since it depends on dying neighbouring cells and ligand shedding (a multicellular phenomenon).
- Whether GRB2 should remain a Boolean node at all given that sequestration is a stoichiometric, graded effect.

```yaml
{"verdict": "supported", "interaction_type": "binding", "confidence": "high", "supporting_pmids": ["33848463", "34661367", "39488530"], "excluded_pmids": ["37149843"], "edge": ["Condensate_assembly", "candidate", "GRB2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
