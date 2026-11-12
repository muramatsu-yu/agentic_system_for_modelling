## Edge: CASP3 -> BCL2

**Verdict:** context-dependent
**Interaction type:** inhibition
**Confidence:** high

Review scope: literal database edge [CASP3, inhibition, BCL2] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. Four linked references were supplied and all four were retrieved. No search_articles call was made. Access was abstract-level only; no full text was read.

### Evidence summary
Caspase-3 cleaves Bcl-2 at Asp-34 in the flexible loop domain, and the C-terminal product is not merely an inactive Bcl-2 — it behaves as a Bax-like death effector that drives cytochrome c release [9395403, 10409669]. Caspase-3 is the physiological protease for this event: caspase-3-deficient MCF-7 cells fail to cleave Bcl-2 after staurosporine and regain cleavage on caspase-3 transfection, and immunodepletion of caspase-3, but not caspase-7, abolishes cleavage [10409669]. A third study shows the same caspase-3-dependent loss of Bcl-2 protein in HeLa cells and that binding of FKBP38 to the flexible loop shields the site [20139069]. Every one of these observations is made in cells undergoing apoptosis, and the authors describe the step as a positive feedback loop "for executing the cell", i.e. an amplifier applied after commitment rather than a regulator of resting Bcl-2 levels. Proposed sign for the model: none (remove edge). Directness: direct proteolysis of BCL2 by caspase-3 at Asp-34. Boolean role: execution-phase-only. Acts in a viable cell: no.

### Supporting evidence
- PMID 9395403 (DOI: 10.1126/science.278.5345.1966): Human Jurkat and COS cells, Fas ligation and interleukin-3 withdrawal, plus in-vitro cleavage; experimental (mutants, inhibitors). The Bcl-2 loop domain is cleaved at Asp34 by caspase-3 in vitro, in caspase-3-overexpressing cells, and after apoptotic induction; the C-terminal product triggered death and accelerated virus-induced apoptosis in a BH3- and transmembrane-domain-dependent way; cleavage-resistant mutants were better protected. Direct; execution-phase context; the authors frame it as ensuring the inevitability of death.
- PMID 10409669 (DOI: 10.1074/jbc.274.30.21155): Human 293, MCF-7 and SK-NSH cells; experimental (immunodepletion, caspase-3-null MCF-7 reconstitution, transfection of the cleavage fragment). Endogenous caspase-3 is required for Bcl-2 cleavage; caspase-7 depletion had no effect; the pro-apoptotic Bcl-2 fragment localised to mitochondria and released cytochrome c. Direct; establishes caspase-3 specificity; explicitly described as a positive feedback loop for executing the cell.
- PMID 20139069 (DOI: 10.1074/jbc.M109.032466): Human HeLa and tumour cell lines, kinetin riboside treatment, FKBP38 overexpression and siRNA; experimental. In caspase-3-activated cells, Bcl-2 was down-regulated and caspase inhibitors restored Bcl-2 levels; FKBP38 binding to the flexible loop containing the caspase cleavage site blocked cleavage by caspase-3. Direct; confirms caspase-3-dependent loss of Bcl-2 protein, again only in cells with caspase-3 already active, and shows the event is conditional on a protein–protein interaction that the model does not represent.

### Conflicting or context-specific evidence
- Protease attribution is not uniform across the linked set. One linked study of ganciclovir-induced apoptosis attributed Bcl-2 cleavage to caspase-9 rather than caspase-3, in a hamster cell line; it was excluded for that reason, but it is a reminder that the Asp-34 event can be assigned to different initiator/effector caspases depending on the system.
- Cleavage is conditional on accessibility of the loop: FKBP38 binding protects Bcl-2 [20139069]. A Boolean edge with no such modifier will over-predict Bcl-2 loss.
- None of the studies is in lung adenocarcinoma or an ALK-driven cell, and all stimuli are exogenous death triggers (Fas, IL-3 withdrawal, staurosporine, cytotoxic drug), never the baseline state of a growing tumour cell.
- Modelling consequence: because the cleavage product is itself pro-apoptotic, this edge plus the executioner node forms a self-reinforcing loop. In an asynchronous Boolean model with no commitment variable, that loop can fire from any transient caspase-3 activity and will drive BCL2 OFF at baseline.

### Excluded references
- PMID 11948397 (DOI: 10.1038/sj.onc.1205280): CHO cells expressing HSV-1 thymidine kinase treated with ganciclovir; excluded as off-topic for this edge — the abstract assigns the further decline in Bcl-2 to cleavage by caspase-9, demonstrated with caspase inhibitors and trans-dominant negative caspase constructs, not to caspase-3, and the system is a hamster suicide-gene model.

### Open questions for researcher judgment
- Whether the apoptosis module needs any caspase-to-Bcl-2-family feedback at all, given that the readout of interest is commitment rather than the morphology of execution. If a commitment variable is introduced, this edge is a good candidate to be gated on it.
- Whether basal caspase-3 activity in a surviving ALK-positive cell cleaves a meaningful fraction of Bcl-2. No reviewed abstract measures Bcl-2 cleavage in non-apoptotic cells.

```yaml
{"verdict": "context-dependent", "interaction_type": "inhibition", "confidence": "high", "supporting_pmids": ["9395403", "10409669", "20139069"], "excluded_pmids": ["11948397"], "edge": ["CASP3", "inhibition", "BCL2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
