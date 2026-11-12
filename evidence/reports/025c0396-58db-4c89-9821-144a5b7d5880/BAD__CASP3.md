## Edge: BAD -> CASP3

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: literal database edge [BAD, stimulation, CASP3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. One linked reference was supplied; it was retrieved and does not address the claim, so one bounded search_articles call was made for BAD-dependent cytochrome c release and caspase activation. Access was abstract-level only; no full text was read.

### Evidence summary
BAD promotes caspase activation, but it does so by neutralising anti-apoptotic BCL-2 family members rather than by acting on caspase-3. BAD binds BCL-X(L), and the caspase-truncated form that binds at least as well is more potent at inducing cytochrome c release and apoptosis [11287608]; transfected BAD kills COS and leukaemic cells, including cells overexpressing Bcl-2 or Bcl-xL [11699408]. Direction and positive sign are supported; directness is not. Proposed sign for the model: activation. Directness: indirect — BAD displaces BIM/BAX-activating partners from BCL2 and BCL-X(L), permitting BAX/BAK-dependent mitochondrial outer membrane permeabilisation and cytochrome c release, then APAF1/caspase-9 apoptosome formation and finally procaspase-3 cleavage; the cytochrome c step is shown in the reviewed work, the APAF1 and caspase-9 steps are not individually demonstrated there. Boolean role: amplifying/permissive — BAD is a sensitiser BH3-only protein that lowers the threshold; no reviewed source shows it activating executioner caspases on its own. Acts in a viable cell: yes, as the sensitiser arm of the switch, although the model already routes BAD to apoptosis through its inhibition of BCL2, so this edge is partly redundant.

### Supporting evidence
- PMID 11287608 (DOI: 10.1128/MCB.21.9.3025-3036.2001): Mouse 32Dcl3 myeloid precursors (IL-3 deprivation) and human Jurkat T cells (anti-Fas, TNF-alpha, TRAIL); experimental (mutants, subcellular fractionation, cytochrome c assay). BAD and its truncated form localise to mitochondria, interact with BCL-X(L), and the truncated form is more potent at inducing cytochrome c release and apoptosis. Supports BAD acting upstream of mitochondrial permeabilisation and therefore of caspase activation; indirect with respect to caspase-3 itself.
- PMID 11699408 (DOI: 10.3109/10428190109064600): Monkey COS cells and human leukaemic lines, transient transfection of BAD with and without Bcl-2/Bcl-xL overexpression; experimental. BAD induced cell death in all backgrounds, overcoming overexpression of either anti-apoptotic protein. Supports a causal, positively signed contribution of BAD to apoptosis; the abstract reports that death occurred without loss of mitochondrial membrane potential, so the mechanistic route is not fully pinned down, and caspase-3 is not measured.

### Conflicting or context-specific evidence
- The two sources disagree about mechanism. One places BAD's action squarely at the mitochondrion with enhanced cytochrome c release [11287608]; the other reports BAD-induced death without loss of mitochondrial membrane potential and in cells with excess Bcl-2 or Bcl-xL [11699408], which does not fit the simple displacement model. Neither measures caspase-3 directly.
- BAD's activity is phosphorylation-controlled: in a cell with active AKT and ERK, BAD is phosphorylated, 14-3-3-sequestered and inert. A Boolean BAD node with no phosphorylation state, feeding caspase-3 directly, will tend to be pro-apoptotic at baseline regardless of upstream survival signalling. The model already carries AKT1 -| BAD and RAF1/BRAF -| BAD edges, which is the appropriate place for that control.
- Redundancy: the model also contains BAD -| BCL2, and BCL2 restrains caspase activation. Retaining BAD -> CASP3 in addition double-counts BAD's contribution and bypasses the BCL2/MCL1 veto that makes the switch behave like a threshold. The evidence supports the sign, but parsimony argues for routing BAD's effect through BCL2 only; that is a modelling judgement, not an evidence verdict.
- No reviewed source is in lung adenocarcinoma or an ALK-driven cell; contexts are myeloid, lymphoid and COS cells.
- The supplied linked reference was a pharmacology study of kinase-inhibitor combinations and contained nothing on this mechanism; it was excluded.

### Excluded references
- PMID 31614827 (DOI: 10.3390/cancers11101544): Human chronic myeloid leukaemia stem/progenitor cells and CML lines, imatinib plus PAK1/2 inhibition; off-topic — the abstract reports synergy between BCR-ABL1 and PAK1/2 inhibition on growth and apoptosis and makes no statement about BAD acting on caspase-3.

### Open questions for researcher judgment
- Whether to keep this edge at all given BAD -| BCL2 is already present. Keeping both makes BAD a near-sufficient apoptosis trigger; dropping it makes BAD purely a BCL2 sensitiser, which matches the mechanism better.
- Whether BAD is phosphorylated and inactive at the untreated ALK-driven baseline in this cell type, and whether the model's BAD node is meant to represent total or dephosphorylated BAD. Not resolvable from the reviewed abstracts.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["11287608", "11699408"], "excluded_pmids": ["31614827"], "edge": ["BAD", "stimulation", "CASP3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
