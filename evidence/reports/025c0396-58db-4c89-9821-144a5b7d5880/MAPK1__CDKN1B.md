## Edge: MAPK1 -> CDKN1B

**Verdict:** context-dependent
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK1, stimulation, CDKN1B] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 7 unique references, and all 7 were retrieved. Only one of them [23029392] directly involved ERK, so one search_articles call was made: p27/p27Kip1/Kip1 AND ERK/ERK2/MAP kinase in title, with degradation/phosphorylation/stability. It returned 33 hits; the first 8 plus one later hit [9264403] were screened by metadata. Access was abstract-level only; no full text was read. The paralog edge MAPK3 -| CDKN1B is inhibition.

### Evidence summary
The sign of the ERK1/2 effect on p27Kip1 depends on context. In proliferative and oncogenic signalling, ERK lowers p27 function or abundance. Oncogenic Ras shortened p27 half-life through the MAP kinase pathway (blocked by a MEK inhibitor), and MAP kinase-phosphorylated p27 could not bind or inhibit CDK2 [9264403]. Estrogen drove ERK1/2-dependent p27 Thr187 phosphorylation and SKP2-mediated degradation in endometrial cancer cells [23029392]. ERK controlled the SKP2/p27 axis in glioblastoma cells, where active ERK kept p27 low [28116547]. In growth-arrest and hypertrophy settings (high glucose in mesangial cells, angiotensin II in proximal tubular cells, sanguinarine in smooth muscle cells), ERK1/2 activity was instead needed for p27 induction. In mesangial cells ERK1/2 phosphorylated p27 at Ser178, which increased p27 expression [12856081, 10906152, 18237541]. Most of the other linked references concern CDK2, AKT or unidentified kinases rather than ERK. For growth-factor/oncogene-driven epithelial cancer cells, which is this model's context, the abstracts favour inhibition: ERK promotes p27 degradation and relieves CDK2 inhibition. This matches the MAPK3 -| CDKN1B paralog edge. Proposed sign for the model: inhibition (the database "stimulation" reflects non-transformed hypertrophy/arrest contexts). Directness: partly direct (ERK/MAP kinase phosphorylates p27 in vitro, [9264403, 12856081]) and partly indirect: ERK-dependent Thr187 phosphorylation is classically carried out by cyclin E-CDK2 [9192873], and degradation runs through SCF-SKP2 [23029392, 28116547]. Boolean role: amplifying/permissive. ERK promotes p27 loss together with CDK2 and SKP2 activity; no abstract shows ERK alone is sufficient to remove p27.

### Supporting evidence
- PMID 9264403 (DOI: 10.1038/sj.onc.1201228): Rat fibroblasts with conditional oncogenic Ras, anchorage-independent growth; experimental (MEK inhibitor, cAMP agents, in vitro kinase assay). Oncogenic Ras shortened p27Kip1 protein half-life without changing its mRNA, and blocking MAP kinase activation prevented this. MAP kinase phosphorylated p27 in vitro, and the phosphorylated p27 could not bind or inhibit CDK2. Direct phosphorylation plus degradation; inhibition; oncogenic context.
- PMID 23029392 (DOI: 10.1371/journal.pone.0046072): Human endometrial carcinoma cell lines and primary endometrial epithelial cells, estrogen stimulation; experimental (knockdowns). Estrogen induced MAPK-ERK1/2-dependent p27 Thr187 phosphorylation, the prerequisite for SCF-Skp2/Cks1 ubiquitylation and degradation; Skp2 knockdown prevented p27 loss. Indirect (via T187/SKP2); inhibition; epithelial cancer context.
- PMID 28116547 (DOI: 10.1007/s12035-017-0407-8): Human A172 and U87 glioblastoma cells; experimental (siRNA, U0126, constitutively active ERK). 14-3-3beta depletion lowered p-ERK, raised p27 and lowered SKP2. MEK inhibition reproduced this, and active ERK reversed the senescence phenotype. Indirect via SKP2; inhibition; tumour-cell context.
- PMID 12856081 (DOI: 10.1007/s00125-003-1163-z): Mouse mesangial cells (p27+/+ and p27-/-), high glucose; experimental (phospho-site mutants). High glucose activated ERK1/2, which phosphorylated p27 in vitro and in vivo at Ser178 and increased its expression, driving G1 arrest and hypertrophy rather than proliferation. Direct; activation (stabilisation); non-transformed hypertrophy context.
- PMID 10906152 (DOI: 10.1681/ASN.V1181387): Mouse and porcine proximal tubular cells (MCT, LLC-PK1), angiotensin II or H2O2; experimental (PD98059, antisense p44/42 MAPK). p44/42 MAP kinase activation was required for angiotensin II- and H2O2-induced p27 expression, G1 arrest and hypertrophy. Indirect; activation; non-transformed hypertrophy context.
- PMID 18237541 (DOI: 10.1016/j.abb.2008.01.008): Human vascular smooth muscle cells, sanguinarine; experimental. Sanguinarine-induced G1 arrest came with Ras/ERK activation and p27 induction. Indirect; activation; drug-induced arrest context.
- PMID 9192873 (DOI: 10.1101/gad.11.11.1464): Mouse fibroblasts and in vitro kinetics; experimental. Cyclin E-CDK2 phosphorylates p27 at Thr187, which leads to p27 elimination and G1/S progression. Does not involve ERK, but identifies CDK2 as the Thr187 kinase. ERK-dependent Thr187 phosphorylation [23029392] is therefore likely indirect.

### Conflicting or context-specific evidence
- Sign conflict by context: ERK lowers p27 in oncogenic Ras-transformed fibroblasts, estrogen-stimulated endometrial cancer cells and glioblastoma cells [9264403, 23029392, 28116547]. ERK raises p27 in hyperglycaemic mesangial cells, angiotensin II-treated tubular cells and sanguinarine-treated smooth muscle cells [12856081, 10906152, 18237541]. The positive-sign contexts are non-transformed cells undergoing hypertrophy or drug-induced arrest, not oncogenic growth-factor signalling.
- Ser10 phosphorylation stabilises p27 [10831586]; the anti-HER2 study [12700233] links Ser10 gain and Thr187 loss to p27 accumulation. Neither abstract identifies ERK as the Ser10 kinase, so they do not settle the ERK sign.
- No reviewed abstract is from NSCLC or ALK-fusion cells.

### Excluded references
- PMID 10831586 (DOI: 10.1074/jbc.M001144200): p27 Ser10 is the major phosphorylation site and increases p27 stability; attributed to an unidentified proline-directed kinase. ERK is not identified; abstract insufficient for this edge.
- PMID 15212693 (DOI: 10.1186/1471-2105-5-79): Phospho.ELM phosphorylation-site database. Not primary evidence.
- PMID 12042314 (DOI: 10.1074/jbc.M203668200): Akt phosphorylates p27 at Thr198 (also Ser10/Thr187), promoting 14-3-3 binding and cytoplasmic localisation. Concerns AKT, not ERK; off-topic for this edge.
- PMID 12700233 (DOI: 10.1074/jbc.M300848200): HER2-overexpressing breast cancer; anti-HER2 antibody stabilises p27 (lower Thr187, higher Ser10 phosphorylation). ERK is not measured in the abstract; abstract insufficient for this edge.
- PMID 15735731 (DOI: 10.1038/sj.onc.1208458): EBV lymphoblastoid B cells; retinoic acid stabilises p27 via Skp2/Cks1 degradation. ERK not involved in the abstract; off-topic.
- PMID 37197981 (DOI: 10.26508/lsa.202201685): Endothelial cells under arterial shear stress; Cx37 sequesters active ERK in the cytoplasm, stabilising FOXO3a and raising p27 transcription. Implies nuclear ERK lowers p27 via FOXO3a, but in a non-cancer endothelial setting with an indirect transcriptional route; not used for the model sign.
- PMID 19904760 (DOI: 10.1002/mnfr.200900108): Rat aortic smooth muscle cells; garlic compounds prevented angiotensin II-induced p27 down-regulation and reduced ERK phosphorylation. Correlative co-mention only.
- PMID 20624000 (DOI: 10.1515/BC.2010.072): Hepatocellular carcinoma cells; miR-221/222 affect ER-stress apoptosis via p27 and MEK/ERK in parallel. Does not test ERK -> p27; off-topic.

### Open questions for researcher judgment
- Aligning MAPK1 -> CDKN1B with the paralog (MAPK3 -| CDKN1B) as inhibition matches the oncogenic-context evidence. Removing one of the paralog edges, or merging them, is a separate topology decision.
- If CDKN1B also receives AKT1 inhibition (AKT1 -> CDKN1B is reviewed separately in this session), the CDKN1B rule should treat ERK as one of several cooperating negative inputs rather than a sole determinant.
- 24 search hits beyond those screened were not reviewed (bounded retrieval).

```yaml
{"verdict": "context-dependent", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["9264403", "23029392", "28116547", "12856081", "10906152", "18237541", "9192873"], "excluded_pmids": ["10831586", "15212693", "12042314", "12700233", "15735731", "37197981", "19904760", "20624000"], "edge": ["MAPK1", "stimulation", "CDKN1B"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
