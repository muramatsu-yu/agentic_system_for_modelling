## Edge: GRB2 -> STAT3

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [GRB2, inhibition, STAT3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 12 unique references to this edge. This review covers a curated-source-first sample of 10 of those 12, as supplied by the orchestrator. All 10 were retrieved. Two references linked to the sibling edge GRB2 -> EGFR (7518560, 7527043) are also cited because they define the overlapping EGFR docking sites. No search_articles call was made. Access was abstract-level only.

### Evidence summary
One dedicated experimental study shows that, in EGF signalling, GRB2 negatively regulates STAT3. Transient GRB2 expression reduced EGF-stimulated STAT3 tyrosine phosphorylation and STAT3 transcriptional activity, and GRB2 depletion by RNAi substantially increased it. The mechanism is not direct GRB2-STAT3 binding and not phosphatase recruitment. GRB2 competes with STAT3 for the same EGFR phosphotyrosines (pY1068/pY1086). Repression needs the GRB2 SH2 domain but not the SH3 domains, and GRB2 had no effect on IL-6-induced STAT3. Independent work shows that EGFR pY1068/pY1086 are both the critical STAT-activation sites and the direct high-affinity GRB2 sites, which fits a competition model. Sign (inhibition) is supported. The effect is indirect (site competition at EGFR), quantitative rather than switch-like, and specific to EGFR-driven STAT3. Proposed sign for the model: inhibition (with strong caveats below). Directness: indirect via competitive binding to EGFR pY1068/pY1086 (no direct GRB2-STAT3 interaction). Boolean role: amplifying/permissive (attenuating modifier of EGFR -> STAT3 only; not sufficient to switch STAT3 off, and not shown for ALK-, IL-6- or JAK-driven STAT3).

### Supporting evidence
- PMID 14498832 (DOI: 10.1042/BJ20030668): Human/mammalian cell lines with EGF or IL-6 stimulation; experimental (Grb2 overexpression, RNAi, SH2/SH3 mutants, competition binding). Grb2 down-regulated EGF-stimulated STAT3 tyrosine phosphorylation and transcriptional activity, and Grb2 depletion increased them. The effect needed the Grb2 SH2 domain, involved competition with STAT3 for EGFR binding, and was absent for IL-6. Indirect; inhibitory; EGF-specific. Abstract only.
- PMID 7741752 (DOI: 10.1006/bbrc.1995.1629): Cell lines expressing EGFR deletion mutants; experimental. EGFR autophosphorylation sites Y1068 and Y1086 were critical for STAT activation but not for MAP kinase activation, consistent with direct STAT binding at YXXQ motifs. Supports the site-overlap basis of competition. Abstract only.
- PMID 7518560 (DOI: 10.1128/mcb.14.8.5192-5201.1994): EGFR mutant-expressing cells, BIAcore; experimental. Grb2 binds EGFR directly at pY1068 and, to a lesser extent, pY1086. Defines the overlapping docking sites. Abstract only. [Linked to sibling edge GRB2 -> EGFR]
- PMID 7527043 (DOI: none): CHO cells expressing human EGFR add-back mutants; experimental. Tyr1068 and Tyr1086 are direct high-affinity Grb2/Ash sites. Defines the overlapping docking sites. Abstract only. [Linked to sibling edge GRB2 -> EGFR]

### Conflicting or context-specific evidence
- Receptor specificity: GRB2 did not affect IL-6-induced STAT3, because it does not share STAT3's IL-6 receptor sites [14498832]. By extension, STAT3 driven by ALK (EML4-ALK directly activates STAT3), JAK or IL-6 should not be assumed to be GRB2-inhibitable. This is untested in the reviewed abstracts.
- Single primary study: the functional claim rests on one study using overexpression and RNAi [14498832]. The other references provide mechanistic plausibility (site overlap), not independent functional replication.
- EGF can activate STAT3 through other routes not involving GRB2 competition. One excluded reference (not used for the verdict) describes Src/Pyk2 amplification of EGF-induced STAT3. Net STAT3 output under EGF therefore depends on several inputs.
- Context: unspecified human/mammalian cell lines; no NSCLC or ALK-fusion data.

### Excluded references
- PMID 14963038 (DOI: 10.1074/jbc.M311875200): Pyk2 and c-Src amplify EGF-induced STAT3 activation (HeLa, A431). Does not test GRB2.
- PMID 7680434 (DOI: 10.1038/362079a0): Cell-free EGF activation of a DNA-binding protein, requiring SH2-phosphotyrosine interactions. Does not test GRB2.
- PMID 8071311 (DOI: none): EGF and LPS activate STAT3 in mouse liver. Does not test GRB2.
- PMID 8140422 (DOI: 10.1126/science.8140422): Identification of STAT3 activated by EGF and IL-6. Does not test GRB2.
- PMID 8378774 (DOI: 10.1126/science.8378774): EGF and IFN-gamma induce tyrosine-phosphorylated STAT1 in mouse liver. Does not test GRB2.
- PMID 8378775 (DOI: 10.1126/science.8378775): Ras-independent STAT (p91/STAT1) activation by growth factors, needing EGFR autophosphorylation sites. Does not test GRB2's effect on STAT3.
- PMID 8397445 (DOI: 10.1126/science.8397445): Common STAT pathway activated by EGF, IFN-gamma and IL-6. Does not test GRB2.
- PMID 8524316 (DOI: 10.1128/MCB.16.1.369): EGF-induced STAT activation is JAK-independent and needs EGFR kinase. Does not test GRB2.

### Open questions for researcher judgment
- In this model GRB2 is ON whenever EGFR or ALK is active. A GRB2 -| STAT3 rule that acts as a veto (for example STAT3 = ALK AND NOT GRB2) would suppress ALK-driven STAT3, the opposite of established EML4-ALK biology and not supported by these abstracts. If retained, the inhibition should at most attenuate only the EGFR -> STAT3 input, which cannot be expressed cleanly in a single Boolean edge. The researcher should consider omitting the edge, or encoding it as a modifier of the EGFR input only.
- Competition for shared EGFR docking sites is stoichiometric. Whether it is meaningful at endogenous GRB2 and EGFR levels in ALK-positive NSCLC is unresolved.
- The remaining 2 of 12 linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["14498832", "7741752", "7518560", "7527043"], "excluded_pmids": ["14963038", "7680434", "8071311", "8140422", "8378774", "8378775", "8397445", "8524316"], "edge": ["GRB2", "inhibition", "STAT3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
