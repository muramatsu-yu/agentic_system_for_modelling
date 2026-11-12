## Edge: GRB2 -> Condensate_assembly

**Verdict:** supported
**Interaction type:** binding
**Confidence:** medium

Candidate edge (manual non-gene node): [GRB2, candidate, Condensate_assembly]. Claim under review: GRB2 contributes to formation of the EML4-ALK granule compartment. Three alternatives were assessed separately: (a) prerequisite for the 0 -> 1 transition, (b) reinforcing/stabilising an assembly nucleated by the fusion, (c) purely a downstream client.

Source access: full text (PubMed Central) was read for 33848463, 34661367 and 39488530. No literature search was used for this edge; the knockdown and domain-mutant rescue experiments needed to separate (a) from (c) are in the supplied primary studies. The review 37149843 was read at abstract level only.

### Evidence summary
Only one primary study directly manipulates GRB2 levels and measures granule formation, and it supports a genuine requirement rather than a passive client role. In Beas2B cells expressing EML4-ALK V1, siRNA knockdown of GRB2 significantly impaired granule formation, whereas knockdown of SOS1 or GAB1 did not (33848463, section "Protein granule formation by EML4-ALK is critical for RAS/MAPK signaling"). Rescue with domain mutants localises the contribution: the SH2 mutant R86K, deficient in phosphotyrosine binding, failed to restore granules; the isolated SH2 domain also failed; and the double SH3 mutant P49L/P206L gave only partial rescue of granules without restoring downstream signalling. The authors conclude that GRB2 supplies kinase-dependent phospho-site docking plus SH3-dependent valency, and that this adaptor multivalency is why EML4-based (unlike CCDC6-based) fusions need kinase activity to assemble. 39488530 describes the same architecture conceptually — condensates as networks of oncogene and adapter multimers — and shows that raising GRB2 levels changes assembly behaviour rather than merely loading an existing structure, lowering basal ERK while potentiating EGF responses, which the authors attribute to altered assembly stoichiometry (results on adapter supplementation). The evidence base is nonetheless one knockdown experiment in one engineered cell system, so confidence is medium rather than high.
Proposed sign for the model: activation.
Directness: direct for the knockdown/rescue result (GRB2 is depleted and granules are scored); mechanistically GRB2 acts by binding the phosphorylated fusion and cross-linking it.
Role in Boolean rule: necessary (AND) on the strongest reading of 33848463; reinforcing/maintenance is the defensible weaker reading, because the same study shows the SH3-mutant partially rescues granules and because 34661367 reconstitutes foci without any adaptor-docking requirement.

### Supporting evidence
- PMID 33848463 (DOI: 10.1016/j.cell.2021.03.031): human; Beas2B bronchial epithelial cells expressing EML4-ALK V1 with endogenously mNeonGreen2-tagged adapters, patient-derived H3122 (V1), HEK293T; experimental siRNA knockdown, domain-mutant rescue, imaging quantification, immunoblotting. Section "Protein granule formation by EML4-ALK is critical for RAS/MAPK signaling": GRB2 knockdown significantly impaired EML4-ALK granule formation while SOS1 and GAB1 knockdown did not; the SH2 point mutant R86K did not rescue granules in GRB2-depleted cells, the SH2 domain alone did not rescue, and the P49L/P206L double SH3 mutant partially rescued granule formation without restoring signalling. Section "Cytoplasmic granule formation is a general mechanism ...": EML4 structural motifs are stated to be necessary but not sufficient, requiring additional multivalency from kinase-dependent GRB2 docking. Direct; positive contribution to assembly; V1 context.
- PMID 39488530 (DOI: 10.1038/s41467-024-53451-7): human; STE-1 and H3122 (endogenous V1), Beas2B with endogenously tagged GRB2; live imaging, stable GRB2-GFP overexpression with expression-matched controls. Introduction and discussion frame EML4-ALK condensates as interaction networks formed from oncogene and adapter multimers, with GRB2 recruitment supplying multivalency. Section on adapter supplementation: exogenous GRB2-GFP lowered basal ppERK and potentiated EGF-stimulated ppERK in STE-1 and H3122, which the authors interpret as exogenous GRB2 both adding to the diffuse pool and interacting with active assemblies to alter their stoichiometry. Indirect for assembly formation itself (assembly number/size was not the reported endpoint of the overexpression experiment) but direct evidence that GRB2 is a stoichiometric participant, not an inert cargo.

### Conflicting or context-specific evidence
- 34661367 provides an adaptor-independent route to the same structures: an EML4(1-222)-GyrB chimera with no ALK kinase domain and therefore no phosphotyrosine docking site for GRB2 forms abundant foci upon chemical dimerisation, and foci formation tracks the ALK conformational state rather than adaptor availability. Taken with the partial rescue by the GRB2 SH3 mutant, this argues the adaptor network reinforces and amplifies an assembly whose nucleation is set by EML4 trimerisation plus kinase-domain dimerisation. Recorded as excluded below because it does not manipulate GRB2.
- Scope limits: the knockdown evidence comes from transfected/engineered Beas2B cells, not from patient-derived V1 tumour cells, and residual GRB2 after siRNA is not zero, so "impaired" is quantitative, not an all-or-nothing 1 -> 0 transition.
- Circularity caution: because GRB2 docking requires ALK phosphorylation, the GRB2 contribution is not independent of the ALK term; a Boolean rule with both GRB2 and ALK as AND conjuncts partly double-counts one mechanism.

### Excluded references
- PMID 34661367 (DOI: 10.15252/embr.202153693): primary experimental study, full text read. It shows GRB2 colocalises with V1 and V3 foci and that the ALK/GRB2 proximity signal is lost on ALK inhibition, but it never depletes or mutates GRB2, so it cannot support or refute a GRB2 requirement for assembly. Cited above only as conflicting context.
- PMID 37149843 (DOI: 10.1002/1878-0261.13446): review; abstract-level only; no adaptor-requirement data.

### Open questions for researcher judgment
- Whether a single knockdown experiment in one engineered line is sufficient to make GRB2 an AND conjunct of the assembly rule, given that an independent study reconstitutes foci with no adaptor docking site.
- Whether GRB2 in the model is better treated as constitutively present (abundant housekeeping adaptor) so that an AND term would never be falsified anyway, making the distinction between rules R2 and R3 dynamically inert unless GRB2 can be knocked down in silico.

```yaml
{"verdict": "supported", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["33848463", "39488530"], "excluded_pmids": ["34661367", "37149843"], "edge": ["GRB2", "candidate", "Condensate_assembly"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
