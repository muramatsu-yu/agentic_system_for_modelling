## Edge: MYC -> BCL2

**Verdict:** contradicted
**Interaction type:** unclear
**Confidence:** medium

### Evidence summary

Proposed sign for the model: none (remove edge). Directness: no retrieved source demonstrates c-Myc occupancy or repression at the BCL2 promoter; the only direct molecular interaction found runs in the opposite direction (Bcl2 protein binding and stabilising c-Myc protein). Boolean role: n.a. Operates in a viable proliferating cell without an additional stress signal: no.

Retrieval found no experimental support for a standing MYC-mediated repression of BCL2 in any cell type, and in particular none in lung cancer. The most context-relevant source is a human lung cancer study in which c-Myc and Bcl2 act cooperatively, not antagonistically: Ser70-phosphorylated Bcl2 binds c-Myc and extends c-Myc protein half-life, so the documented causal arrow is BCL2 -> MYC and positive [15210690]. Four further independent studies across erythroleukaemia, acute promyelocytic leukaemia, colorectal cancer and diffuse large B-cell lymphoma show c-Myc and Bcl-2 being lost together, not reciprocally, when an upstream survival pathway is shut down [9590129, 27548348, 28282916, 35953760], and a rat liver epithelial transformation study shows myc and bcl-2 cooperating as oncogenes [10910950]. The supplied genome-wide Myc binding atlas [17093053] is a ChIP-PET survey in B lymphoid cells whose abstract neither names BCL2 as a bound locus nor assigns a direction of regulation; its PubMed Central full text returned empty on retrieval, so it cannot be used to substantiate repression of BCL2 at the level of access available here. The database inhibition sign therefore appears to rest on genome-wide binding inference rather than a validated repression event.

### Supporting evidence

- PMID 15210690 (DOI: 10.1074/jbc.M404056200): Human lung cancer cell lines (including small cell lung carcinoma lines), experimental in vitro study with RNA interference, kinase inhibitors and co-immunoprecipitation. NNK carcinogen exposure drives ERK1/2- and PKC-alpha-dependent phosphorylation of Bcl2 at Ser70 and of c-Myc at Thr58/Ser62; phospho-Ser70 Bcl2 interacts directly with c-Myc in the nucleus and at the outer mitochondrial membrane and significantly increases c-Myc protein half-life, with the pair cooperatively promoting survival and proliferation. Direct evidence, and directly against the reviewed edge: the demonstrated causal relation is BCL2 -> MYC, positive, in the project's own tissue of interest. No repression of BCL2 by MYC is reported.
- PMID 9590129 (DOI: 10.1002/(sici)1097-0215(19980518)76:4<523::aid-ijc14>3.0.co;2-8): Mouse erythroleukaemia (MEL) cells, experimental study of PU.1-induced apoptosis with semi-quantitative RT-PCR and rescue by forced expression. c-myc and bcl-2 transcripts fall together during apoptosis, and forced expression of either c-myc or bcl-2 independently protects cells from death; when serum prevented apoptosis, neither gene was downregulated. Indirect for the edge, but positively correlated behaviour of the two genes and an explicitly anti-apoptotic role for c-Myc are incompatible with constitutive MYC repression of BCL2.
- PMID 27548348 (DOI: 10.1097/CAD.0000000000000426): Human acute promyelocytic leukaemia NB4 cells, experimental pharmacological study (PRIMA-1, p53 reactivation). Anti-apoptotic Bcl-2 and XIAP and proliferative c-Myc protein levels all decrease together downstream of NF-kappaB inhibition. Indirect; shows co-regulation in the same direction rather than MYC-driven BCL2 loss.
- PMID 28282916 (DOI: 10.3390/ijms18030570): Human colorectal cancer cell lines and BALB/c nude mouse xenografts, RNA interference knockdown of glyoxalase I with western blot and qRT-PCR. c-Myc and Bcl-2 are both downregulated in parallel in vitro and in tumours, while STAT1, p53 and Bax rise. Indirect; again positive covariation of MYC and BCL2.
- PMID 35953760 (DOI: 10.1631/jzus.B2200016): Human diffuse large B-cell lymphoma cell lines and xenograft mice, experimental combination study (chidamide plus venetoclax). Combination therapy reduces MYC, TP53 and BCL2 protein together while increasing BIM and inducing apoptosis. Indirect; MYC and BCL2 fall together, and BIM induction here accompanies MYC loss rather than MYC gain.
- PMID 10910950 (DOI: none): Rat liver epithelial cells (WB-F344), experimental transfection and soft-agar transformation study. v-myc and human bcl-2 cooperate in neoplastic transformation; neither alone sufficed for anchorage-independent growth. Indirect, non-human, but another instance of MYC and BCL2 acting together rather than MYC suppressing BCL2.

### Conflicting or context-specific evidence

- No retrieved study reports the reviewed relationship in the reviewed direction and sign, so there is no genuine two-sided conflict to adjudicate; the conflict is between the database annotation and the retrieved literature.
- The supplied genome-wide binding survey [17093053] remains a possible origin of the annotation. Myc occupies more than 4,000 genomic loci in that dataset, mostly at CpG-island proximal promoters, and only 668 loci were resolved into direct regulated targets by combining binding with expression. Occupancy at a promoter in a B lymphoid tumour line is not evidence of repression, is not resolved for BCL2 in the accessible text, and would not transfer automatically to ALK-positive lung adenocarcinoma.
- Context caveat for the strongest contrary source [15210690]: the cooperative Bcl2/c-Myc mechanism there is elicited by the tobacco nitrosamine NNK and depends on ERK1/2 and PKC-alpha activity. The project model already contains MAPK1/3 -> BCL2, so this source reinforces the MAPK-driven positive arm of BCL2 regulation rather than any MYC-driven negative arm.
- Modelling-specific point requested by the task: because the model also encodes STAT3 -> BCL2 and MAPK1/3 -> BCL2 as activators, a hard MYC negation would have to override two activator inputs that are themselves well supported in this lineage. Nothing retrieved justifies giving MYC that dominance; the lung-cancer evidence points the other way, with ERK activity promoting a Bcl2 state that stabilises c-Myc.

### Excluded references

- PMID 17093053 (DOI: 10.1073/pnas.0604129103): abstract insufficient. Genome-wide ChIP-PET Myc binding map in human B lymphoid tumour cells; the abstract does not name BCL2 among bound or regulated loci and assigns no direction or sign to any individual target. PubMed Central full text (PMC1635161) was requested and returned an empty body, so only abstract-level access was obtained. Cannot substantiate repression of BCL2.
- PMID 9308249 (DOI: 10.1007/978-3-642-60801-8_26): abstract insufficient. Conference-volume review on Myc/Max and bcl-2 in drug-induced myeloma apoptosis with no abstract available in the record; adjudicating from the title alone is not permitted.
- PMID 20700417 (DOI: 10.4061/2010/146418): off-topic. Biophysical study of porphyrin drug binding to G-quadruplex DNA formed by synthetic C-myc and Bcl2 promoter oligonucleotides; concerns ligand-quadruplex stoichiometry and ionic strength, not regulation of BCL2 by MYC protein.
- PMID 15788686 (DOI: 10.1158/1078-0432.CCR-04-1668): off-topic for this edge. Multiple myeloma 4-hydroxytamoxifen study reporting c-Myc downregulation with BimS induction and Mcl-1 loss; it addresses Mcl-1 and Bim rather than BCL2 and is used in the companion MYC/BCL2L11 review.

### Open questions for researcher judgment

- A single bounded search was permitted for this edge, so absence of direct promoter-repression evidence here is not formal proof that none exists. A targeted check of the original source database record would establish whether the inhibition sign came from the ChIP-PET atlas, from a text-mining co-mention, or from a specific repression paper not surfaced by a title-scoped query.
- If the curation team wishes to retain any MYC influence on apoptotic balance in this model, the retrieved evidence favours routing it through BCL2L11 rather than through BCL2, and favours treating MYC and BCL2 as positively coupled in lung cancer.
- Whether the Bcl2-to-c-Myc stabilisation arm reported in lung cancer [15210690] should itself be represented is a separate topology question; a report for BCL2 -> MYC already exists under this session and was not re-examined here.

```yaml
{
  "verdict": "contradicted",
  "interaction_type": "unclear",
  "confidence": "medium",
  "supporting_pmids": ["15210690", "9590129", "27548348", "28282916", "35953760", "10910950"],
  "excluded_pmids": ["17093053", "9308249", "20700417", "15788686"],
  "edge": ["MYC", "inhibition", "BCL2"],
  "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"
}
```
