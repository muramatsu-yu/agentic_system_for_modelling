## Edge: RPS6KB1 -> PIK3CA

**Verdict:** contradicted
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [RPS6KB1, stimulation, PIK3CA] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links one reference [11279232], which was retrieved. That reference did not resolve direction or sign, so one search_articles call was made: S6K1/p70S6K and IRS-1 in title, with feedback or phosphorylation. It returned 18 hits; the first 10 were screened by metadata, and those cited below were read at abstract level. Access was abstract-level only; no full text was read.

### Evidence summary
The only linked reference shows PI3K acting upstream of p70S6K (PI3K/mTOR and MAPK inputs drive S6K1 Thr389 phosphorylation), plus co-immunoprecipitation of S6K1 with PI3K. That is the reverse direction plus binding, not S6K1 stimulating PI3K. The searched literature shows S6K1 acting on PI3K signalling with a negative sign. S6K1 phosphorylates IRS-1 on serine residues (e.g., Ser-1101, Ser-302, Ser-636/639). This reduces IRS-1 tyrosine phosphorylation, IRS-1-associated PI3K activity and downstream AKT phosphorylation, i.e., homeostatic negative feedback. One knock-in study [26846849] qualifies this: in liver, the major S6K site Ser-302 was dispensable, and mTORC1/S6K restrained AKT largely through IRS-independent means. Proposed sign for the model: inhibition (the database "stimulation" is not supported). Whether to keep the edge is a researcher decision (see open questions). Directness: indirect via IRS1 serine phosphorylation (IRS1 is not a model node); the feedback is only relevant where PI3K is recruited through IRS proteins. Boolean role: amplifying/permissive (a damping negative modifier). S6K1 attenuates IRS-dependent PI3K activation but is not shown to switch off PI3K on its own.

### Supporting evidence
- PMID 11279232 (DOI: 10.1074/jbc.M009047200): Mouse epidermal and fibroblast cell lines (including JNK knockout cells), UVA irradiation; experimental with inhibitors and dominant-negative mutants. Dominant-negative PI3K p85, wortmannin and rapamycin blocked UVA-induced p70S6K Thr389 phosphorylation and activation, i.e., PI3K -> S6K. p70S6K co-immunoprecipitated with PI3K. Supports the reverse direction (PIK3CA -> RPS6KB1) and a binding association, not S6K1 -> PI3K stimulation.
- PMID 17709744 (DOI: 10.1073/pnas.0706517104): Mouse liver (db/db, high-fat diet, S6K1-/-), cultured cells, human skeletal muscle during amino-acid infusion; experimental, in vitro kinase assay and site mutagenesis. S6K1 directly phosphorylated IRS-1 Ser-1101. Mutating this site largely prevented amino-acid suppression of IRS-1 tyrosine and AKT phosphorylation; siRNA against S6K1 blocked Ser-1101 phosphorylation. Direct on IRS-1; negative effect on PI3K/AKT signalling.
- PMID 18948408 (DOI: 10.1210/en.2008-0437): Mouse 3T3-L1 adipocytes with constitutively active Akt; experimental. Hyperactive mTOR/S6K1 increased IRS-1 serine phosphorylation and reduced insulin-stimulated PI3K activity. S6K1 knockdown fully restored insulin-stimulated PI3K activation. Indirect via IRS-1; negative sign on PI3K activity.
- PMID 17244624 (DOI: 10.1074/jbc.M700098200): Mouse C2C12 myotubes and HeLa cells; experimental. Lowering p70S6K activity (rapamycin, adiponectin via LKB1/AMPK/TSC2) reduced IRS-1 Ser302/Ser636/639 phosphorylation and enhanced insulin-stimulated IRS-1 tyrosine and Akt phosphorylation. Consistent with S6K-mediated negative regulation of IRS-1/PI3K signalling; indirect.
- PMID 25813876 (DOI: 10.1016/j.biocel.2015.03.006): Human SK-N-SH neuroblastoma cells and transgenic mice overexpressing alpha-synuclein; experimental. mTORC1/S6K1 activation raised IRS-1 Ser636 phosphorylation, lowered IRS-1 tyrosine phosphorylation, accelerated IRS-1 turnover and reduced insulin-Akt signalling; rapamycin blocked Ser636 phosphorylation. Indirect negative feedback.
- PMID 26846849 (DOI: 10.1074/jbc.M116.714915): Mouse liver and primary hepatocytes, IRS1 Ser302Ala knock-in, hepatic Tsc1 deletion; genetic experimental study. Amino-acid activation of mTORC1/S6K still inhibited IRS1 tyrosine phosphorylation and PI3K binding. However, Ser302 was dispensable, and mTORC1/S6K regulated hepatic Akt mostly through IRS-independent routes. Qualifies the mechanism but does not support a positive sign.

### Conflicting or context-specific evidence
- The S6K1 -| IRS-1 feedback is characterised mainly in insulin/IGF-1 and nutrient signalling (adipocytes, myotubes, liver, neuronal cells), not in RTK-fusion-driven epithelial cancer cells. In this model PI3K is driven by EML4-ALK and ERBB receptors. The reviewed abstracts do not establish whether that PI3K activation runs through IRS proteins (where the feedback would act) or through other adaptors.
- The knock-in study [26846849] shows the specific site and route can differ by tissue, and mTORC1/S6K can restrain AKT through IRS-independent mechanisms (e.g., rictor; see the separate RPS6KB1 -| MTOR report).
- No reviewed abstract reports S6K1 stimulating PI3K.

### Excluded references
- PMID 10846175 (DOI: 10.1074/jbc.M002271200): Mouse 32D hemopoietic cells; IRS-1 expression sustained p70S6K activation (IRS-1 -> S6K direction). Does not test S6K1 -> PI3K. Off-topic for the stated direction.
- PMID 27742835 (DOI: 10.1074/jbc.M116.756791): Human macrophages, IL-4 signalling; p70S6K negatively regulates IRS-2 through serine phosphorylation. Consistent with the negative sign, but concerns IRS-2 in an immune context and does not measure PI3K. Background only.

### Open questions for researcher judgment
- Keep or remove: an RPS6KB1 -| PIK3CA edge would add a negative feedback loop (PIK3CA -> AKT1 -> MTOR -> RPS6KB1 -| PIK3CA) that can produce damped or oscillatory dynamics in the asynchronous Boolean model. Removing the edge (no S6K feedback) or keeping it as inhibition depends on whether IRS-mediated feedback is judged relevant to ALK/ERBB-driven PI3K. That is a researcher decision; the database "stimulation" sign should not be used either way.
- If retained, the PIK3CA rule should combine it as a damping term (e.g., activator AND NOT RPS6KB1 only if feedback is judged dominant); the abstracts do not show the feedback is strong enough to fully suppress RTK-driven PI3K.

```yaml
{"verdict": "contradicted", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["11279232", "17709744", "18948408", "17244624", "25813876", "26846849"], "excluded_pmids": ["10846175", "27742835"], "edge": ["RPS6KB1", "stimulation", "PIK3CA"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
