## Edge: EML4_V3_MT_association -> NEK9

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

### Evidence summary

The claim under review is that microtubule (MT) association conferred by the V3-type
EML4 N-terminal region — not merely the presence of EML4 sequence in the fusion — is
what brings NEK9 to interphase microtubules, so that engagement of NEK9 requires this
structural property in addition to the EML4 moiety, and that variant 1 (V1), which
does not associate with interphase MTs, does not engage NEK9. Two orthogonal
displacement approaches in human cells (rapamycin-induced "knocksideways" relocation
of FKBP-tagged EML4-ALK V3 to the mitochondrial surface, and phosphomimetic V3 mutants
with reduced MT affinity) show that when the identical fusion protein is removed from
microtubules, NEK9 leaves the microtubule network, loses co-localisation with the
fusion and loses co-immunoprecipitation with it [39682703]. Because the EML4 moiety is
unchanged in these experiments, MT association is established as a separable,
necessary input rather than a correlate of EML4 presence; the EML4 structural
requirements (trimerisation domain plus adjacent basic region, with the partial TAPE
domain of long variants interfering) and the V3-versus-V1 localisation difference are
independently documented [25740311] [38458397] [34661367]. Note that the two reviewed
displacement systems are a bronchial epithelial line (Beas2B) and an osteosarcoma line
(U2OS) expressing exogenous V3, not an ALK-positive lung adenocarcinoma line, and that
the assays read out NEK9 localisation and complex membership, not NEK9 catalytic
output.

Proposed sign for the model: activation (a required, non-redundant co-input; the AND
logic `NEK9 = EML4 & EML4_V3_MT_association` is the correct Boolean reading, since the
EML4 moiety alone is demonstrably insufficient once MT binding is removed).
Directness: direct — the fusion-NEK9 association is a physical interaction demonstrated
by co-immunoprecipitation and super-resolution co-localisation, and the MT-association
dependence is demonstrated by acute perturbation of localisation alone, within one
experimental system; no intermediate between MT-bound fusion and NEK9 is proposed.
Variant specificity: V3-specific.
Status in V1 base model: present-but-inactive (the input node is OFF in V1, so the AND
rule holds NEK9 OFF; the node and edge should exist in the V1 model so the V3 sibling
is the same topology with the input flipped, rather than being omitted).
Activation versus localisation: the evidence distinguishes these only partially — NEK9
recruitment, MT localisation and complex assembly/disassembly are directly measured,
whereas activation of NEK9 itself is inferred from downstream consequences and is
explicitly flagged by the authors as not yet measured (they propose phospho-specific
antibodies or kinase assays as future work) [39682703]; by contrast, the requirement
for NEK7 catalytic activation downstream is directly demonstrated with constitutively
active and kinase-dead NEK7 [39682703].

Addressing the five specific questions:

(1) Yes — displacement experiments are available and are decisive for this point. The
knocksideways construct relocates FKBP-tagged V3 from microtubules to the mitochondrial
surface within 30 s of rapamycin addition in Beas2B cells (co-localisation of the
fusion with tubulin falls from R ~0.76 to ~0.12, and with the mitochondrial FRB anchor
rises from ~0.20 to ~0.76). Under that relocation NEK9 dissociates from microtubules
(R ~0.6 to ~0.4), dissociates from the fusion (R ~0.75 to ~0.2) and redistributes to
the cytoplasm, and the fusion-NEK9 co-immunoprecipitation is lost. The independent
phosphomimetic route (V3 S144D/S146D and S134D/S144D/S146D, which bind MTs less well)
reproduces the loss of NEK9 MT recruitment (R ~0.43 for the triple mutant versus ~0.60
for wild-type V3, against a parental baseline of ~0.45). Controls show rapamycin alone
does not alter NEK9 localisation or its association with MT-bound wild-type V3, and two
independent anti-NEK9 antibodies plus an inducible activated-NEK9 line were used to
validate antibody specificity [39682703]. Notably, NEK7 behaved differently: most NEK7
followed the fusion to the mitochondria, indicating a NEK9-independent NEK7-fusion
contact — this does not weaken the NEK9 conclusion but does mean the complex is not a
simple linear chain.

(2) Microtubule binding by EML proteins requires the N-terminal trimerisation domain
(TD) together with the adjacent unstructured basic region: the TD is necessary and
sufficient for self-association, but MT binding additionally requires the basic region
[25740311]. V3 retains TD plus basic region and none of the TAPE/WD40 domain, and was
the one fusion among those tested that localised to microtubules, both recombinantly
and in the patient-derived V3 line H2228 [25740311]. V1 contains the TD and basic
region as well, but also a truncated/incomplete TAPE domain, and structural elements of
that partial TAPE domain interfere with microtubule localisation — which is why
possession of the EML4 N-terminus is not by itself sufficient [38458397]. Variant 5,
which lacks the basic region, likewise fails to bind MTs [39682703]. This is exactly
the structural property the proposed input node encodes.

(3) Partly. That V1 does not associate with interphase microtubules is stated directly
and repeatedly on the basis of imaging: V3 but not V1 localises to interphase
microtubules, with V1 diffusely cytoplasmic [38458397] [25740311]; V3 but not V1
re-localises to microtubules when cytoplasmic signalling foci are dissolved by
ceritinib or lorlatinib [34661367]; and V3 but not V1 localises to spindle microtubules
in mitosis [35656694]. An explicit side-by-side experiment showing absence of NEK9
recruitment in V1 cells was not found in the text I could access: the V1 negative for
NEK9 specifically rests on the general statement that NEK9/NEK7 are recruited to
microtubules in cells expressing V3 [38458397] [32184261] combined with the V1
MT-localisation negative and the demonstrated strict dependence of NEK9 recruitment on
MT association [39682703]. The inference is strong but is an inference, and the
corresponding primary figure, if it exists, is most likely in the 2020 source whose
full text was not retrievable.

(4) ALK-activity independence is well supported. The morphology and migration
phenotypes downstream of the complex are not reversed by ALK inhibitors and are
reproduced by constitutive NEK9 activation in the absence of the fusion, so the axis
does not require ALK catalytic activity [32184261]; the pathway is described throughout
as an ALK-activity-independent bypass [38458397] [39682703]. Independently, a
catalytically inactive V3 mutant still re-localises to microtubules, showing MT
association itself is not a function of kinase activity [34661367]. This supports
omitting any ALK term from the proposed rule. One caveat: ALK inhibitors modulate the
partition of V3 between cytoplasmic foci and microtubules [34661367], so ALK activity
can influence how much V3 is MT-bound even though the MT-NEK9 step itself is
ALK-independent; in a Boolean model with the structural property as a constant input
this is a second-order effect, but it is a real coupling.

(5) Distinguished only incompletely, as summarised above. What is demonstrated is
NEK9 recruitment to and release from interphase microtubules and physical
association/dissociation with the fusion. NEK9 kinase activation in this setting is
inferred from the canonical NEK9-to-NEK7 hierarchy, from the requirement for NEK9 and
NEK7 expression for the phenotypes, and from the sufficiency of a constitutively active
NEK9 (RCC1-deleted) construct to produce comparable phenotypes without the fusion
[32184261]; the authors themselves describe constitutive activation within the complex
as a hypothesis [38458397] and list direct measurement of NEK9/NEK7 phosphorylation and
activity as future work [39682703]. If the model node "NEK9" is interpreted as
"NEK9 recruited to interphase microtubules in an active complex", the evidence is
direct; if interpreted strictly as "NEK9 kinase catalytically activated", the evidence
is one inferential step removed and confidence for that reading should be medium.

### Supporting evidence

- PMID 39682703 (DOI: 10.3390/cells13231954): human; Beas2B bronchial epithelial, U2OS osteosarcoma and HeLa lines expressing exogenous EML4-ALK V3; experimental cell biology (rapamycin-induced knocksideways relocation to mitochondria, phosphomimetic MT-binding mutants, super-resolution co-localisation with Manders coefficients, co-immunoprecipitation, live-cell migration, 3D spheroid invasion, inducible active/kinase-dead NEK7). Directly shows that displacing V3 from microtubules — without changing the EML4 moiety — releases NEK9 from microtubules and from the fusion and abolishes their co-immunoprecipitation, and that the morphology/migration/invasion phenotypes revert. Direct evidence for the MT-association requirement; authors state NEK9/NEK7 activation levels were not measured. Full text reviewed.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): human; isogenic doxycycline-inducible Beas2B V1 and V3 lines plus patient-derived H3122 (V1) and H2228 (V3) NSCLC lines; experimental cell biology (immunofluorescence co-localisation, siRNA depletion, Eg5 phosphomutants and inhibitors). States explicitly that V3 but not V1 localises to interphase microtubules and that structural elements of the partial TAPE domain present in V1 but absent from V3 interfere with MT localisation; confirms the ALK-activity-independent NEK9/NEK7 dependence and describes complex-driven NEK9/NEK7 activation as a hypothesis. Direct for the V1-versus-V3 localisation contrast and for V3-specific downstream recruitment; indirect for the NEK9 step itself. Full text reviewed.
- PMID 25740311 (DOI: 10.1042/BJ20150039): human; recombinant protein crystallography plus HEK293, HeLa and patient-derived H2228 NSCLC cells; structural and cell biology (crystal structures of EML2/EML4 coiled coils, site-directed mutagenesis, localisation of fusion constructs). Establishes the trimerisation domain as necessary and sufficient for self-association and the TD plus adjacent basic region as required for microtubule binding, and shows that among the fusions tested only V3 — containing TD and basic region but no WD40/TAPE repeats — localised to microtubules, including in H2228 cells. Direct structural basis for why V3 qualifies and V1 does not; does not address NEK9. Abstract reviewed.
- PMID 32184261 (DOI: 10.1242/jcs.241505): human; cell models of EML4-ALK V3 and NSCLC, with patient progression-free survival correlation; experimental cell biology. Original report that V3 recruits NEK9 and NEK7 to microtubules via the N-terminal EML4 microtubule-binding region, that the resulting migration/morphology phenotype does not require ALK activity, and that constitutive NEK9 activation reproduces the phenotype in a microtubule-dependent, NEK7-dependent manner. Direct for the existence and ALK-independence of the axis and for attributing recruitment to the MT-binding region. Abstract only — the PMC body returned empty on retrieval, so figure-level evidence for a V1 negative control on NEK9 recruitment could not be verified.
- PMID 34661367 (DOI: 10.15252/embr.202153693): human; cell models expressing EML4-ALK V1 and V3 including catalytically inactive mutants; experimental cell biology with ALK inhibitors. Shows that on dissolution of cytoplasmic signalling foci by ceritinib or lorlatinib, V3 but not V1 re-localises to microtubules, an effect reproduced by a catalytically inactive fusion. Indirect for the NEK9 edge, but direct support for variant-specific interphase MT association and for MT association being independent of ALK catalytic activity. Abstract only.
- PMID 35656694 (DOI: 10.1158/1541-7786.MCR-21-1010): human; isogenic Beas-2B bronchial epithelial lines expressing V1 or V3 and patient-derived H3122 (V1) and H2228 (V3) NSCLC cells; experimental cell biology. Reports that V3 but not V1 localises to spindle microtubules and stabilises K-fibres, consistent with variant-restricted microtubule engagement, and notes that the spindle assembly checkpoint component of the V3 phenotype is partly ALK-activity dependent. Indirect for this edge (mitotic rather than interphase microtubules, no NEK9 readout) but corroborates variant specificity. Abstract only.

### Conflicting or context-specific evidence

- No study reviewed contradicts the claim. The evidence is uniformly from one research
  group lineage (Leicester/Leeds), so independent replication is absent; this is a
  reproducibility caveat rather than a conflict.
- Variant restriction is intrinsic, not incidental: the edge is asserted only for
  V3-type breakpoints that retain TD plus basic region and lack TAPE-domain fragments.
  It should not be generalised to V1, to V5 (no basic region) or to other long variants.
- Cell-context mismatch with the project setting: the decisive displacement
  experiments used immortalised bronchial epithelial (Beas2B) and osteosarcoma (U2OS)
  cells with exogenous, often transiently transfected, fusion expression, not an
  endogenous ALK-positive lung adenocarcinoma line. The patient-derived evidence
  (H2228 V3 versus H3122 V1) supports localisation and downstream readouts but was not
  the system in which NEK9 displacement was tested.
- Partial decoupling within the complex: on relocation of the fusion, NEK9 moved to the
  cytoplasm while most NEK7 followed the fusion, indicating a NEK9-independent
  fusion-NEK7 contact [39682703]. A Boolean model that routes all NEK7 activity through
  NEK9 is therefore a simplification, though NEK7 activation still tracked MT
  association in the phenotypic assays.
- ALK inhibitors shift V3 between cytoplasmic foci and microtubules [34661367], so
  although the MT-to-NEK9 step is ALK-activity independent, the upstream availability
  of MT-bound fusion is not completely insulated from ALK state.
- Reported Manders coefficients after displacement fall to near-parental baseline
  rather than to zero, so the perturbation is a strong reduction in NEK9 microtubule
  association rather than a demonstrated absolute absence — appropriate for a Boolean
  OFF but worth recording.

### Excluded references

- None. All six supplied references were retrieved and are cited above; two were read in full text and four at abstract level.

### Open questions for researcher judgment

- Is there a published figure directly showing that V1-expressing cells fail to recruit
  NEK9 to interphase microtubules, side by side with V3? That control was not
  verifiable in the text accessible here and most plausibly sits in the 2020 source
  whose full text could not be retrieved. If the V1 base model relies on NEK9 being
  firmly OFF, confirming that figure is worthwhile.
- Should the model node represent "NEK9 recruited to interphase microtubules" or
  "NEK9 catalytically active"? The reviewed evidence supports the former directly and
  the latter by inference; the choice should be recorded in the node definition so the
  provenance tag is not overstated.
- Is a constant input node the right encoding, given that ALK inhibitors modulate the
  fraction of V3 on microtubules? If ALK-inhibitor scenarios are to be simulated, the
  researcher may want to decide explicitly whether the structural input stays constant
  or whether MT occupancy warrants a separate state.
- Should the NEK9-independent fusion-NEK7 interaction be represented, or deliberately
  abstracted away? This is a structural modelling decision beyond the present edge.
- Is the Beas2B/U2OS-to-lung-adenocarcinoma context transfer acceptable for this axis,
  given that the patient-derived V3 line H2228 supports localisation and phenotype but
  was not used for the NEK9 displacement experiments?

```yaml
{
  "verdict": "supported",
  "interaction_type": "activation",
  "confidence": "high",
  "supporting_pmids": ["39682703", "38458397", "25740311", "32184261", "34661367", "35656694"],
  "excluded_pmids": [],
  "edge": ["EML4_V3_MT_association", "candidate", "NEK9"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
