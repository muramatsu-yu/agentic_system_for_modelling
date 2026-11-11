## Edge: PIK3R1 -> PIK3CA

**Verdict:** context-dependent
**Interaction type:** binding
**Confidence:** high

Review scope: candidate-node review (shortlist A, PIK3R1/p85alpha). Literal edge [PIK3R1, stimulation, PIK3CA]. In OmniPath this pair also appears as COMPLEX:PIK3R1_PIK3CA. Context: human EML4-ALK V1 lung adenocarcinoma. The OmniPath references are generic. As instructed, the generic references 11313862, 11526404 and 12147247 were not fetched, so they are neither cited nor evaluated. One targeted search_articles call was made (p85/p110 regulation). Abstracts only.

### Evidence summary
p85alpha (PIK3R1) and p110alpha (PIK3CA) form an obligate heterodimer. p85 has two opposing effects on p110alpha. It stabilises the catalytic subunit (higher p110 half-life and thermal protection), which is positive, but it inhibits basal lipid-kinase activity, which is negative. Binding of phosphotyrosine peptides or proteins to the p85 SH2 domains relieves the inhibition and recruits the dimer to activated kinases. In fusion-tyrosine-kinase signalling, including NPM-ALK, the p85alpha SH2/SH3 domains are needed to couple p110 to the oncogenic kinase network and for constitutive PI3K/AKT activation. So the sign of PIK3R1 -> PIK3CA depends on whether upstream phosphotyrosine input exists. "Stimulation" is accurate only for pTyr-engaged p85 and when p85 is treated as needed for p110 stability and recruitment. The physical interaction (binding) is certain.

### Supporting evidence
- PMID 9488453 (DOI: 10.1128/MCB.18.3.1379): Insect cells, HEK293T cells and in vitro reconstitution. Recombinant p85/p110alpha. p85 stabilises p110alpha (longer half-life, thermal protection) and inhibits its lipid-kinase activity. Phosphotyrosyl peptides relieve the inhibition. Direct. Defines both the stimulatory (stability) and inhibitory (basal activity) components. Abstract only.
- PMID 16135792 (DOI: 10.1128/MCB.25.18.8001-8008.2005): Murine haematopoietic cell lines, bone marrow and SCID mice, with fusion tyrosine kinases (BCR/ABL, TEL/ABL, TEL/JAK2, TEL/PDGFbetaR, NPM/ALK). p85alpha forms a complex with the FTK-associated protein network, which results in constitutive p110 activation. An SH2/SH3-mutant p85alpha that still binds p110alpha but not the FTK network reduced BCR/ABL-driven PI3K/Akt activation and leukaemogenesis. Direct (p85–p110) plus functional (p85 needed for FTK-driven p110 activation). Includes NPM/ALK. Abstract only.

### Conflicting or context-specific evidence
- The sign depends on context [9488453]. Without upstream phosphotyrosine engagement, p85 restrains p110alpha activity. With it, p85 enables recruitment and disinhibition. A plain "stimulation" edge in a Boolean model encodes only the second state.
- Functional necessity of p85alpha for PI3K activation by a fusion kinase was shown mainly for BCR/ABL. The NPM/ALK complex formation in the same study is shown, but its functional dependence is stated in the abstract only for BCR/ABL [16135792].
- In EML4-ALK V1 H3122 cells, the p85 isoform reported in the EML4-ALK interactome is PIK3R2 (p85beta), not PIK3R1 (see the ALK__PIK3R1 report). How much p85alpha versus p85beta couples p110alpha to EML4-ALK is unresolved.

### Excluded references
- PMID 8662643 (DOI: 10.1074/jbc.271.20.11684): Off-topic. Wortmannin effects on PAF-induced MAPK independent of p85/p110 PI3K, in P388D1 cells.
- PMID 9748276 (DOI: 10.1074/jbc.273.40.25987): Off-topic. MCP-1 activation of class I and class II PI3K in THP-1 cells. Does not address p85 -> p110 regulation.

### Open questions for researcher judgment
- Should the p85/p110alpha heterodimer be a single PI3K node (the OmniPath COMPLEX:PIK3R1_PIK3CA), rather than separate PIK3R1 and PIK3CA nodes linked by a context-dependent stimulation edge? The opposing stabilising and inhibitory roles are not well represented by one Boolean activation.
- Should PIK3R2, rather than or alongside PIK3R1, be the regulatory subunit represented for EML4-ALK? This depends on the EML4-ALK interactome evidence (see the ALK__PIK3R1 report).
- The generic OmniPath references 11313862, 11526404 and 12147247 were not reviewed (bounded retrieval).

```yaml
{"verdict": "context-dependent", "interaction_type": "binding", "confidence": "high", "supporting_pmids": ["9488453", "16135792"], "excluded_pmids": ["8662643", "9748276"], "edge": ["PIK3R1", "stimulation", "PIK3CA"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
