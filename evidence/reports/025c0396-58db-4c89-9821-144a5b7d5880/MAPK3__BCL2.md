## Edge: MAPK3 -> BCL2

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

### Evidence summary
All 9 linked references were reviewed at abstract level, plus one cross-edge reference from the MAPK1 -> BCL2 set (15225643); no search was performed. ERK1 (p44 MAPK, MAPK3) is shown, together with ERK2, to directly phosphorylate BCL2 Ser70 in IL-3-dependent cells, supporting survival (10677502). ERK1/2 contributes to stress-induced BCL2 phosphorylation and survival (11323415). MAP-kinase-site phosphorylation (Ser87/Thr74) protects BCL2 from proteasomal degradation (10669763), and ERK-mediated Ser87 phosphorylation stabilises BCL2 in colorectal cancer (25826088). One study in human tumour cell lines reports instead that ERK phosphorylation reduces BCL2's anti-apoptotic function (15225643). Proposed sign for the model: activation, which dominates in the sampled growth-factor and epithelial-cancer contexts. Directness: direct (ERK1/2 phosphorylation of BCL2 at Ser70/Ser87/Thr74). Context: generic; no NSCLC/ALK data. Most studies do not separate ERK1 from ERK2.

### Supporting evidence
- PMID 10677502 (DOI: 10.1073/pnas.97.4.1578): Mouse IL-3-dependent myeloid cells. Experimental study (in vitro and in vivo kinase assays, PD98059, S70A BCL2). p44 MAPK/ERK1 and p42 MAPK/ERK2 are activated by IL-3, co-localise with mitochondrial BCL2 and directly phosphorylate BCL2 Ser70; the S70A mutant does not support survival. Direct; ERK1 explicitly named. Sign: activation.
- PMID 10669763 (DOI: 10.1128/MCB.20.5.1886-1896.2000): Human endothelial cells. Experimental study. Losing phosphorylation at the MAP kinase consensus sites causes BCL2 ubiquitination and degradation; MAP kinase drives BCL2 phosphorylation and MEK inhibition or MKPs reduce it. Direct; ERK isoform not specified. Sign: activation (stabilisation).
- PMID 11323415 (DOI: 10.1074/jbc.M100279200): Mouse factor-dependent haematopoietic cells. Experimental study. Okadaic acid activates ERK1/2 and JNK1, which together mediate BCL2 phosphorylation and prolong survival; the MEK inhibitor partly reduces phosphorylation. Partial, mainly a JNK-focused paper. Sign: activation.
- PMID 25826088 (DOI: 10.18632/oncotarget.3537): Human colorectal cancer cells, xenografts and 190 patient tumours. Experimental plus clinical correlation. Paxillin-mediated ERK activation phosphorylates BCL2 Ser87 and stabilises BCL2, linked to invasion and poor outcome. ERK isoform not specified. Sign: activation (stabilisation).
- PMID 15225643 (DOI: 10.1016/j.febslet.2004.06.003): Human tumour cell lines. Experimental study. ERK phosphorylates BCL2, but phosphorylation reduced its anti-apoptotic function and PP2A dephosphorylation promoted it. Direct; ERK isoform not specified (MeSH indexes ERK2/MAPK1). Sign: inhibition (context-specific, conflicting). Cross-edge reference.

### Conflicting or context-specific evidence
- Sign conflict between the protective/stabilising ERK phosphorylation (10677502, 10669763, 25826088) and the function-reducing phosphorylation in 15225643, possibly reflecting BCL2 localisation, cell type or site combination.
- Microtubule-damaging drugs trigger BCL2 phosphorylation at Ser70 and Ser87 linked to apoptosis (9735392, excluded below because it does not identify ERK). This mitotic-arrest phosphorylation is attributed elsewhere to JNK and should not be read as an ERK1 effect.
- Most evidence does not distinguish ERK1 from ERK2. The ERK2-specific peptide study (23272207) is excluded here because ERK1 was not tested.

### Excluded references
- PMID 9115213 (DOI: 10.1074/jbc.272.18.11671): PKC-dependent BCL2 Ser70 phosphorylation is required for function. The kinase is not ERK; background only.
- PMID 9738012 (DOI: 10.1074/jbc.273.39.25436): mitochondrial PKC-alpha as a BCL2 kinase. Different kinase.
- PMID 23272207 (DOI: 10.1371/journal.pone.0052047): in vitro study showing Ser87 as the primary site for ERK2 and JNK. ERK1 (MAPK3) not tested, so not direct evidence for this edge (cited in the MAPK1 report).
- PMID 9735392 (DOI: 10.3892/ijo.13.4.659): microtubule-drug-induced BCL2 Ser70/Ser87 phosphorylation. No ERK involvement shown, so insufficient for this edge.
- PMID 21785723 (DOI: 10.1155/2011/738137): review of integrin signalling and anoikis. The abstract does not address ERK-BCL2.

### Open questions for researcher judgment
- Whether to model MAPK1 and MAPK3 as separate nodes with identical BCL2 edges or to merge them. The literature rarely separates the two isoforms for this mechanism.
- Whether a direct ERK -> BCL2 edge is wanted next to the ERK/RSK -| BAD -| BCL2 route. Both have the same net anti-apoptotic sign.

```yaml
{"verdict": "context-dependent", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["10677502", "10669763", "11323415", "25826088", "15225643"], "excluded_pmids": ["9115213", "9738012", "23272207", "9735392", "21785723"], "edge": ["MAPK3", "bimodal", "BCL2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
