## Edge: AKT1 -> PLCG1

**Verdict:** context-dependent
**Interaction type:** unclear
**Confidence:** low

Review scope: literal OmniPath edge [AKT1, undefined, PLCG1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 2 references, and both were retrieved. The functional sign of the AKT-mediated modification was not resolved, so one bounded search_articles call was made (Akt AND PLC-gamma1 AND Ser1248). It returned only the already-linked Wang et al. 2006 study (16525023). Access was abstract-level only.

### Evidence summary
One experimental study (COS cells, EGF stimulation) shows that Akt binds PLC-gamma1 directly and phosphorylates it on Ser1248. EGF-induced Tyr783 phosphorylation of PLC-gamma1 exposes its SH3 domain, which then binds Akt proline-rich motifs. Existence and direction (AKT -> PLCG1, direct phosphorylation) are therefore supported at abstract level. The functional sign is not resolved. That study reports the Akt–PLC-gamma1 interaction increased EGF-stimulated cell motility, but the abstract does not say whether PLC-gamma1 lipase activity rose or fell. The second linked study (Jurkat T cells) found that Ser1248 phosphorylation by PKC or PKA went with less PLC-gamma1 tyrosine phosphorylation and less PIP2 hydrolysis, which points to inhibition. However, that study does not involve Akt. Proposed sign for the model: none (remove edge); if the researcher keeps it, activation is the only sign with a functional readout in a growth-factor context. Directness: direct (Akt phosphorylation of PLC-gamma1 Ser1248 after EGF-dependent SH3–proline-rich binding).

### Supporting evidence
- PMID 16525023 (DOI: 10.1091/mbc.e05-10-0918): COS (African green monkey kidney) cells, EGF stimulation; experimental (binding mapping, phosphorylation). PLC-gamma1 SH3 binds Akt proline-rich motifs after EGF-induced PLC-gamma1 Tyr783 phosphorylation. Akt then phosphorylates PLC-gamma1 Ser1248, and the interaction enhanced EGF-stimulated cell motility. Direct; existence and direction supported; the effect on lipase activity is not stated in the abstract. Abstract only.
- PMID 1370476 (DOI: none): Human Jurkat T cells, CD3 stimulation; experimental. PKC (PMA) or PKA (forskolin) phosphorylation of PLC-gamma1 Ser1248 went with less tyrosine phosphorylation and less PIP2 hydrolysis, which suggests Ser1248 phosphorylation is inhibitory. Does not involve Akt. Used only to show that the functional meaning of the Ser1248 site is context-dependent. Abstract only.

### Conflicting or context-specific evidence
- Sign: the AKT study reports a pro-motility effect in an EGF context [16525023]. Ser1248 phosphorylation by other kinases in T cells goes with PLC-gamma1 inhibition [1370476]. The reviewed abstracts cannot tell whether Akt phosphorylation of Ser1248 raises or lowers PLC-gamma1 enzymatic output.
- Context: neither study uses lung epithelium or ALK-driven cells. The AKT study uses an overexpression-friendly monkey kidney line.

### Excluded references
- None.

### Open questions for researcher judgment
- If PLCG1 is mainly a readout of direct receptor (EGFR/ALK) tyrosine phosphorylation in the model, an AKT1 -> PLCG1 edge of uncertain sign adds crosstalk with no clear functional basis. Keep it only if PLCG1-driven motility/EMT is a validation target.
- Full text of the Wang et al. 2006 study may say whether Ser1248 phosphorylation by Akt changes PLC-gamma1 lipase activity. This review did not read full text.

```yaml
{"verdict": "context-dependent", "interaction_type": "unclear", "confidence": "low", "supporting_pmids": ["16525023", "1370476"], "excluded_pmids": [], "edge": ["AKT1", "undefined", "PLCG1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
