## Edge: HRAS -> SOS1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Review scope: literal OmniPath edge [HRAS, stimulation, SOS1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 21 unique references to this edge. This review covers a curated-source-first sample of 10 of those 21, as supplied by the orchestrator. All 10 were retrieved. No search_articles call was made. Access was abstract-level only.

### Evidence summary
Structural, biochemical and membrane-reconstitution studies show that Ras-GTP (including H-Ras) binds a distal allosteric site on SOS1 and increases SOS1's catalytic nucleotide-exchange activity on Ras at the active site. This is a direct positive feedback (Ras-GTP -> SOS1). Ras-GDP at the allosteric site gives low activity, and Ras-GTP gives maximal activity. This allosteric activation is gated. Full-length SOS1 is autoinhibited by its N-terminal histone and DH-PH domains, which occlude the allosteric site, and by C-terminal regions. Growth factor stimulation alone did not increase intrinsic SOS1 GEF activity. Relief of autoinhibition needs membrane recruitment (normally via GRB2 bound to activated RTKs), PIP2 and membrane-tethered Ras. SOS1 integrates Ras density, GTP loading and PIP2, and its activity is up to 500-fold higher on membranes than in solution. So HRAS -> SOS1 is a genuine direct activation (sign correct) but acts as an amplifier of RTK/GRB2-initiated SOS1 activity, not as an independent trigger. Proposed sign for the model: activation. Directness: direct (Ras-GTP binding to the SOS1 REM/Cdc25 allosteric site). Boolean role: amplifying/permissive (requires SOS1 membrane recruitment and autoinhibition relief via GRB2/RTK and PIP2; not sufficient alone).

### Supporting evidence
- PMID 12628188 (DOI: 10.1016/s0092-8674(03)00149-1): Human Ras and SOS catalytic module; crystallography and solution kinetics. Ras-GTP binds a conserved allosteric site on SOS distal to the active site, forms ternary complexes and significantly increases SOScat-stimulated nucleotide release. Described as positive feedback. Direct; activating. Abstract only.
- PMID 15507210 (DOI: 10.1016/j.cell.2004.10.005): SOS DH-PH-catalytic constructs, COS cells; crystallography and biochemistry. The DH-PH unit blocks the allosteric Ras site and suppresses SOS activity. Ras-GDP at the allosteric site gives low activity and Ras-GTP maximal activity, a reciprocal Ras-SOS interaction. Direct; activating; gated by autoinhibition. Abstract only.
- PMID 18454158 (DOI: 10.1038/nsmb.1418): Supported lipid bilayers and COS cells; biophysical and experimental. SOScat activity is up to 500-fold higher with membrane-tethered Ras, because the allosteric Ras site anchors SOS. SOS responds to Ras density, Ras GTP loading and PIP2, and these signals integrate to release autoinhibition. Direct; activating; needs a membrane context. Abstract only.
- PMID 20133692 (DOI: 10.1073/pnas.0913915107): SOS(HDFC) structure and membrane kinetics with Noonan mutants; structural and biochemical. SOS is inactive unless Ras is bound at the allosteric site. The histone and DH-PH domains occlude that site, and PIP2 and membrane engagement increase access. Direct; activating; requires autoinhibition relief. Abstract only.
- PMID 19141281 (DOI: 10.1016/j.str.2008.11.004): SOS catalytic domain mutants and molecular dynamics; biochemical and computational. SOS is inactive without allosteric Ras binding, and Ras binding biases SOS toward the active conformation. Direct; activating. Abstract only.
- PMID 9447984 (DOI: 10.1128/MCB.18.2.880): COS cells, hSos1 truncation mutants; experimental. The N- and C-terminal domains negatively regulate hSos1 GEF activity and Ras binding. Growth factors did not raise intrinsic hSos1 activity, and N+C deletion was transforming. Context: SOS1 is constitutively held in a downregulated state, which supports the amplifying (not sufficient) role of Ras-GTP. Abstract only.

### Conflicting or context-specific evidence
- No reviewed abstract contradicts the sign. Limits on sufficiency: autoinhibition [15507210; 20133692; 9447984] and the need for membrane/PIP2 context [18454158] mean Ras-GTP alone does not activate cytosolic, autoinhibited SOS1.
- Most evidence is structural or biochemical (catalytic fragments, reconstituted membranes) with some COS-cell work. Allosteric feedback in intact epithelial RTK signalling is inferred rather than directly measured in these abstracts.
- The reviewed abstracts use "Ras" generically or H-Ras in structures; isoform specificity (HRAS versus KRAS/NRAS) for the allosteric site is not resolved here.
- Context: no NSCLC or ALK-fusion data.

### Excluded references
- PMID 9690470 (DOI: 10.1038/28548): Crystal structure of H-Ras with the SOS GEF region; mechanism of SOS-catalysed nucleotide release. Reverse direction (SOS1 -> HRAS catalysis); does not address Ras activating SOS1.
- PMID 11560935 (DOI: 10.1074/jbc.M107407200): Specificity of Sos1 versus Ras-GRF1 for Ras-family substrates. Reverse direction (GEF -> Ras specificity).
- PMID 17084389 (DOI: 10.1016/j.febslet.2006.10.040): Intra-REM-domain interaction (Phe577) needed for hSos1 catalytic competence. Intramolecular SOS1 regulation; does not test Ras -> SOS1.
- PMID 16713569 (DOI: 10.1016/j.cell.2006.03.032): Yeast two-hybrid interactome for inherited ataxias. Off-topic high-throughput binding.

### Open questions for researcher judgment
- SOS1 -> HRAS -> SOS1 is a positive two-cycle. With an OR rule (for example SOS1 = GRB2 OR HRAS), RAS-SOS can latch ON after RTK input is removed, for example under an ALK TKI. The biology supports Ras-GTP only potentiating membrane-recruited SOS1. The researcher may encode SOS1 = GRB2 (with HRAS AND-gated or omitted) to avoid an unsupported latch.
- If the model is used to study adaptive or bistable RAS activation (positive feedback is proposed to sharpen Ras responses), the researcher may deliberately keep a gated version. That is a modelling-objective decision.
- The remaining 11 of 21 linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["12628188", "15507210", "18454158", "20133692", "19141281", "9447984"], "excluded_pmids": ["9690470", "11560935", "17084389", "16713569"], "edge": ["HRAS", "stimulation", "SOS1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
