## Edge: EGF -> ERBB3

**Verdict:** contradicted
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [EGF, undefined, ERBB3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 1 reference (12093292), which was retrieved. It concerns ligand binding of engineered EGF variants, so one bounded search_articles call was made (EGF AND ErbB3/HER3 in the title, AND phosphorylation/transactivation AND heterodimer; 5 hits, all retrieved). One PMID surfaced by the sibling NRG1 -> EGFR search (10797304) is also cited because it measures EGF-induced ErbB3 signalling directly. Access was abstract-level only.

### Evidence summary
The linked reference is a phage-display study. It shows that native EGF binds EGFR (ErbB1) with high affinity, and that high affinity for ErbB2/ErbB3 heterodimers or ErbB3 alone appears only when the EGF N-terminal linear region is engineered (NRG1/TGF-alpha chimeras or selected variants). By implication, native EGF is not a high-affinity ErbB3 ligand. So the database record reflects ligand-binding studies of modified EGF, and a direct ligand -> receptor edge from native EGF to ERBB3 is contradicted. EGF can still raise ErbB3 signalling indirectly through EGFR–ErbB3 heterodimers: in nontransformed human mammary epithelial cells, ErbB3 mediated most p85/PI3K recruitment after EGF, through EGFR/ErbB3 heterodimer interaction, but this was weak compared with heregulin. In the PC-14 NSCLC line, EGF did not induce ErbB2/ErbB3 heterodimerization or ErbB3 tyrosine phosphorylation. Proposed sign for the model: none (remove edge); any EGF effect on ERBB3 should go through EGFR (an EGFR -> ERBB3 transactivation edge would need its own review). Directness: indirect via EGFR (EGFR–ErbB3 heterodimer transphosphorylation), where present; no direct binding.

### Supporting evidence
- PMID 12093292 (DOI: 10.1021/bi025878c): Human MDA-MB-453 breast cancer cells (ErbB2/ErbB3-high, ErbB1-negative); phage display and recombinant ligand binding. Native EGF binds ErbB1. Only EGF variants with altered N-terminal residues (or NRG1/TGF-alpha chimeras) gained high affinity for ErbB2/ErbB3 heterodimers and ErbB3 alone. Implies native EGF does not bind ErbB3 directly with high affinity; the record reflects binding studies of modified EGF. Abstract only.
- PMID 17426253 (DOI: 10.1158/1541-7786.MCR-06-0303): Human NSCLC PC-14 cells; experimental. An anti-EGFR antibody (B4G7), but not EGF, induced ErbB2/ErbB3 heterodimerization and ErbB3 tyrosine phosphorylation. Shows no EGF -> ErbB3 activation in this lung adenocarcinoma-derived line. Abstract only. [Search result]
- PMID 10797304 (DOI: 10.1002/(SICI)1097-4652(200006)183:3<301::AID-JCP2>3.0.CO;2-W): Nontransformed human mammary epithelial cells H16N-2 and MCF-10A; experimental (p85 recruitment stoichiometry). ErbB3 mediated most direct p85 recruitment after heregulin or EGF. EGFR/ErbB3 heterodimer interaction was needed for the weak but significant PI3K activation by EGF. Indirect (via EGFR) EGF -> ErbB3 signalling; much weaker than heregulin. Abstract only. [Surfaced by the sibling NRG1 -> EGFR search]

### Conflicting or context-specific evidence
- Indirect EGF -> ErbB3 coupling through EGFR/ErbB3 heterodimers was seen in nontransformed mammary epithelium [10797304] but not in the PC-14 NSCLC line [17426253]. Whether it happens in EML4-ALK NSCLC cells is not addressed.
- In none of the reviewed abstracts does EGF bind ErbB3 directly. Direct binding needs engineered N-terminal EGF variants [12093292].

### Excluded references
- PMID 19208749 (DOI: 10.1158/1541-7786.MCR-07-2183): Isogenic cells expressing ErbB2 +/- EGFR/ErbB3; geldanamycin-induced ErbB2 down-regulation. Off-topic; no EGF -> ErbB3 activation reported. [Search result]
- PMID 16818711 (DOI: 10.1158/1078-0432.CCR-05-2404): HNSCC lines; pErbB2 and ErbB3 levels associated with gefitinib resistance. Correlative marker study; no EGF -> ErbB3 mechanism. [Search result]
- PMID 18852126 (DOI: 10.1158/1535-7163.MCT-07-2151): HER1/HER3-Fc ligand trap blocks EGF- and NRG1-stimulated HER family tyrosine phosphorylation. Abstract does not say which receptor EGF phosphorylates; insufficient for this edge. [Search result]
- PMID 15899817 (DOI: 10.1158/0008-5472.CAN-04-2748): LK2 NSCLC cells overexpressing HER2; gefitinib reduced HER2/HER3 heterodimers and basal HER3 phosphorylation. About EGFR kinase inhibition, not the EGF ligand; off-target for this edge. [Search result]

### Open questions for researcher judgment
- Does the model include an EGFR -> ERBB3 (or EGFR–ERBB3 heterodimer) edge? If not, removing EGF -> ERBB3 will drop the weak indirect EGF -> ERBB3 -> PI3K route; decide whether that route matters for the EGF-bypass scenario.
- The EGF perturbation in this project is meant to engage EGFR. Keeping a direct EGF -> ERBB3 edge would let EGF act like heregulin on ERBB3, which the reviewed evidence does not support.

```yaml
{"verdict": "contradicted", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["12093292", "17426253", "10797304"], "excluded_pmids": ["19208749", "16818711", "18852126", "15899817"], "edge": ["EGF", "undefined", "ERBB3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
