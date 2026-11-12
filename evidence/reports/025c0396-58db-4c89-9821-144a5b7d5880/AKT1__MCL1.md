## Edge: AKT1 -> MCL1

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: literal database edge [AKT1, stimulation, MCL1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. The database record carries no linked reference, so two bounded search_articles calls were made: one for Akt/GSK-3 and Mcl-1, one for Mcl-1 phosphorylation-dependent degradation and stability. Access was abstract-level only; no full text was read.

### Evidence summary
Primary literature supports AKT sustaining Mcl-1 even though the database lists no reference. Blocking EGFR-AKT signalling in human oral squamous carcinoma cells activated GSK-3-mediated phosphorylation of Mcl-1 at Ser159, disrupted the JOSD1 deubiquitinase/Mcl-1 interaction, and drove Mcl-1 ubiquitination and degradation, with Mcl-1 levels correlating positively with phospho-AKT in patient tumour tissue [36869017]. The intermediate step is independently established: GSK-3beta phosphorylates Mcl-1 at the 155-STDG-159-SLPS-163-T motif, recruiting the E3 ligase beta-TrCP for ubiquitination and proteasomal degradation, and a phospho-site mutant is far more stable [17387146]. A third, mechanistically different line shows AKT activation raising MCL-1 protein by increased synthesis in nasopharyngeal carcinoma, with AKT/MCL-1 axis inhibition reversing the phenotype [35136016]. Proposed sign for the model: activation. Directness: indirect — AKT does not phosphorylate Mcl-1; it acts by inhibiting GSK-3beta, which otherwise phospho-degrons Mcl-1 for beta-TrCP-mediated degradation, with a secondary contribution through translational control. Boolean role: amplifying/permissive — AKT stabilises Mcl-1 protein that must still be synthesised, so it maintains rather than creates the MCL1 ON state. Acts in a viable cell: yes; this is a steady-state survival-signalling link, not an apoptotic-phase event.

### Supporting evidence
- PMID 36869017 (DOI: 10.1142/S0192415X23500350): Human oral squamous cell carcinoma lines (CAL27, SCC25), xenografts and patient tissue; experimental (pharmacological inhibition with curcumol, western blot, immunohistochemistry, correlation analysis). Inhibition of the EGFR-AKT pathway activated GSK-3-mediated Mcl-1 Ser159 phosphorylation, which was required to disrupt JOSD1 binding and to trigger Mcl-1 ubiquitination and degradation and intrinsic apoptosis; Mcl-1 correlated positively with phospho-EGFR and phospho-AKT in tumours. Indirect (via GSK-3); direction AKT -> MCL1 and positive sign both supported. Caveat: AKT is manipulated by a natural-product compound, not genetically.
- PMID 17387146 (DOI: 10.1128/MCB.00620-06): Human and mouse cells including GSK-3 knockout models, xenografts; experimental (phospho-site mapping, ubiquitination assays, stability mutants). GSK-3 was required for Mcl-1 degradation; GSK-3beta associates with and phosphorylates Mcl-1 on a defined motif, recruiting beta-TrCP for ubiquitination and degradation, and the non-phosphorylatable Mcl-1-3A variant was much more stable and blocked GSK-3beta-induced apoptosis. Establishes the intermediate that makes the AKT -> MCL1 link mechanistically coherent; it does not itself manipulate AKT.
- PMID 35136016 (DOI: 10.1038/s41419-022-04551-z): Human nasopharyngeal carcinoma cells, fractionated irradiation; experimental (stability and synthesis measurements, pathway inhibition). Repeated irradiation raised basal reactive oxygen species and activated AKT, forming a positive feedback loop that increased MCL-1 protein mainly through enhanced synthesis as well as increased stability; AKT/MCL-1 axis inhibition reversed radioresistance. Supports a positive AKT -> MCL1 relationship by a second, translational route; indirect, and the stimulus is irradiation rather than growth-factor signalling.

### Conflicting or context-specific evidence
- Causality runs both ways in the literature. In NSCLC specifically, Mcl-1 binds the Akt pleckstrin homology domain and disrupts the autoinhibitory PH/kinase-domain interaction, thereby activating Akt; depleting Mcl-1 reduced Akt activity and lung cancer growth. That study addresses the reverse direction and was excluded from support for this edge, but it means the positive correlation between AKT activity and Mcl-1 reported in tumour tissue cannot by itself be read as AKT -> MCL1. In a Boolean model, encoding only the forward edge is a deliberate simplification of a mutually reinforcing pair.
- Mechanism is not uniform: one line of evidence is protein stabilisation via GSK-3/beta-TrCP, another is increased synthesis. A single Boolean edge cannot distinguish them, and only the stabilisation route has a mapped molecular intermediate.
- None of the supporting studies is in lung adenocarcinoma or an ALK-driven background; contexts are oral squamous, nasopharyngeal and mixed cell lines. The GSK-3/beta-TrCP degron is generic, which is what makes transfer reasonable.
- MCL1 in this model will also be driven by other inputs (for example STAT3-dependent transcription). AKT1 should not be made sufficient for MCL1 on this evidence.

### Excluded references
- PMID 31662324 (DOI: 10.1158/0008-5472.CAN-19-0950): Human NSCLC lines, xenografts and patient tissue arrays; excluded for this edge because it tests the reverse direction — Mcl-1 binding and activating Akt via the PH domain — and provides no test of AKT acting on Mcl-1.
- PMID 26219338 (DOI: 10.18632/oncotarget.4857): Human tumour lines and mouse embryo fibroblasts; off-topic — it establishes cyclin E/Cdk2-dependent phosphorylation as a determinant of Mcl-1 stability, a different kinase input, and does not test AKT.

### Open questions for researcher judgment
- Whether the model should also carry the reverse MCL1 -> AKT1 edge reported in NSCLC. That would be a separate manual edge requiring its own candidate report and approval, and it would close a positive loop with consequences for the survival readout.
- Whether AKT1 should be treated as necessary, or merely contributory, for MCL1 in an ALK-driven cell where STAT3 and MEK/ERK also feed Mcl-1. No reviewed abstract ranks these inputs.
- Whether GSK3B should be represented explicitly rather than compressed into this edge.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["36869017", "17387146", "35136016"], "excluded_pmids": ["31662324", "26219338"], "edge": ["AKT1", "stimulation", "MCL1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
