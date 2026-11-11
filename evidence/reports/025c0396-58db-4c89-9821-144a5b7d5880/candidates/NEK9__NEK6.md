## Edge: NEK9 -> NEK6

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Candidate-node review (shortlist B, candidate NEK6). Literal queued edge: [NEK9, stimulation, NEK6]. Source: PubMed metadata/abstracts only.

### Evidence summary
NEK9 (Nercc1) binds NEK6 and directly phosphorylates Ser206 in the NEK6 activation loop, activating NEK6 about 20-25-fold in vitro. NEK9 activates NEK7 the same way. Together they form a mitotic NEK9 -> NEK6/NEK7 module, which PLK1 and CDK1 activate and which acts on Eg5 (KIF11). Existence, direction and the activating sign are all directly supported. Every study reviewed is mitotic and generic (cell lines, not lung cancer). In the EML4-ALK V3 literature, the kinase named downstream of NEK9 is NEK7, not NEK6.

### Supporting evidence
- PMID 12840024 (DOI: 10.1074/jbc.M303663200): Human/mouse cell lines and recombinant proteins; experimental biochemistry. NEK6 abundance and activity rose in mitosis, and activation needed phosphorylation of Ser206 in the activation loop. Nercc1/NEK9 directly phosphorylated recombinant NEK6 at Ser206 in vitro, giving about 20-25-fold activation, and co-expressing active Nercc1 stimulated NEK6. Direct; sign = activation.
- PMID 12101123 (DOI: 10.1101/gad.972202): Mammalian cell lines (Ptk2, CFPAC-1); experimental. Nercc1 (NEK9) bound NEK6 and was activated in mitosis. Interfering with Nercc1 caused spindle abnormalities and prometaphase arrest. Supports binding and pathway membership; activation of NEK6 itself is shown in 12840024.
- PMID 21642957 (DOI: 10.1038/emboj.2011.179): Human cell lines (HeLa); experimental. PLK1 and CDK1 activate NEK9 sequentially, and PLK1 controls prophase centrosome separation through NEK9 and ultimately through phosphorylation of Eg5 at the NEK6/7 site Ser1033. Places NEK9 -> NEK6/7 -> Eg5 in a defined mitotic cascade; indirect for NEK6 specifically, because NEK6 and NEK7 are treated together.

### Conflicting or context-specific evidence
- PMID 32184261 (DOI: 10.1242/jcs.241505): Reviewed, not counted as support. In EML4-ALK V3 cell models, the NEK9-dependent microtubule and migration phenotype needed NEK7. NEK6 is not mentioned in the abstract. The full text was requested from PMC but the response contained no body text, so whether NEK6 was tested and ruled out cannot be determined.
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): Reviewed, not counted as support. In EML4-ALK V3 cells the downstream kinase acting on Eg5 S1033 was NEK7. NEK6 is not mentioned in the abstract.
- PMID 35656694 (DOI: 10.1158/1541-7786.MCR-21-1010): Reviewed, not counted as support. EML4-ALK V3, but not V1, localised to spindle microtubules and caused mitotic errors in isogenic Beas-2B cells and in H3122 (V1) versus H2228 (V3) cells. This is consistent with assumption A3 that V1 does not engage the EML4 microtubule/NEK axis.
- All supporting evidence comes from mitosis. The EML4-ALK V3 NEK9/NEK7 phenotype is interphase. Whether NEK9 activates NEK6 in interphase has not been shown in the abstracts reviewed.

### Excluded references
- PMID 19690332 (DOI: 10.1126/scisignal.2000007): Abstract insufficient. Large-scale TCR phosphoproteomics in Jurkat cells; the abstract does not mention NEK9 or NEK6.

### Open questions for researcher judgment
- With assumption A3 (V1 does not engage the NEK9/NEK7/KIF11 axis), adding NEK6 would extend a branch that is expected to be inactive in V1. Is the NEK axis kept for comparison with V3, or for mitotic progression in general?
- NEK6 and NEK7 are about 76% identical and share upstream (NEK9) and downstream (Eg5 S1033) partners, so in a Boolean model they are largely redundant.

```yaml
{"verdict":"supported","interaction_type":"activation","confidence":"high","supporting_pmids":["12840024","12101123","21642957"],"excluded_pmids":["19690332"],"edge":["NEK9","stimulation","NEK6"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
