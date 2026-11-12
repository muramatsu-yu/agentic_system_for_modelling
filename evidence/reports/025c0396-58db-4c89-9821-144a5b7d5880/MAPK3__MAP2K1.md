## Edge: MAPK3 -> MAP2K1

**Verdict:** contradicted
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK3, stimulation, MAP2K1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 16 unique references to this edge. This review covers a curated-source-first sample of 10 of those 16, as supplied by the orchestrator. All 10 were retrieved. No search_articles call was made: the linked references resolved direction and sign. Access was abstract-level only.

### Evidence summary
ERK (MAPK) directly phosphorylates its own activator MEK1 (MAP2K1) on threonines in the proline-rich insert (Thr292, Thr386, and Thr286 in one study). Every abstract that assigns a functional sign describes this as inhibitory negative feedback. Retrophosphorylation slows or terminates serum-induced MEK1 activation. ERK- and Cdk-mediated phosphorylation of Thr292/Thr286 inhibits MEK1's ability to activate ERK. ERK phosphorylation of MEK1 Thr292 negatively regulates the MEK1-MEK2 heterodimer, and disabling it stabilises MEK and ERK phosphorylation in cells and in Mek1-knockout mice. One abstract explicitly names ERK1 (MAPK3) as a kinase for these inhibitory sites. Others say "ERK" or "MAPK" without the isoform, and ERK1 and ERK2 are generally treated as redundant for this feedback. No reviewed abstract shows MAPK3 activating MAP2K1. The database "stimulation" is contradicted. The sign should match the already-reviewed paralog edge MAPK1 -| MAP2K1. Proposed sign for the model: inhibition. Directness: direct (ERK phosphorylation of MEK1 Thr292/Thr286/Thr386; MEK1-specific, since Thr292 is absent from MEK2). Boolean role: amplifying/permissive (modulatory negative feedback that attenuates MEK1 and is not shown to be sufficient on its own to switch MEK1 off).

### Supporting evidence
- PMID 8013650 (DOI: 10.1016/0014-5793(94)00475-7): Hamster fibroblast line (MeSH Cricetulus), site mutants, in vitro; experimental. Growth-factor-stimulated MAPK retrophosphorylates MEK1 Thr292 and Thr386 in vitro and in vivo. A non-phosphorylatable MEK1 mutant showed altered kinetics consistent with negative feedback. Direct; inhibitory. The MAPK isoform is not specified in the abstract. Abstract only.
- PMID 25971971 (DOI: 10.1074/jbc.M115.654897): Mouse brain tissue and in vitro kinase assays; experimental. ERK and Cdk1 phosphorylate MEK1 Thr292 and Thr286, and Cdk5 phosphorylates Thr292 only. These sites inhibit MEK1's ability to activate ERK. The abstract describes them as "inhibitory MEK1 sites phosphorylated by Cdk5 and ERK1", and Thr292 phosphorylation behaves as feedback inhibition in striatum. Direct; inhibitory; ERK1 (MAPK3) explicitly named. Abstract only.
- PMID 19219045 (DOI: 10.1038/nsmb.1564): Mouse cells, Mek1-knockout embryos and mice; experimental. Erk-mediated phosphorylation of Mek1 Thr292 negatively regulates a Mek1-Mek2 heterodimer. Disabling this feedback stabilises Mek2 and Erk phosphorylation in vitro and in vivo. Direct; inhibitory; Erk isoform not specified. Abstract only.
- PMID 8226933 (DOI: none): Recombinant MEK1/2/3 and ERK1/ERK2, Swiss 3T3 lysates; biochemical. ERK stimulates MEK phosphorylation, and ERK1 preferentially phosphorylates MEK threonines. MEKs complex with ERKs in vitro. Direct phosphorylation by ERK1; no functional sign in the abstract. Abstract only.

### Conflicting or context-specific evidence
- No reviewed abstract supports activation. The "stimulation" label probably comes from (a) the many MEK1 -> ERK1 activation records in the opposite direction, (b) ERK-MEK docking/binding records, and (c) the observation that ERK "stimulates phosphorylation of MEK" [8226933], which does not mean activation.
- The feedback is MEK1-specific: Thr292 is missing in MEK2 [19219045]. In the MAPK1 -> MAP2K1 review, one hepatocyte study framed Thr292 phosphorylation as releasing ERK2 for nuclear signalling. That positive consequence is for ERK output, not MEK1 activity, and is not evidenced in this sample for ERK1.
- Stoichiometry of the inhibitory sites in brain was 5% or less [25971971], consistent with a modulatory rather than all-or-none effect.
- Context: fibroblasts, mouse brain and embryos, in vitro biochemistry; no NSCLC or ALK-fusion data.

### Excluded references
- PMID 10748187 (DOI: 10.1074/jbc.M910060199): ERK1b isoform fails to bind MEK1. Retracted publication; also concerns MEK-ERK binding, not ERK1 regulation of MEK1.
- PMID 8626767 (DOI: 10.1074/jbc.271.8.4230): ERK1 activation-lip mutants as MEK1/MEK2 substrates. Reverse direction (MEK -> ERK1).
- PMID 11134045 (DOI: 10.1074/jbc.M010271200): MEK docking site binds ERK1/2 with high affinity. Binding that serves MEK -> ERK signalling; not ERK1 regulation of MEK1.
- PMID 19541618 (DOI: 10.1073/pnas.0901590106): KSR1 scaffold dynamics; ERK feedback phosphorylates KSR1 and B-Raf, not MEK. Off-topic for this edge.
- PMID 19197339 (DOI: 10.1038/embor.2009.4): PEBP4 scaffolds RAF1-MEK in myoblasts. Off-topic for ERK1 -> MEK1.
- PMID 12644307 (DOI: 10.1016/s0303-7207(02)00379-9): EGF activates Raf-1/MEK1/ERK in bovine luteal cells. Forward-cascade direction; off-topic for ERK1 -> MEK1.

### Open questions for researcher judgment
- With inhibition, MAPK3 -| MAP2K1 joins MAPK1 -| MAP2K1 to form two parallel negative feedback loops (MAP2K1 -> MAPK1/MAPK3 -| MAP2K1). In asynchronous Boolean semantics these can produce oscillations or cyclic attractors under constant input. The researcher should decide whether this fast, partial, low-stoichiometry feedback belongs at Boolean resolution, or whether pathway adaptation should rely on ERK -| SOS1/RAF1 feedback instead. If both ERK paralogs keep the edge, the sign must be the same.
- The remaining 6 of 16 linked references were not reviewed (bounded sample).

```yaml
{"verdict": "contradicted", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["8013650", "25971971", "19219045", "8226933"], "excluded_pmids": ["10748187", "8626767", "11134045", "19541618", "19197339", "12644307"], "edge": ["MAPK3", "stimulation", "MAP2K1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
