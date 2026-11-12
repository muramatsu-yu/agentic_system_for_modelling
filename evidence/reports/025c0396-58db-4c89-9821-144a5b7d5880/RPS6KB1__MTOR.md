## Edge: RPS6KB1 -> MTOR

**Verdict:** context-dependent
**Interaction type:** inhibition
**Confidence:** low

Review scope: literal OmniPath edge [RPS6KB1, inhibition, MTOR] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 56 unique references to this edge. This review covers a sample of 10 of those 56 (curated sources first), as supplied by the orchestrator. All 10 were retrieved. They did not resolve the complex, site or sign of an S6K1 effect on mTOR, so one search_articles call was made (rictor in title AND S6K1/p70S6K/S6 kinase/Thr1135 in title). It returned 8 hits, all screened by metadata. Access was abstract-level only; no full text was read.

### Evidence summary
Most of the linked sample describes the reverse direction: mTOR (mTORC1, and for some mutants mTORC2) phosphorylates and activates S6K1 at Thr389/Thr412 and Ser371. That is MTOR -> RPS6KB1 activation, already the canonical edge. Two mechanisms run from S6K1 to mTOR. (1) S6K1 phosphorylates mTOR itself at Ser2448 [15899889]; the abstract does not report any change in mTOR activity, so no sign can be assigned. (2) S6K1 directly phosphorylates the mTORC2 subunit rictor at Thr1135, downstream of mTORC1. Two studies found that the non-phosphorylatable T1135A mutant increased mTORC2-dependent AKT Ser473 phosphorylation and AKT-substrate signalling [19995915, 19720745], i.e., inhibition of mTORC2 output toward AKT. Three other studies found that T1135 phosphorylation did not change mTORC2 kinase activity or AKT phosphorylation [19935711, 20501647, 21204013]. One glioblastoma study linked T1135 phosphorylation to reduced mTORC2 assembly [27239959]. So inhibition is the only sign with any support. It applies to the mTORC2 -> AKT branch, not to mTORC1, and it is modest and contested. Proposed sign for the model: none (remove edge) for the current merged MTOR node; inhibition only if MTOR is split and the edge targets an mTORC2 node. Directness: direct (S6K1 phosphorylation of rictor Thr1135; mTOR Ser2448 phosphorylation of unknown consequence). Boolean role: amplifying/permissive at most (partial damping of mTORC2 -> AKT); no abstract shows S6K1 is sufficient to switch off mTOR.

### Supporting evidence
- PMID 15899889 (DOI: 10.1074/jbc.M501707200): Human HEK293, HeLa and breast cancer cell lines; experimental (in vitro kinase assay, rapamycin-resistant S6K, siRNA). p70S6K phosphorylated mTOR Ser2448 in vitro and was the main cellular Ser2448 kinase in response to mitogens and nutrients. Direct; establishes S6K1 -> mTOR phosphorylation. The abstract gives no functional sign.
- PMID 19995915 (DOI: 10.1128/MCB.00601-09): Human and mouse cell lines including Rictor-null cells; experimental (site mapping, in vitro and in vivo phosphorylation, T1135A mutant). S6K1 directly phosphorylated rictor Thr1135 in a rapamycin-sensitive way. Assembly, in vitro kinase activity and localization of mTORC2 were unchanged, but T1135A cells showed more mTORC2-dependent AKT phosphorylation and more FoxO/GSK3 phosphorylation. Direct; inhibition of mTORC2 -> AKT output.
- PMID 19720745 (DOI: 10.1128/MCB.00735-09): HeLa and mouse cells (wild-type and Rictor-null); experimental (LC-MS/MS, T1135A). S6K1 directly phosphorylated rictor T1135 downstream of mTORC1. T1135A increased AKT S473 phosphorylation without changing mTORC2 integrity or in vitro activity, and did not affect SGK1 or PKCalpha. Direct; modest, substrate-selective inhibition of the mTORC2 -> AKT branch, acting alongside IRS-1 feedback.
- PMID 19935711 (DOI: 10.1038/onc.2009.401): Human, mouse and rat cell lines; experimental. Rictor Thr1135 is a direct S6K1 target regulated by amino acids, growth factors and rapamycin. Phosphorylation did not cause major changes in mTORC2 kinase activity but mediated 14-3-3 binding. Direct; argues against a strong inhibitory sign.
- PMID 20501647 (DOI: 10.1158/1541-7786.MCR-09-0409): Rictor-null MEFs reconstituted with phospho-mutants, HeLa and tumour lines; experimental. T1135 phosphorylation was induced by growth factors and oncogenic Ras/PI3K, but phospho-mutants did not change growth-factor-dependent AKT phosphorylation, and the site was phosphorylated even in mTORC2-deficient cells. Argues against T1135 phosphorylation controlling mTORC2 activity.
- PMID 21204013 (DOI: 10.1007/s13238-010-0123-x): MEFs and human cells; experimental. Rictor T1135 can be phosphorylated by Akt, S6K and SGK1. It did not affect mTORC2 kinase activity toward Akt or SGK1, but disrupted the rictor-Cullin-1 E3 ligase function toward SGK1. Argues against inhibition of mTORC2 kinase output.
- PMID 27239959 (DOI: 10.1038/oncsis.2016.34): Human glioblastoma (PTEN wild-type vs mutant) cells; experimental. Higher rictor T1135 phosphorylation in PTEN wild-type cells was linked to reduced mTORC2 assembly and AKT S473 signalling; T1135A enhanced mTORC2 formation and signalling. The kinase was not identified as S6K1 in the abstract. Context-specific support for an inhibitory consequence of T1135 phosphorylation.

### Conflicting or context-specific evidence
- The studies disagree on whether rictor T1135 phosphorylation inhibits mTORC2 -> AKT signalling. Two support modest inhibition [19995915, 19720745], one supports inhibition via reduced complex assembly in glioblastoma [27239959], and three report no effect on mTORC2 kinase activity or AKT phosphorylation [19935711, 20501647, 21204013].
- No reviewed abstract shows S6K1 inhibiting mTORC1 kinase activity. In the current model MTOR -> RPS6KB1 represents mTORC1 activating S6K1. Adding RPS6KB1 -| MTOR on the same merged node creates a two-node negative feedback loop (an oscillator in asynchronous Boolean dynamics) that the reviewed abstracts do not support for mTORC1.
- The well-supported negative feedback from S6K1 onto AKT signalling (IRS-1 serine phosphorylation; rictor T1135) acts on the PI3K/mTORC2 -> AKT arm. If it is wanted in the model, a target other than the merged MTOR node fits better, and that would be a new topology decision needing its own review.
- None of the studies is in NSCLC or ALK-fusion cells.

### Excluded references
- PMID 10567431 (DOI: 10.1074/jbc.274.48.34493): Immunopurified mTOR phosphorylates and activates p70 S6 kinase alpha in vitro (Thr412). Reverse direction (MTOR -> RPS6KB1 activation).
- PMID 11914378 (DOI: 10.1074/jbc.M201745200): mTOR directly phosphorylates S6K1 Ser371, which modulates Thr389. Reverse direction.
- PMID 15896331 (DOI: 10.1016/j.bbrc.2005.04.117): Recombinant human TOR kinase activity toward S6K1 and 4EBP1 substrates (enzyme assay). Reverse direction / assay development.
- PMID 15760907 (DOI: 10.1074/jbc.M411865200): Human endometrial stromal cells; FGF9 activates mTOR -> S6K1 independently of PI3K/Akt. Reverse direction.
- PMID 28270148 (DOI: 10.1186/s12943-017-0626-7): MDM4 binds and inhibits mTORC1, reducing p70S6K1 phosphorylation. Reverse direction (mTORC1 -> S6K1); S6K1 does not act on mTOR here.
- PMID 15809305 (DOI: 10.1074/jbc.C500125200): Raptor-mTOR or rictor-mTOR phosphorylates S6K1 Thr389 depending on S6K1 structure. Reverse direction.
- PMID 10910062 (DOI: none): AKT phosphorylates mTOR Thr2446/Ser2448 within a repressor domain. Concerns AKT, not S6K1. Relevant only as background that Ser2448 lies in a region whose deletion raised mTOR activity; the abstract does not address S6K1.
- PMID 14679009 (DOI: none): Rapamycin vs kinase-inactive mTOR effects on mTOR outputs including AKT. Does not address S6K1 -> mTOR.
- PMID 16922504 (DOI: 10.1021/bi060976+): NMR structure of the mTOR FRB domain and ligand design. Off-topic.
- PMID 18691976 (DOI: 10.1016/j.molcel.2008.07.007): Kinome phosphoproteomics across the cell cycle. Off-topic; no S6K1 -> mTOR claim in the abstract.
- PMID 17141160 (DOI: 10.1016/j.devcel.2006.10.007): Mouse raptor/rictor/mLST8 knockouts; mTORC2 is required for AKT-FOXO and PKCalpha but not S6K1. Background on complex specificity; does not test S6K1 -> mTOR.

### Open questions for researcher judgment
- Whether the merged MTOR node should be split into mTORC1 and mTORC2. Only with a split does an inhibitory S6K1 -> mTORC2 edge have a defensible target.
- If the merged node is kept, removing this edge avoids an unsupported mTORC1 <-> S6K1 negative two-cycle. The S6K1 -> AKT negative feedback could then be considered separately as an explicit edge with its own review.
- The remaining 46 OmniPath-linked references were not reviewed (bounded sample); the database "inhibition" label may come from rictor-T1135 studies that were outside the sample.

```yaml
{"verdict": "context-dependent", "interaction_type": "inhibition", "confidence": "low", "supporting_pmids": ["15899889", "19995915", "19720745", "19935711", "20501647", "21204013", "27239959"], "excluded_pmids": ["10567431", "11914378", "15896331", "15760907", "28270148", "15809305", "10910062", "14679009", "16922504", "18691976", "17141160"], "edge": ["RPS6KB1", "inhibition", "MTOR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
