## Edge: PLCG1 -> SOS1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** low

Review scope: literal OmniPath edge [PLCG1, stimulation, SOS1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 8 unique references to this edge. All 8 were reviewed and all 8 were retrieved. No search_articles call was made: the linked references resolved direction and sign at the level available. Access was abstract-level only.

### Evidence summary
The PLC-gamma1 SH3 domain binds the proline-rich C-terminus of SOS1 directly, in vitro and in cells. One study showed a functional consequence in the stated direction. Overexpressing wild-type PLC-gamma1, lipase-inactive PLC-gamma1, or the isolated PLC-gamma1 SH3 domain raised p21Ras and ERK activity about twofold. A PLC-gamma1 mutant lacking the SH3 domain could not do this. So PLC-gamma1 acts as a SOS1-recruiting adaptor that enhances SOS1-mediated Ras activation independently of its lipase activity. In T cells, constitutive PLC-gamma1-SOS1/SOS2 complexes (also containing Grb2) increased after TCR engagement, but their functional consequence was not resolved. The sign "stimulation" is consistent with the evidence. The supporting evidence is thin (one functional study, overexpression-based, in non-epithelial cells) and is mostly about SOS1 recruitment rather than activation of its intrinsic GEF activity. Proposed sign for the model: activation (low confidence; optional). Directness: direct (PLC-gamma1 SH3 binding to SOS1 proline-rich region; lipase-independent). Boolean role: amplifying/permissive (a secondary recruitment route that boosted Ras activity about twofold on overexpression; not shown to be necessary or sufficient for SOS1 activation in RTK signalling).

### Supporting evidence
- PMID 10913276 (DOI: 10.1021/bi992558t): Rat cell lines and COS cells, GST pull-down, co-IP, overexpression; experimental. SOS1 binds the PLC-gamma1 SH3 domain directly through its C-terminal proline-rich region. Overexpressing PLC-gamma1 (wild-type or lipase-dead) or its SH3 domain raised Ras and ERK activity about twofold, and an SH3-deleted mutant did not. Direct; activating (recruitment/adaptor). Abstract only.
- PMID 10940929 (DOI: 10.1002/1521-4141(2000)30:8<2378::AID-IMMU2378>3.0.CO;2-E): Human Jurkat T cells, yeast two-hybrid, co-IP; experimental. The PLC-gamma1 SH3 binds hSos1 and hSos2 directly. The complexes are constitutive and increase after TCR/CD3 ligation, and Grb2 is present in them. Binding; functional sign not resolved. Abstract only.
- PMID 7629168 (DOI: 10.1074/jbc.270.31.18428): Human Jurkat T cells; experimental. TCR ligation induced Grb2-hSos1-PLC-gamma1-ZAP-70 complexes near TCR-zeta. Co-complex membership; direction not resolved. Abstract only.

### Conflicting or context-specific evidence
- Activation of Ras through PLC-gamma1 SH3 was shown only on overexpression, and the effect was modest (about twofold) [10913276]. Whether endogenous PLC-gamma1 contributes meaningfully to SOS1 activation downstream of EGFR or ALK in epithelial cells is not addressed.
- In T cells, the PLC-gamma1 molecules complexed with hSos2 were non-phosphorylated after TCR stimulation, unlike the LAT-bound pool [10940929]. The SOS-bound pool may therefore be functionally distinct from the lipase-active pool.
- Context: rat cell lines, COS and Jurkat T cells; no NSCLC, ALK-fusion or EGF-stimulated epithelial data.

### Excluded references
- PMID 17474147 (DOI: 10.1002/pmic.200601006): Peptide-array screen of SH3-domain interactions, including PLC-gamma1 SH3. The abstract does not report SOS1 specifically; a screen without functional data on SOS1.
- PMID 9020117 (DOI: 10.1074/jbc.272.7.4079): A431 cells; a PLC-gamma1 SH2 fusion used as a probe for EGFR pY992 receptor subsets that carry more SOS. PLC-gamma1 is used as a reagent; does not test PLCG1 -> SOS1.
- PMID 12084069 (DOI: 10.1046/j.1432-1033.2002.03008.x): Shb adaptor links SLP-76/Vav to CD3 in Jurkat cells. Off-topic.
- PMID 16713569 (DOI: 10.1016/j.cell.2006.03.032): Yeast two-hybrid interactome for inherited ataxias. Off-topic high-throughput binding.
- PMID 15953601 (DOI: 10.1016/j.yexcr.2005.04.030): EPO receptor Y479 recruits PLC-gamma1, which interacts with Grb2 and SOS2, coupling to ERK in Ba/F3 cells. Concerns the paralog SOS2, not SOS1; an adaptor-function analogy only.

### Open questions for researcher judgment
- In the model, PLCG1 and GRB2 are both downstream of EGFR and ALK. A PLCG1 -> SOS1 OR-input would make SOS1 (and so RAS) respond to PLCG1 even without GRB2. The researcher should decide whether this secondary, weakly evidenced route is worth representing, or whether SOS1 should depend on GRB2 only, with PLCG1 omitted or AND-gated.
- Lipase-independent adaptor function is not the same as PLCG1 node activity if the node is meant to represent lipase/DAG output. This is a node-semantics question.
- All 8 linked references were reviewed; no bounded-sample gap.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "low", "supporting_pmids": ["10913276", "10940929", "7629168"], "excluded_pmids": ["17474147", "9020117", "12084069", "16713569", "15953601"], "edge": ["PLCG1", "stimulation", "SOS1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
