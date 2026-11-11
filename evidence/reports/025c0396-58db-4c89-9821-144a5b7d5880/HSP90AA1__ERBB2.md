## Edge: HSP90AA1 -> ERBB2

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Literal queued edge: [HSP90AA1, undefined, ERBB2]. The record has 17 linked references. This review covers a curated-source-first sample of 10 (11071886, 12006493, 15632176, 16144943, 17239458, 18655187, 20159553, 20558745, 21503962, 22315411); the other 7 linked references were not supplied or reviewed. No search was performed. Source access: PubMed metadata and abstracts only.

### Evidence summary
ERBB2 is an established HSP90 client. Cytosolic HSP90 binds the ERBB2 kinase domain and stabilises both nascent and mature receptor. Disrupting the association with geldanamycin, by acetylating HSP90 (via HDAC inhibition), or with other agents leads to CHIP-dependent ubiquitination and proteasomal degradation of ERBB2, which in turn lowers PI3K-AKT output. In contrast to EGFR, mature ERBB2 depends on HSP90 regardless of its phosphorylation or kinase activity (11071886). A separate, extracellular mechanism has also been reported: secreted HSP90alpha binds cell-surface Neu/ERBB2 (with CD91) and promotes colorectal cancer cell invasion. Its sign is also positive. Proposed sign for the model: activation. Directness: direct (client-chaperone binding to the ERBB2 kinase domain).

### Supporting evidence
- PMID 11071886 (DOI: 10.1074/jbc.M006864200): COS and tumour cell lines; experimental (ErbB1/ErbB2 chimeras, cytoplasmic deletions, kinase-dead mutant). Geldanamycin sensitivity mapped to the ERBB2 kinase domain and depended on cytosolic HSP90 rather than Grp94. HSP90 co-precipitated with every geldanamycin-sensitive construct, and phosphorylated, non-phosphorylated and kinase-dead ERBB2 were equally sensitive. Direct; activation (stabilisation).
- PMID 12006493 (DOI: 10.1093/emboj/21.10.2407): Human tumour cell lines; experimental. Irreversible ErbB TKIs enhanced ERBB2 ubiquitylation, endocytosis and degradation through a chaperone-mediated pathway shared with geldanamycin, and the two drug classes inhibited growth additively. Supports HSP90-dependent ERBB2 stability; partly indirect (pharmacological).
- PMID 16144943 (DOI: 10.1158/1078-0432.CCR-05-0344): Human HER2-amplified breast cancer cells (BT-474, SKBR-3); experimental. The HDAC inhibitor SAHA acetylated hsp90, which reduced its chaperone association with HER2 and promoted HER2 polyubiquitylation and degradation; AKT and c-Raf also fell. Activation; indirect manipulation of HSP90 via acetylation.
- PMID 18655187 (DOI: 10.1002/jcb.21859): Human SK-Br3 breast cancer cells; experimental. Geldanamycin or ATP depletion dissociated HSP90 from HER2 and promoted HER2 ubiquitination and downregulation. CHIP mediated the ubiquitination, and PI3K-AKT signalling was reduced. Direct; activation.
- PMID 17239458 (DOI: 10.1016/j.bbamcr.2006.11.004): COS7 and other cell lines; experimental. Curcumin-induced ERBB2 depletion required CHIP. A CHIP mutant unable to bind Hsp90/Hsp70 did not associate with or ubiquitinate ERBB2, and ERBB2 lacking the kinase domain was resistant. Indirect support for chaperone-dependent control of ERBB2 stability.
- PMID 21503962 (DOI: 10.1002/jcb.23147): Human breast cancer cell lines; experimental. The irreversible ErbB TKI MP-412 caused ERBB2 ubiquitination and degradation. The authors interpreted this as interference with HSP90 function, but MP-412 did not bind the HSP90 ATP site. Indirect, inferential support.
- PMID 15632176 (DOI: 10.1074/jbc.M410882200): Human colon (HCT116) and mammary carcinoma cells; experimental. Hyaluronan-CD44 interaction maintained a lipid-raft signalling complex containing phosphorylated ERBB2, PI3K, Hsp90 and cdc37, and disrupting it disassembled the complex and lowered ERBB2 phosphorylation. Supports association of HSP90 with active ERBB2; the HSP90 contribution is not separately tested.
- PMID 20558745 (DOI: 10.1074/jbc.M110.139345): Human colorectal cancer cells (HCT-8) and patient sera; experimental plus clinical correlation. Secreted HSP90alpha (recombinant or conditioned medium) bound CD91 and Neu/ERBB2, and anti-Neu antibodies blocked HSP90alpha-induced invasion, which ran through NF-kappaB-driven integrin alphaV. Context-specific extracellular mechanism; activation.

### Conflicting or context-specific evidence
- No sample reference reported an inhibitory effect of HSP90 on ERBB2. The extracellular HSP90alpha -> ERBB2 signalling route (20558745) is distinct from intracellular chaperoning; both are positive in sign.
- The supporting studies are mainly in HER2-amplified breast and colon cancer cell lines, not ALK-rearranged NSCLC. Chaperone dependence of ERBB2 is generally considered intrinsic to the kinase domain (11071886), so it plausibly holds in lung adenocarcinoma cells, but no NSCLC study was in the sample.

### Excluded references
- PMID 20159553 (DOI: 10.1016/j.molcel.2010.01.005): Yeast and human cells; Swe1/Wee1 phosphorylates Hsp90 Y24/Y38 and modulates chaperoning of selected kinase clients. The abstract does not mention ERBB2; off-topic for this edge.
- PMID 22315411 (DOI: 10.1073/pnas.1114414109): Yeast Hsp90 charged-linker biochemistry. Off-topic; no ERBB2 data in the abstract.

### Open questions for researcher judgment
- In this model, ERBB2 is presumably relevant through heregulin (NRG1)-driven ERBB2/ERBB3 signalling. If HSP90AA1 is constant (no HSP90-inhibitor perturbation), this edge is permissive only. Should it be kept for future HSP90-inhibitor scenarios?
- As with the other HSP90 edges, pan-HSP90 inhibitors do not separate HSP90AA1 from HSP90AB1. Only the extracellular study (20558745) names the alpha isoform specifically.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["11071886", "12006493", "16144943", "18655187", "17239458", "21503962", "15632176", "20558745"], "excluded_pmids": ["20159553", "22315411"], "edge": ["HSP90AA1", "undefined", "ERBB2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
