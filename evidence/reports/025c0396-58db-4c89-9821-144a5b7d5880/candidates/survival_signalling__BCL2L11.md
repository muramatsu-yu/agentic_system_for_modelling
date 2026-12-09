## Edge: survival_signalling -> BCL2L11

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** high

Scope: bounded mechanism review of the correct Boolean representation of apoptosis-competent
BIM (`BCL2L11`) in a human ALK-positive lung adenocarcinoma model (EML4-ALK variant 1;
perturbations ALK TKI, EGF, heregulin). This report adjudicates the *form of the activation
term*, not the existence or sign of MYC to BCL2L11, which is settled in
`MYC__BCL2L11.md` (context-dependent, medium) and is not re-litigated here.
All sources were assessed at abstract level; no full text was retrieved.

### Evidence summary

The retrieved literature consistently describes BIM as a protein that is present in
growth-factor- and oncogene-driven epithelial/tumour cells and is held functionally
inert by active survival signalling — through ERK1/2-dependent phosphorylation of
BIM-EL (Ser69) that drives proteasomal degradation, through sequestration by
pro-survival MCL1/BCL2/BCL-xL, and through cytoskeletal motor-complex sequestration —
rather than as a protein that must be switched on by a dedicated inducing
transcription factor. In EGFR-mutant lung cancer, TKI-induced apoptosis depends on
BIM accumulation and is abolished by BIM knockdown [17973572]; germline reduction of
baseline BIM expression (the BIM deletion polymorphism) blunts TKI response across
large patient series [34722761], indicating that the *pre-existing* BIM pool, not an
inducible one, sets apoptotic competence. No retrieved study tests whether MYC loss
abolishes BIM-dependent apoptosis, so MYC necessity is unsupported by evidence rather
than disproven; combined with the topology (MYC's own activators in this model are
MAPK1, MAPK3, AKT1, RPS6KB1, JAK2 and STAT3, all suppressed by ALK TKI), a necessary
MYC conjunct would force BCL2L11 OFF precisely under TKI, contradicting [17973572].

- BIM constitutively available unless repressed: **yes**
- MYC necessary for BIM activity: **not established**
- Recommended rule: **BCL2L11 = !(AKT1 | BCL2 | MAPK1 | MAPK3 | MCL1)**
- Dominant de-repression mechanism on targeted-kinase inhibition: loss of ERK1/2-mediated
  BIM-EL Ser69 phosphorylation, which stabilises pre-existing BIM protein and frees it
  from pro-survival sequestration, reinforced (not replaced) by FOXO3-driven
  transcription once AKT is inhibited.

### Supporting evidence

**Q1 — constitutive availability of BIM**

- PMID 17973572 (DOI: 10.1371/journal.pmed.0040315): human, NSCLC cell lines with oncogenic
  EGFR mutations plus Ba/F3 models and a patient tumour, experimental. Gefitinib-induced
  apoptosis tracks with BIM up-regulation; siRNA knockdown of BIM attenuates TKI-induced
  apoptosis; the T790M and a novel L747S resistance mutation block BIM up-regulation and
  apoptosis. Direct for BIM as the effector of TKI killing; direct for de-repression as the
  operative step. Does not require a dedicated BIM-inducing transcription factor.
- PMID 34722761 (DOI: 10.1155/2021/3621828): human, EGFR-mutant NSCLC patients
  (20 datasets, 3003 patients), meta-analysis of clinical outcome. A germline 2903-bp
  intronic BIM deletion reduces BIM protein expression and blocks TKI-induced apoptosis;
  carriers show shorter progression-free survival and lower response/disease-control rates.
  Indirect mechanistically, but strong evidence that the *baseline, constitutive* level of
  BIM protein determines apoptotic competence.
- PMID 26287412 (DOI: 10.1097/MD.0000000000001263): human, advanced EGFR-mutant NSCLC,
  systematic review/meta-analysis (6 studies, 773 patients). Patients without BIM
  polymorphism have longer progression-free survival on EGFR-TKI. Indirect; same
  interpretation as above.
- PMID 26148607 (DOI: 10.4103/2152-7806.157308): human, EGFR-mutant NSCLC, meta-analysis
  (6 studies, 871 patients). BIM deletion polymorphism associated with poor TKI response,
  lower disease-control rate and shorter survival; framed explicitly as down-regulation of
  constitutive BIM reducing TKI-induced apoptosis. Indirect.
- PMID 12591950 (DOI: 10.1073/pnas.0438011100): human/mouse fibroblasts and neurons,
  experimental. BIM is "normally sequestered" bound to dynein motor complexes and is
  released by JNK phosphorylation. Direct evidence that BIM protein pre-exists in
  unstressed cells in a restrained state; indirect for the ERK/AKT axis specifically.

**Q2 — mechanisms holding BIM in check (directness assessed separately)**

- PMID 25915848 (DOI: 10.1038/onc.2015.120): human EGFR-mutant lung cancer cell lines plus
  nude-mouse xenografts, experimental. Paxillin-driven ERK activation decreases BIM and
  increases MCL1 by altering protein stability, via phosphorylation of BIM at serine 69 and
  MCL1 at threonine 163; the resulting TKI resistance is reversed by the MEK/ERK inhibitor
  AZD6244 or the BCL2-family inhibitor obatoclax. **Direct** for ERK1/2 (MAPK1/MAPK3) to
  BIM-EL Ser69 phosphorylation and degradation, in the exact tissue context of this model.
- PMID 29048431 (DOI: 10.1038/cddis.2017.408): rat PC12 cells, experimental. HSPB1 forms a
  complex with BIM and phospho-ERK1/2 and promotes MEK-ERK-dependent proteasomal degradation
  of BIM; ERK pathway dependence shown by MEK inhibition. **Direct** for the
  ERK-phosphorylation/proteasome mechanism; organism and cell type (rat neuronal) are off
  the target context, so it corroborates rather than establishes the epithelial case.
- PMID 17881896 (DOI: 10.4161/cc.6.18.4728): review/background, mammalian. Describes BIM
  splice variants and argues BIM acts chiefly by binding pro-survival BCL2 proteins, and
  that ERK1/2-dependent phosphorylation of BIM-EL first dissociates it from pro-survival
  proteins and then targets it for destruction. Review, not primary data; used only as
  mechanistic framing of the two supporting primary studies above.
- PMID 22349704 (DOI: 10.1242/jcs.092098): human neuronal tumour lines (SH-EP, STA-NB15),
  experimental with inducible FOXO3-ER and FOXO3 knockdown/dominant-negative. BCL2L11 is a
  transcriptional target of FOXO3, and BIM induction is required for FOXO3-driven ROS and
  apoptosis. **Direct** for FOXO3 to BCL2L11 transcription; establishes that the AKT arm
  reaches BIM **indirectly, with FOXO3 as the named intermediate** (AKT inactivates FOXO3,
  which otherwise transcribes BCL2L11). Context is neuronal, not lung epithelium.
- PMID 25299770 (DOI: 10.1038/cddis.2014.389): human ovarian carcinoma lines
  (IGROV1-R10, SKOV3), experimental. miR-491-5p targets EGFR, and the consequent inhibition
  of downstream AKT and MAPK signalling causes BIM to accumulate **in its dephosphorylated
  form**; in SKOV3, where AKT and MAPK remain active, BIM is not induced and cells survive,
  and sensitivity is restored by inhibiting both AKT and MAPK. Direct for joint AKT+ERK
  restraint of BIM and for accumulation-by-dephosphorylation; epithelial carcinoma but
  ovarian, not lung.
- PMID 21659544 (DOI: 10.1182/blood-2011-01-327197): human multiple myeloma cell lines,
  experimental (ABT-737, siRNA, co-immunoprecipitation). The *distribution* of BIM between
  MCL1 and BCL-xL/BCL2 determines which pro-survival protein the cell depends on, and
  acquired ABT-737 resistance proceeds by redistributing BIM onto MCL1. **Direct** for
  MCL1/BCL2/BCL-xL sequestration of BIM as an inhibitory mechanism acting on a pre-existing
  BIM pool. Haematological context.
- PMID 17289999 (DOI: 10.1126/science.1133289): mouse and human cells including knockouts,
  experimental. BH3-only proteins including BIM initiate apoptosis primarily by engaging the
  multiple pro-survival BCL2 relatives that guard BAX and BAK. **Direct** for the
  sequestration model; supports representing BCL2 and MCL1 as inhibitors of *active* BIM.
- PMID 12242151 (DOI: 10.1016/s1535-6108(02)00127-7): human (Jurkat) and mouse systems,
  experimental BH3-peptide study. BIM-class BH3 domains can directly activate BAX/BAK,
  whereas BAD-class domains sensitise by occupying the pocket of anti-apoptotic members.
  Direct for BIM's position as an activator-class BH3 protein whose availability is the
  controlled variable; also the basis for treating the existing BAD node differently
  from BIM.

**Q3 — de-repression on driver-kinase inhibition**

- PMID 17973572 (DOI: 10.1371/journal.pmed.0040315): as above — the primary oncogene-addicted
  demonstration. BIM up-regulation on gefitinib is necessary for apoptosis in EGFR-mutant
  NSCLC. The abstract reports "up-regulation" without resolving the transcriptional versus
  post-translational split.
- PMID 25915848 (DOI: 10.1038/onc.2015.120): resolves the mechanism on the post-translational
  side in EGFR-mutant lung cancer — ERK-dependent Ser69 phosphorylation controls BIM protein
  stability, and ERK inhibition restores BIM and TKI sensitivity.
- PMID 25432173 (DOI: 10.1158/0008-5472.CAN-14-2004): human glioblastoma cells (patient-derived
  and genetic models) plus xenografts, experimental. In acquired EGFR-TKI resistance,
  urokinase-receptor signalling re-activates MAPK, and ERK1/2 phosphorylation suppresses BIM
  levels; siRNA against uPA reverses this, and MEK inhibition or a BH3-mimetic resensitises
  resistant cells. Direct for "re-activated ERK suppresses BIM" as the resistance mechanism in
  an oncogene-addicted setting; glioblastoma rather than NSCLC.

**Q4 — MYC necessity**

- No retrieved study tests whether MYC loss abolishes BIM-dependent apoptosis. The decisive
  experiment was not located in this bounded retrieval, so the claim is recorded as not
  established. The positive evidence above shows apoptosis-competent BIM arising in
  settings where the driving kinase cascade (and therefore its downstream transcriptional
  output) is being switched off — [17973572], [25915848], [25432173] — which is
  inconsistent with MYC being a hard requirement, but this is an inference from
  de-repression experiments, not a direct MYC-knockout test.

### Conflicting or context-specific evidence

- Mechanism of BH3-only action: [12242151] supports a direct-activation role for BIM-class
  BH3 domains on BAX/BAK, whereas [17289999] argues BIM acts primarily by engaging
  pro-survival relatives. Both are compatible with the recommended rule, since both make
  BIM activity contingent on *not* being held by BCL2/MCL1; the disagreement concerns the
  downstream step (BIM to BAX/BAK), which this edge does not encode.
- Context transfer: the cleanest ERK-Ser69-degradation data in the target tissue is
  [25915848] (EGFR-mutant lung); the FOXO3 transcriptional arm [22349704] is neuronal and
  the sequestration data [21659544] is myeloma. The AKT arm is therefore better evidenced
  as *indirect via FOXO3* than as a lung-specific measurement.
- ALK specificity: no ALK-rearranged or crizotinib/alectinib study was retrieved within the
  search budget. The oncogene-addiction evidence is EGFR-mutant NSCLC [17973572, 25915848]
  and EGFR-mutant glioblastoma [25432173]. Transfer to EML4-ALK rests on shared downstream
  MAPK/AKT wiring, which is an assumption, not a measurement.
- Both routes operate: [25299770] shows BIM accumulating in dephosphorylated form when AKT
  and MAPK are jointly inhibited, and [22349704] shows genuine FOXO3-driven BCL2L11
  transcription. The post-translational route is the faster and better-evidenced one in
  epithelial tumour cells; a Boolean model cannot and need not separate them, and
  `!(AKT1 | ... | MAPK1 | MAPK3 | ...)` subsumes both.
- Residual role for MYC: the prior `MYC__BCL2L11.md` finding (constitutive promoter
  occupancy, sensitising not sufficient) is not contradicted by anything here. The
  recommendation is to document MYC to BCL2L11 as a graded sensitising mechanism outside
  the Boolean rule, not to deny it.

### Excluded references

- PMID 12932319 (DOI: 10.1016/s0960-9822(03)00535-9): off-topic — PP2A dephosphorylation of
  KSR1 and RAF1 at 14-3-3 sites; contains no BIM/BCL2L11 content.
- PMID 19074899 (DOI: 10.1158/0008-5472.CAN-08-1954): off-topic — let-7i microRNA as a
  chemoresistance biomarker in ovarian cancer; no BIM content.
- PMID 15947788 (DOI: 10.1038/sj.cdd.4401688): abstract insufficient — News/commentary item
  on ERK versus JNK phosphorylation of Bim with no abstract text available; title-only.
- PMID 27077907 (DOI: 10.1001/jamaoncol.2016.0016): abstract insufficient — no abstract text
  available for this lung adenocarcinoma BIM-deletion letter; the same clinical claim is
  covered by the abstracted meta-analyses cited above.
- PMID 24425048 (DOI: 10.1158/0008-5472.CAN-13-1449): off-topic for this question —
  miR-148a targeting of MIG6 and BIM in glioblastoma; microRNA-level control is outside the
  modelled regulator set.
- PMID 24769730 (DOI: 10.1038/cdd.2014.49): off-topic context — Keap1 degradation and
  JNK1-dependent BIM/PUMA induction in hepatocyte lipoapoptosis; neither the tissue nor the
  perturbation matches the modelled context.

### Open questions for researcher judgment

- The decisive MYC test (does MYC loss abolish TKI-induced, BIM-dependent apoptosis in
  EGFR- or ALK-driven NSCLC?) was not located within the two-search budget. The
  recommendation to drop the MYC conjunct therefore rests on absence of a necessity
  demonstration plus the de-repression evidence, not on a published negative result.
- No ALK-rearranged primary study was retrieved. If the researcher wants ALK-specific
  confirmation that crizotinib/alectinib-induced apoptosis is BIM-dependent, that is a
  separate targeted review.
- Whether BCL2 and MCL1 should both remain as inhibitors of BCL2L11, or whether the
  sequestration relationship is better modelled as the existing reciprocal inhibition pair
  (`BCL2L11 -| MCL1`, `MCL1 -| BCL2L11`), is a modelling choice this review does not settle;
  [21659544] shows the partitioning is quantitative and competitive, which Boolean mutual
  inhibition only approximates.
- BCL-xL (BCL2L1) appears repeatedly as a BIM sequestering partner [21659544, 25299770] but
  is not a node in the current topology. Whether to add it is a structural question for
  topology review, not for this rule-form decision.
- Only abstracts were reviewed. The Ser69 stoichiometry and the relative contribution of
  transcriptional versus post-translational BIM accumulation after TKI would require full
  text to quantify.

```yaml
{
  "verdict": "supported",
  "interaction_type": "inhibition",
  "confidence": "high",
  "supporting_pmids": ["17973572", "25915848", "25432173", "34722761", "26287412", "26148607", "22349704", "25299770", "21659544", "17289999", "12242151", "12591950", "29048431", "17881896"],
  "excluded_pmids": ["12932319", "19074899", "15947788", "27077907", "24425048", "24769730"],
  "edge": ["survival_signalling", "candidate", "BCL2L11"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
