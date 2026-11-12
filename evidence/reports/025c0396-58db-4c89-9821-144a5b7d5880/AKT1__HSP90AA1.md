## Edge: AKT1 -> HSP90AA1

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [AKT1, stimulation, HSP90AA1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 9 unique references, and all 9 were retrieved. They described only HSP90 acting on AKT or AKT-HSP90 binding, so one search_articles call was made to look for AKT regulating HSP90: Akt/protein kinase B AND Hsp90/heat shock protein 90 AND phosphorylation, in title. It returned 7 hits, all screened by metadata. Access was abstract-level only; no full text was read. Model note: HSP90AA1 here stands for chaperone availability for clients (HSP90AA1 -> AKT1, EGFR, ERBB2, RAF1, EML4 already exist).

### Evidence summary
Every reviewed abstract places HSP90 upstream of AKT, or describes AKT as an HSP90 client or scaffold partner. HSP90 binds AKT (Akt residues 229-309; Hsp90beta residues 327-340). It keeps AKT phosphorylated and active by preventing PP2A-mediated dephosphorylation, and it stabilises newly made AKT with the co-chaperone Cdc37. Blocking HSP90-AKT binding dephosphorylates and inactivates AKT. HSP90 also scaffolds AKT toward third substrates (eNOS, ASK1, TERT). None of the abstracts, from the linked set or the search, shows AKT1 increasing HSP90 expression, activity or availability. The "stimulation" record therefore looks like a chaperone-client binding interaction read in the reverse direction. Proposed sign for the model: none (remove edge). Directness: n.a. for the stated direction; the documented interaction is direct HSP90 -> AKT1 chaperoning (reverse direction, already represented by HSP90AA1 -> AKT1). Boolean role: n.a. Biological plausibility: the abstracts give no reason to think AKT activity limits the availability of an abundant chaperone. With HSP90AA1 -> AKT1 already present, the edge would close an unsupported AKT1 <-> HSP90AA1 positive two-cycle that could latch both nodes ON.

### Supporting evidence
- PMID 10995457 (DOI: 10.1073/pnas.170276797): Human cell lines; experimental (deletion mapping, binding inhibition). Akt formed an in vivo complex with Hsp90. Inhibiting Akt-Hsp90 binding led to PP2A-mediated Akt dephosphorylation and inactivation and to apoptosis sensitisation. Direct; HSP90 -> AKT (reverse of the database direction).
- PMID 12586360 (DOI: 10.1016/s0014-5793(03)00058-9): Human endothelial and other cells; experimental (novobiocin, phospho-mimetic Akt, PP2A manipulation). Disrupting HSP90's C-terminal interaction released Akt, caused Akt dephosphorylation and reduced telomerase activity. HSP90 was described as preventing PP2A-mediated Akt dephosphorylation. HSP90 -> AKT direction; no AKT -> HSP90 effect.
- PMID 15935620 (DOI: 10.1016/j.cellsig.2005.03.006): Mouse C2C12 myoblasts; experimental (geldanamycin, pulse-chase, co-IP). HSP90 inhibition sped turnover of newly synthesised Akt. HSP90 stayed bound to mature Akt and balanced its phosphorylation by modulating PP2A access. HSP90 -> AKT direction (chaperone-client).

### Conflicting or context-specific evidence
- No reviewed abstract reports AKT1 regulating HSP90AA1 expression, phosphorylation-dependent activity or availability. This review cannot exclude that such regulation exists outside the bounded sample and search, but none was found.
- The short-term geldanamycin study [15935620] found transiently increased Akt Ser473 phosphorylation in differentiating myoblasts. This concerns the HSP90 -> AKT direction and shows that the sign of HSP90's effect on AKT phosphorylation can depend on timing; it does not bear on AKT -> HSP90.
- None of the studies is in NSCLC or ALK-fusion cells.

### Excluded references
- PMID 25714412 (DOI: 10.1080/15548627.2015.1017184): Chicken/human cells infected with avibirnavirus; cell-surface HSP90AA1 binding to viral VP2 inactivated AKT-MTOR to induce autophagy. HSP90 is upstream of AKT here (reverse direction) in a viral-receptor context; off-context for the model.
- PMID 19356729 (DOI: 10.1016/j.ejphar.2009.03.071): Rat RBL2H3 mast cells; celastrol disrupts HSP90 interactions with FcepsilonRI, Akt and PKCalpha. Binding/pharmacology only; no AKT -> HSP90 regulation.
- PMID 15843522 (DOI: 10.4049/jimmunol.174.9.5261): Human NK-92 cells, IL-2; hTERT co-immunoprecipitated with Akt, Hsp90, mTOR and S6K. Complex co-membership; no direction between AKT and HSP90.
- PMID 16189514 (DOI: 10.1038/nature04209): Yeast two-hybrid human interactome map (CCSB-HI1). Binding only.
- PMID 22504172 (DOI: 10.1016/j.bbamcr.2012.03.014): Aha1 co-chaperone interactions with HSP90 and clients. Off-topic for AKT -> HSP90.
- PMID 32707033 (DOI: 10.1016/j.molcel.2020.07.001): Mass-spectrometry kinase interaction network. Binding only.
- PMID 35512704 (DOI: 10.1016/j.cell.2022.04.014): Mutation-directed neo-PPI BRET screen. Binding only.
- PMID 15782121 (DOI: 10.1038/sj.onc.1208548): Endothelial cells; HSP90-AKT complex phosphorylates and inhibits ASK1. HSP90 scaffolds AKT toward a third substrate; no AKT -> HSP90 effect.
- PMID 11988487 (DOI: 10.1161/01.res.0000016837.26733.be): Endothelial cells; the HSP90 M domain scaffolds Akt-dependent eNOS phosphorylation. Scaffold role; no AKT -> HSP90 effect.
- PMID 30985981 (DOI: 10.1002/2211-5463.12641): Colorectal cancer cells; CFTR interacts with HSP90, and HSP90 inhibition degrades phosphorylated AKT/ERK. HSP90 -> AKT direction; off-topic for this edge.
- PMID 32100243 (DOI: 10.1007/s13105-020-00730-8): Osteosarcoma cells; HSP90 knockdown reduced AKT1 phosphorylation. HSP90 -> AKT direction; off-topic for this edge.
- PMID 38821604 (DOI: 10.21873/anticanres.17061): Breast cancer cells; combined HSP90 and mTOR inhibition reduced AKT. HSP90 -> AKT direction; off-topic for this edge.
- PMID 16840783 (DOI: 10.1074/jbc.M602803200): Human endothelial cells; equol activates ERK/Akt and eNOS-Hsp90 association. Co-mention; no AKT -> HSP90 regulation.

### Open questions for researcher judgment
- If chaperone availability should respond to cellular state, a stress/HSF1-type input would be the mechanistically expected regulator; HSF1 was not reviewed here and is not part of this edge.
- Removing the edge leaves HSP90AA1 as an effectively constant permissive input to its clients. Whether to fix it ON as a model input is a researcher decision.

```yaml
{"verdict": "contradicted", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["10995457", "12586360", "15935620"], "excluded_pmids": ["25714412", "19356729", "15843522", "16189514", "22504172", "32707033", "35512704", "15782121", "11988487", "30985981", "32100243", "38821604", "16840783"], "edge": ["AKT1", "stimulation", "HSP90AA1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
