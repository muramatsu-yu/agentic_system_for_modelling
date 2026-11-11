## Edge: NEK7 -> RPS6KB1

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** low

Literal queued edge: [NEK7, undefined, RPS6KB1]. The record has one linked reference (25093993), which did not address the pair. One bounded search_articles call was therefore used: (NEK7 OR Nek6) AND (S6 kinase OR p70S6K OR RPS6KB1 OR p70 S6 OR S6K1). It returned 6 records, all screened. Source access: PubMed metadata and abstracts only.

### Evidence summary
NEK6 and NEK7 were purified from rat liver as the main activity that phosphorylates the p70 S6 kinase hydrophobic-motif site (Thr412). Recombinant NEK6 phosphorylated and activated p70S6K in vitro and in cells, synergistically with PDK1, and kinase-dead NEK6 blunted insulin activation (11516946). NEK7 itself was implicated mainly through the co-purification ("probably NEK7"). A later study confirmed that NEK6 can phosphorylate the S6K1 hydrophobic motif in vitro. However, S6K1 mutants that NEK6 could not phosphorylate were still phosphorylated at that motif after IGF-1 stimulation, so NEK6 is unlikely to be the physiological growth-factor-driven kinase (12023960). Consistent with this, Nek7 activity rose with serum withdrawal and did not respond to amino acids (12589797), the opposite of what an S6K activator in growth-factor signalling would be expected to do. More recently, in clear-cell renal carcinoma resistant to mTOR inhibitors, transcriptional induction of NEK7 drove mTOR-independent p70S6K activation, which a NEK7 degrader reversed (42778578). Where NEK7 affects S6K, the sign is activation. As a physiological input in growth-factor/oncogenic signalling, however, the edge is contested, and the clearest NEK7-specific evidence is a resistance bypass under mTOR inhibition. Proposed sign for the model: activation, if the edge is retained; given the contested physiological role, removal is equally defensible and is left to researcher judgment. Directness: direct phosphorylation of the S6K hydrophobic motif in vitro (shown for NEK6; NEK7 by co-purification). In the ccRCC study the abstract does not say whether NEK7 acts directly.

### Supporting evidence
- PMID 11516946 (DOI: 10.1016/s0960-9822(01)00369-4): Rat liver purification, recombinant kinases, cultured cells; experimental. NEK6/NEK7 identified as the main Thr412 kinase. Recombinant NEK6 phosphorylated and activated p70S6K in vitro and in vivo, synergistically with PDK1, and kinase-inactive NEK6 interfered with insulin activation. Direct; activation. NEK7-specific evidence is limited to co-purification ("probably").
- PMID 42778578 (DOI: 10.1038/s41467-026-77043-9): Human ccRCC cells and mouse xenografts; experimental. A SPOP-ZMYND8-ZHX2 axis induced NEK7 transcription, which led to alternative (mTOR-inhibitor-resistant) p70S6K activation. NEK7 inhibition or a NEK7 PROTAC suppressed aberrant p70S6K activation and restored everolimus sensitivity. Activation; context-specific (renal cancer, mTOR-inhibitor resistance); directness not stated in the abstract.
- PMID 12023960 (DOI: 10.1074/jbc.M202042200): Human 293 cells, peptide arrays, kinetics; experimental. NEK6 phosphorylated S6K1 and SGK1 hydrophobic motifs in vitro, but S6K1/SGK1 mutants resistant to NEK6 were still phosphorylated after IGF-1 stimulation, so NEK6 is unlikely to be the in vivo hydrophobic-motif kinase. Counter-evidence for a physiological role in growth-factor signalling (NEK6 tested, NEK7 not).
- PMID 12589797 (DOI: 10.1016/s0006-291x(03)00049-4): Mammalian cell lines (3T3, COS); experimental. Nek6/Nek7 activity did not respond to amino-acid supply, which controls Thr412 phosphorylation, and Nek7 activity increased on serum deprivation while Nek6 decreased. Context-limiting evidence against NEK7 acting as a growth-factor-driven S6K activator.

### Conflicting or context-specific evidence
- In vitro and in vivo results conflict: direct NEK6 phosphorylation of S6K in vitro (11516946) versus genetic evidence that growth-factor-induced hydrophobic-motif phosphorylation does not need NEK6 (12023960).
- The regulation is in the opposite direction from a growth-factor input: Nek7 activity rises in serum-starved cells (12589797).
- The strongest NEK7-specific functional evidence (42778578) is a bypass under pharmacological mTOR inhibition in ccRCC. The listed perturbations of this model (ALK TKI, EGF, NRG1) do not include mTOR inhibition. With mTORC1 active, NEK7 is not shown to be a major S6K input.

### Excluded references
- PMID 25093993 (DOI: 10.1021/pr500437x): Human NEK7 interactome (yeast two-hybrid and IP-mass spectrometry). The abstract does not mention RPS6KB1/S6K and reports binding-level data; abstract insufficient for this edge.
- PMID 11516964 (DOI: 10.1016/s0960-9822(01)00361-x): Short commentary on 11516946. Not primary evidence.
- PMID 24911953 (DOI: 10.1016/j.neuint.2014.05.014): Rat dorsal hippocampus after LTP induction; immunoblot co-changes of kinases (NEK7 down, RPS6KB1 up). Correlative only, neural tissue; off-context.

### Open questions for researcher judgment
- Keep or remove? In an ALK-driven NSCLC model without mTOR-inhibitor perturbation, S6K activation is canonically represented through mTORC1. A NEK7 -> RPS6KB1 activation edge would add an mTOR-independent S6K input that has only context-specific support.
- NEK7 is a mitotic kinase whose activity is cell-cycle-regulated (12589797). If retained, how the NEK7 node is driven in the model determines whether this edge feeds proliferation readouts spuriously.

```yaml
{"verdict": "context-dependent", "interaction_type": "activation", "confidence": "low", "supporting_pmids": ["11516946", "42778578", "12023960", "12589797"], "excluded_pmids": ["25093993", "11516964", "24911953"], "edge": ["NEK7", "undefined", "RPS6KB1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
