## Edge: BRAF -> RAF1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Review scope: literal OmniPath edge [BRAF, undefined, RAF1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 16 references to this edge. This review covers a sample of 10 of those 16 (curated sources first), as supplied by the orchestrator. All 10 were retrieved. No search_articles call was made for this edge because the linked references resolved direction and sign. Access was abstract-level only.

### Evidence summary
Several independent experimental studies show that BRAF (B-RAF) binds and activates RAF1 (C-RAF) through 14-3-3-mediated heterodimerization and transactivation (allosteric activation and/or transphosphorylation) within the dimer. Activated C-RAF then signals to MEK-ERK. Wild-type BRAF does this in a RAS-dependent way. Kinase-impaired or kinase-dead BRAF mutants, and drug-inhibited BRAF in the presence of active RAS, also drive CRAF activation, which requires an intact BRAF dimer interface. The "undefined" OmniPath sign probably reflects the many heterodimerization (binding) records. The functional data consistently give a positive sign in the BRAF -> RAF1 direction. Proposed sign for the model: activation. Directness: direct (BRAF-CRAF heterodimer with 14-3-3-dependent transactivation of CRAF); for wild-type BRAF it depends on active RAS.

### Supporting evidence
- PMID 16364920 (DOI: 10.1016/j.molcel.2005.10.022): Human cells (cancer and normal backgrounds); experimental (mutants, complex formation, kinase assays). Wild-type B-RAF formed a complex with C-RAF in a RAS-dependent way (mutants did so RAS-independently). Both wild-type and mutant B-RAF activated C-RAF through 14-3-3-mediated hetero-oligomerization and C-RAF transphosphorylation. The authors describe a B-RAF -> C-RAF -> MEK -> ERK cascade in normal as well as cancer cells. Direct; activation; direction BRAF -> RAF1. Abstract only.
- PMID 15035987 (DOI: 10.1016/s0092-8674(04)00215-6): Mouse NIH3T3 cells, Xenopus oocytes, structural biology; experimental. B-RAF cancer mutants with reduced kinase activity toward MEK still signalled to ERK by activating endogenous C-RAF in vivo, possibly by an allosteric or transphosphorylation mechanism. Direct; activation; BRAF -> RAF1. Abstract only.
- PMID 20141835 (DOI: 10.1016/j.cell.2009.12.040): Human and mouse melanoma models and transgenic mice; experimental. BRAF-selective drugs and kinase-dead BRAF drove RAS-dependent BRAF binding to CRAF, CRAF activation and MEK-ERK signalling, which cooperated with oncogenic RAS in tumour progression. Direct; activation; BRAF -> RAF1 (RAS-dependent). Abstract only.
- PMID 22510884 (DOI: 10.1038/emboj.2012.100): Human colorectal and other cell lines (Caco-2, HCT116, HT29); experimental (dimer-interface mutants, inhibitors). Paradoxical activation of Raf-1 by kinase-inactivated B-Raf needed an intact B-Raf dimer interface (DIF), although heterodimerization itself did not. The authors propose a two-step mechanism: dimerization, then DIF-dependent transactivation. Direct; activation; BRAF -> RAF1. Abstract only.
- PMID 11325826 (DOI: none): Human cell line; experimental (co-immunoprecipitation, deletion mutants). Active Ras induced cRaf-BRaf heterodimerization, which depended on cRaf Ser621/14-3-3. The authors suggest this explains cRaf-BRaf cooperativity in growth-factor signalling. Establishes the physical, Ras-inducible complex; does not by itself show the direction of activation. Abstract only.

### Conflicting or context-specific evidence
- For wild-type BRAF, heterodimerization and CRAF transactivation depend on active RAS [16364920; 20141835; 11325826]. In a Boolean model where KRAS already activates RAF1, BRAF -> RAF1 adds a parallel, RAS-gated path. Its logical contribution depends on whether RAF1 can be ON without KRAS.
- Much of the mechanistic evidence comes from mutant (kinase-impaired) BRAF or BRAF inhibitor-induced paradoxical activation, in melanoma or colorectal settings [15035987; 20141835; 22510884]. The wild-type, growth-factor-driven case is shown in [16364920]. No study is in ALK-fusion NSCLC cells. The model's perturbation set (ALK TKI, EGF, NRG1) does not include RAF inhibitors, so paradoxical activation is outside the modelled perturbations.
- Heterodimer binding is reciprocal, but the abstracts show only BRAF acting as the activator of CRAF, not the reverse (see the separate RAF1__BRAF report).

### Excluded references
- PMID 1971006 (DOI: 10.1111/j.1471-4159.1990.tb04883.x): Creatine effects on GABA synthesis in rat striatal slices. Off-topic; probably a mis-linked database citation.
- PMID 25155755 (DOI: 10.1016/j.ccr.2014.07.007): Structure of the BRAF-MEK1 complex; kinase-independent BRAF role through MEK binding. Does not address BRAF -> CRAF regulation.
- PMID 16803888 (DOI: 10.1074/jbc.M605273200): Rheb decreases B-Raf/C-Raf heterodimerization and the activity of both kinases. Correlative for the heterodimer; does not test BRAF as a causal regulator of C-RAF.
- PMID 20130576 (DOI: 10.1038/nature08833): ATP-competitive RAF inhibitors activate wild-type RAF isoforms through dimerization and RAS-GTP interaction. The abstract does not separate BRAF -> CRAF from other dimer orientations; not used for direction.
- PMID 22169110 (DOI: 10.1016/j.ccr.2011.11.004): Imatinib, nilotinib and dasatinib cause RAS-dependent paradoxical activation of BRAF and CRAF in CML. The abstract does not resolve the direction within the dimer; not used.

### Open questions for researcher judgment
- With KRAS -> BRAF, KRAS -> RAF1 and BRAF -> RAF1 all present, whether RAF1 should need KRAS (AND) or accept BRAF alone (OR) is a modelling choice. The abstracts support RAS dependence for wild-type BRAF.
- The remaining 6 OmniPath-linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["16364920", "15035987", "20141835", "22510884", "11325826"], "excluded_pmids": ["1971006", "25155755", "16803888", "20130576", "22169110"], "edge": ["BRAF", "undefined", "RAF1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
