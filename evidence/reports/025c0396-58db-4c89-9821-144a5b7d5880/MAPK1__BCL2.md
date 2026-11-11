## Edge: MAPK1 -> BCL2

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

### Evidence summary
This review covers a sample of 10 of the 11 linked references (curated-source-first sample) plus two cross-edge ERK references from the MAPK3 -> BCL2 set (23272207, 25826088), all at abstract level; no search was performed. Several studies show that ERK1/2 (including ERK2/MAPK1) directly phosphorylates the BCL2 flexible loop (Ser70, Ser87, Thr74). In growth-factor/cytokine signalling and in colorectal cancer, this phosphorylation supports BCL2's anti-apoptotic function or protects BCL2 from proteasomal degradation (10677502, 10669763, 25826088), and Ser87 is a primary ERK2 site in vitro (23272207). One study in human tumour cell lines instead reports that ERK-mediated BCL2 phosphorylation reduces its anti-apoptotic function (15225643). That is the main source of the sign conflict, alongside separate JNK literature on inactivating loop phosphorylation during mitotic arrest. Proposed sign for the model: activation, which dominates in growth-factor/oncogenic signalling in the sampled epithelial-cancer context (colorectal cancer, 25826088). Directness: direct (ERK phosphorylation of BCL2 at Ser70/Ser87/Thr74). Context: generic; no NSCLC/ALK data.

### Supporting evidence
- PMID 10677502 (DOI: 10.1073/pnas.97.4.1578): Mouse IL-3-dependent myeloid cells. Experimental study (in vitro kinase assays, MEK activator and inhibitor, S70A BCL2). ERK1 and ERK2 are activated by IL-3, co-localise with mitochondrial BCL2 and directly phosphorylate BCL2 Ser70; the phosphorylation-incompetent mutant does not support survival. Direct. Sign: activation of anti-apoptotic function.
- PMID 10669763 (DOI: 10.1128/MCB.20.5.1886-1896.2000): Human endothelial cells. Experimental study (phospho-site mutants, pulse-chase, MAP kinase phosphatases, PD98059). Losing phosphorylation at the MAP kinase sites (Ser87 > Thr74) leads to BCL2 ubiquitination and proteasomal degradation; MAP kinase drives BCL2 phosphorylation, which MEK inhibition reduces. Direct. Sign: activation (stabilisation).
- PMID 23272207 (DOI: 10.1371/journal.pone.0052047): In vitro biochemistry, NMR and MD simulation with synthetic BCL2-loop peptides. Ser87 is the primary phosphorylation site for ERK2 (MAPK1) and JNK; phosphorylation changes loop conformation and enables Pin1 binding. Direct. Functional sign not tested. Cross-edge reference.
- PMID 25826088 (DOI: 10.18632/oncotarget.3537): Human colorectal cancer cells, mouse xenografts and 190 patient tumours. Experimental plus clinical correlation. Paxillin-driven ERK activation phosphorylates BCL2 Ser87 and stabilises BCL2 protein, promoting invasion; pBCL2-S87 is associated with poor outcome. Direct ERK site; ERK isoform not specified. Sign: activation (stabilisation). Cross-edge reference.
- PMID 11323415 (DOI: 10.1074/jbc.M100279200): Mouse factor-dependent haematopoietic cells. Experimental study. Mainly about JNK1 as a stress-activated BCL2 kinase, but low-dose okadaic acid activates ERK1/2 and JNK1 to phosphorylate BCL2 and prolong survival, and PD98059 partly blocks the phosphorylation. Partial, direct-kinase support. Sign: activation.
- PMID 15225643 (DOI: 10.1016/j.febslet.2004.06.003): Human tumour cell lines (HeLa, hepatoma). Experimental study (MEK inhibitor, BCL2 transmembrane-deletion mutant, PP2A). ERK is identified as the BCL2 kinase, but here phosphorylation reduced BCL2's anti-apoptotic function and PP2A-mediated dephosphorylation promoted it. Direct. Sign: inhibition (context-specific, conflicting).

### Conflicting or context-specific evidence
- Sign conflict: 10677502, 10669763 and 25826088 report a protective, activating effect of ERK phosphorylation, whereas 15225643 reports reduced anti-apoptotic function. The difference may reflect localisation (non-mitochondrial BCL2-deltaTM in 15225643), cell type or which sites are phosphorylated.
- Loop phosphorylation by JNK during G2/M arrest or microtubule damage is reported as inactivating (10567572, excluded below because the kinase is JNK, not ERK). Phospho-BCL2 readouts after microtubule-targeting drugs should not be attributed to ERK.
- Transcriptional regulation of BCL2 downstream of ERK (e.g. via CREB) is not covered by the sampled abstracts.

### Excluded references
- PMID 9115213 (DOI: 10.1074/jbc.272.18.11671): BCL2 Ser70 phosphorylation by PKC is required for anti-apoptotic function. The kinase is not ERK; this is background on site function only.
- PMID 9738012 (DOI: 10.1074/jbc.273.39.25436): mitochondrial PKC-alpha as a BCL2 kinase. Different kinase.
- PMID 10567572 (DOI: 10.1128/MCB.19.12.8469): ASK1/JNK phosphorylation inactivates BCL2 at G2/M. Different kinase (JNK); informative only for site-sign context.
- PMID 12039864 (DOI: 10.1096/fj.01-0852com): BCL2 phospho-site mutants in glucocorticoid-induced apoptosis. No kinase identified, so insufficient for this edge.
- PMID 11337027 (DOI: 10.1016/s0163-7258(00)00085-1): review of the Raf-MEK-ERK pathway. The abstract does not address BCL2 specifically.
- PMID 21785723 (DOI: 10.1155/2011/738137): review of integrin signalling and anoikis. The abstract does not address ERK-BCL2.

### Open questions for researcher judgment
- Whether the BCL2 node stands for BCL2 protein abundance/activity. If so, the stabilising phosphorylation (activation) is the relevant arm.
- Whether an ERK -> BCL2 edge is needed at all if anti-apoptotic ERK signalling is already captured through BAD (RSK-mediated) or MCL1. Keeping both adds ERK as a second, parallel input to BCL2.
- MAPK1 and MAPK3 are usually treated as redundant. The researcher may prefer to model one ERK node or both with identical signs.

```yaml
{"verdict": "context-dependent", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["10677502", "10669763", "23272207", "25826088", "11323415", "15225643"], "excluded_pmids": ["9115213", "9738012", "10567572", "12039864", "11337027", "21785723"], "edge": ["MAPK1", "bimodal", "BCL2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
