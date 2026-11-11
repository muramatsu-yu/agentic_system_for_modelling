## Edge: ALK -> PIK3R1

**Verdict:** context-dependent
**Interaction type:** binding
**Confidence:** low

Candidate edge (proposed seed PIK3R1 / p85alpha), literal triple [ALK, stimulation, PIK3R1]. Access level: abstract-only for every article cited below (PubMed metadata/abstracts; no full text or supplementary tables were opened in this review). Searches: two bounded PubMed searches plus one pubmed_pubmed related-article lookup seeded from 16135792. Context articles 27811184 and 16135792 were supplied by the orchestrator.

### Evidence summary
Based on articles retrieved from PubMed, physical association between ALK and the class IA PI3K regulatory subunit p85 is documented almost only for the lymphoma fusion NPM-ALK. Reported mechanisms are binding of the p85 SH3 domain to truncated ALK, and p85alpha SH2/SH3-dependent recruitment into an FTK-associated adaptor network (Shc, c-Cbl, Gab2). Proteomic and co-immunoprecipitation studies of NPM-ALK also recover PI3K, but the abstracts do not name the regulatory isoform. For EML4-ALK in NSCLC, no abstract we found shows direct EML4-ALK binding to PIK3R1 specifically. EML4-ALK-dependent PI3K-AKT pathway activity is reported at the functional level only, and one H2228 study found AKT activity largely persisted after ALK inhibition. Existence (as a complex/binding) and direction (ALK upstream of p85) are supported for NPM-ALK. The sign "stimulation" is plausible as recruitment that activates the associated p110, but it is not demonstrated for PIK3R1 itself in the EML4-ALK context. Which isoform carries signal in EML4-ALK cells (PIK3R1 vs PIK3R2) is unresolved from abstracts.

### Supporting evidence
- PMID 15680399 (DOI: 10.1016/j.mrfmmm.2004.09.011): Human; ALCL context, t(2;5) NPM-ALK (truncated ALK kinase domain). Experimental binding study: truncated ALK homodimer binds the SH3 domain of the p85 regulatory subunit of PI3K. Direct physical binding, but p85 isoform (alpha vs beta) not specified in the abstract. NPM-ALK, not EML4-ALK. Abstract only.
- PMID 16135792 (DOI: 10.1128/MCB.25.18.8001-8008.2005): Murine/human hematopoietic cell lines and murine bone marrow; mainly BCR/ABL, with NPM/ALK named among the fusion tyrosine kinases studied. Experimental mutagenesis: p85alpha (PIK3R1 product) forms a complex with the FTK-associated protein network, which leads to constitutive p110 activation. N-/C-SH2 plus SH3 mutations in p85alpha stop it interacting with BCR/ABL and other FTKs and stop it binding the adaptors Shc, c-Cbl and Gab2, while p110alpha binding is kept. Direct-or-adaptor-mediated (network-level) association, specific to p85alpha. Mechanistic and functional data are shown mainly for BCR/ABL; the abstract does not give details of the NPM/ALK experiment. Abstract only.
- PMID 14968112 (DOI: 10.1038/sj.onc.1207398): Human NPM-ALK+ ALCL cell line; anti-ALK co-immunoprecipitation with tandem MS, confirmed by western blot/reciprocal IP. PI3-K is recovered in the NPM-ALK immunocomplex together with Grb2, IRS, Jak2/3, Stat3 and PLCgamma1. Shows a complex (direct or adaptor-mediated not resolved). PI3K subunit/isoform not specified in the abstract. NPM-ALK. Abstract only.
- PMID 17086210 (DOI: 10.1038/sj.onc.1210095): Mouse NIH3T3 / transfected cells; NPM-ALK mutagenesis. A transformation-defective NPM-ALK mutant (lacking its SNT-binding sites) still interacted with PI3K and PLCgamma, which the authors describe as previously established NPM-ALK partners. Complex-level association only, PI3K subunit not specified. NPM-ALK. Abstract only.
- PMID 26019170 (DOI: 10.1158/1078-0432.CCR-15-0016): Human EML4-ALK+ NSCLC cell lines and Ba/F3 cells with forced EML4-ALK expression; alectinib, ALK siRNA, PI3K-AKT and MEK-ERK inhibitors. EML4-ALK raises PD-L1 by activating PI3K-AKT and MEK-ERK. Indirect, pathway-level evidence that EML4-ALK drives PI3K-AKT signalling in the disease context. No PI3K subunit identified, and nothing on PIK3R1 binding. Abstract only.

### Conflicting or context-specific evidence
- Fusion-partner context: all physical-association evidence (15680399, 16135792, 14968112, 17086210) concerns NPM-ALK, which is cytoplasmic/nuclear in T-cell lymphoma. None directly tests EML4-ALK in lung adenocarcinoma cells. The EML4-ALK V1 H3122 interactome (27811184; DOI: 10.1126/scisignal.aaf5011) is the most context-matched dataset. Its abstract does not name any PI3K regulatory subunit. A sibling report states that the dataset lists PIK3R2 rather than PIK3R1. That claim was not re-verified in this review (no full text or supplementary tables opened), so 27811184 is recorded as excluded, not as supporting.
- Persistence of PI3K-AKT after ALK inhibition: in EML4-ALK+ H2228 cells (24972969; DOI: 10.1007/s13277-014-2252-y; human NSCLC cell line, abstract only), genetic or pharmacological ALK inhibition removed pSTAT3 and pERK but did not suppress AKT activity. RNAi against PI3K pathway components restored TAE684 sensitivity. So in at least some EML4-ALK lines, PI3K-AKT is partly ALK-independent, which weakens a strict ALK -> p85 -> PI3K logic in the Boolean model. The abstract does not say which PI3K component was knocked down.
- Adaptor preference in full-length ALK (neuroblastoma): in ALK-mutant neuroblastoma (37686528; DOI: 10.3390/cancers15174252; abstract only), ALK preferentially phosphorylated GAB1/GAB2/FRS2 to drive RAS-MAPK, while IGF1R preferentially used IRS2 to drive PI3K-AKT. In SK-N-SH neuroblastoma (15226403; DOI: 10.1242/jcs.01183; abstract only), agonist-activated full-length ALK phosphorylated and bound IRS-1, Shc and c-Cbl, but growth and neurite outgrowth were wortmannin-insensitive. Both are full-length receptor ALK, not the fusion. They suggest that PI3K coupling via adaptors may be secondary to MAPK coupling in some ALK contexts.
- In vivo EML4-ALK mouse lung adenocarcinoma (20952506; DOI: 10.1158/0008-5472.CAN-10-1671; abstract only): combined PI3K/AKT plus MEK/ERK inhibition did not cause significant tumour regression, whereas ALK inhibition did. This does not refute ALK -> PI3K coupling, but it argues against PI3K being the main ALK effector for tumour maintenance.

### Excluded references
- PMID 27811184 (DOI: 10.1126/scisignal.aaf5011): context-matched EML4-ALK (H3122) interactome/phosphoproteome, but the abstract does not mention PIK3R1, PIK3R2 or p85. Whether PIK3R2 (not PIK3R1) is listed was not verified here: supplementary data not accessed. Abstract insufficient for this edge.
- PMID 17353907 (DOI: 10.1038/sj.onc.1210346): NPM/ALK -> mTOR mainly via MEK/ERK, with minor PI3K/AKT contribution. Pathway-level only, no p85 or subunit data. Off-topic for subunit coupling.
- PMID 16818631 (DOI: 10.1158/0008-5472.CAN-05-3018): NPM-ALK/PI3K/AKT -> mTOR in ALCL. Downstream of PI3K, no regulatory-subunit data. Off-topic.
- PMID 12181047 (DOI: 10.1046/j.1365-2141.2002.03671.x): differential gene expression in NPM-ALK+ ALCL. PI3K mentioned speculatively only. Off-topic.
- PMID 26147305 (DOI: 10.1371/journal.pone.0132330): rhabdomyosarcoma, full-length ALK, pathway-level PI3K/AKT. No p85 data, off-context.
- PMID 25961555 (DOI: 10.2741/4369): review on ALK and RNA-binding proteins. Background only, off-topic.
- PMID 34130229 (DOI: 10.1016/j.cancergen.2021.05.010): case report, EML4-ALK V3 with PIK3CA E542K. Concerns the catalytic subunit downstream, not ALK-p85 coupling.
- PMID 31366041 (DOI: 10.3390/cancers11081074): review of ALK fusion transcriptional roles. Background only, no primary p85 data.
- PMID 38399413 (DOI: 10.3390/ph17020197): ceritinib in ALK-independent cholangiocarcinoma. Off-topic.
- PMID 22553343 (DOI: 10.1158/1078-0432.CCR-11-2972): EGFR/HGF bypass signalling in EML4-ALK cells. Concerns bypass receptors, not ALK-p85.
- PMID 22435662 (DOI: 10.1111/j.1349-7006.2012.02279.x): review on ligand-triggered resistance. Background only.
- PMID 22154278 (DOI: 10.1016/j.cllc.2011.09.004): NSCLC targeted-therapy review. Off-topic.
- PMID 20551945 (DOI: 10.1038/nrclinonc.2010.64): NSCLC targeted-therapy review. Off-topic.
- PMID 23394083 (DOI: 10.2174/13816128113199990343): NSCLC targets review. Off-topic.
- PMID 27626312 (DOI: 10.18632/oncotarget.11913): SLC3A2-NRG1 fusion. Off-topic.
- PMID 42683163 (DOI: 10.3389/fchem.2026.1870293): computational/experimental ALK inhibitor discovery in neuroblastoma, with downstream PI3K/AKT readouts only. Off-topic.
- PMID 41720062 (DOI: 10.1016/j.compbiolchem.2026.108960): computational ALK inhibitor screen (thyroid cancer). Computational prediction, off-topic.
- PMID 40978038 (DOI: 10.3389/fonc.2025.1619703): bioinformatic ALK expression in cervical lesions. Off-topic.
- PMID 40927719 (DOI: 10.3389/fimmu.2025.1649445): structural/STRING biomarker profiling. Computational co-association only.
- PMID 40113795 (DOI: 10.1038/s41419-025-07513-3): BCL-2 family dependence after ALK-TKI in ALK+ NSCLC. PI3K/AKT reactivation is mentioned, but there are no p85 data. Off-topic for this edge.
- PMID 39949054 (DOI: 10.1080/14740338.2025.2467830): pharmacovigilance and drug-gene network. Computational, off-topic.

### Open questions for researcher judgment
- Isoform: does the EML4-ALK V1 complex in NSCLC cells recruit p85alpha (PIK3R1), p85beta (PIK3R2) or both? The abstract evidence names p85alpha only in the NPM-ALK/FTK context (16135792). The PIK3R2 listing in 27811184 needs checking against that paper's supplementary tables before any isoform is chosen.
- Route: direct pTyr-SH2/SH3 binding to EML4-ALK versus adaptor-mediated recruitment (GAB1/GAB2, IRS1/2, FRS2). Abstracts here cannot resolve this for EML4-ALK. Neuroblastoma data suggest GAB/FRS2 usage that favours MAPK.
- Boolean-logic consequence: given reports of ALK-independent AKT persistence in some EML4-ALK lines (24972969), should PI3K activity in the model depend solely on ALK? This is a modelling decision, not an evidence question.
- Whether it is acceptable to transfer NPM-ALK binding evidence to EML4-ALK, given the different subcellular localisation (EML4-ALK V1 cytoplasmic/condensate-associated) and cell lineage.

```yaml
{"verdict": "context-dependent", "interaction_type": "binding", "confidence": "low", "supporting_pmids": ["15680399", "16135792", "14968112", "17086210", "26019170"], "excluded_pmids": ["27811184", "17353907", "16818631", "12181047", "26147305", "25961555", "34130229", "31366041", "38399413", "22553343", "22435662", "22154278", "20551945", "23394083", "27626312", "42683163", "41720062", "40978038", "40927719", "40113795", "39949054"], "edge": ["ALK", "stimulation", "PIK3R1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
