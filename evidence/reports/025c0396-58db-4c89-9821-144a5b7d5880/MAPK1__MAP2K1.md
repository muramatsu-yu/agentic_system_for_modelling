## Edge: MAPK1 -> MAP2K1

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK1, bimodal, MAP2K1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 30 references to this edge. This review covers a sample of 10 of those 30 (curated sources first), as supplied by the orchestrator. All 10 were retrieved. One PMID linked to the sibling edge MAPK1 -> RAF1 (8226933) is also cited because it addresses ERK phosphorylation of MEK. No search_articles call was made; the linked references resolved direction and sign. Access was abstract-level only.

### Evidence summary
Activated ERK2 (MAPK1) binds MEK1 (MAP2K1) through an N-terminal docking site on MEK1 and directly phosphorylates it on threonines in the proline-rich sequence (Thr292, and Thr386 in vitro). Functionally, this is negative feedback. ERK phosphorylation of MEK1 Thr292 blocks PAK1 phosphorylation of Ser298 and Rac-PAK-enhanced MEK1-ERK complex formation, and preventing Thr292 phosphorylation prolongs phosphorylation of MEK1's activating sites (Ser218/Ser222) during adhesion. In vitro, ERK2 phosphorylation of MKK1 is described as feedback inhibition. The "bimodal" label is probably explained by (a) the many records of MEK1 -> ERK2 activation in the opposite direction, (b) ERK-MEK binding/docking records, and (c) one report where Thr292 phosphorylation releases active ERK2 from MEK1 to permit nuclear translocation and proliferation (a positive effect on ERK output, not on MEK1 activity). This feedback is specific to MEK1; the Thr292 site is not regulated in MEK2. Proposed sign for the model: inhibition. Directness: direct (ERK2 phosphorylation of MEK1 Thr292).

### Supporting evidence
- PMID 14993270 (DOI: 10.1128/MCB.24.6.2308-2317.2004): Mammalian cells (COS and fibroblasts) during adhesion; experimental (site mutants). Activated ERK phosphorylated MEK1 Thr292, which blocked PAK phosphorylation of Ser298 and Rac-PAK-enhanced MEK1-ERK complex formation. Preventing Thr292 phosphorylation prolonged phosphorylation of Ser298 and of the activating sites Ser218/Ser222. Direct; negative feedback on MEK1 activation; MEK1-specific. Abstract only.
- PMID 10567369 (DOI: 10.1074/jbc.274.48.34029): Human cell line and in vitro kinase assays; experimental. ERK2 feedback-phosphorylated MEK1 on Thr292 and Thr386, which needed MEK1's N-terminal ERK-binding site. Direct phosphorylation and docking; the abstract does not state the functional sign of the feedback. Abstract only.
- PMID 17254543 (DOI: 10.1016/j.abb.2006.11.031): Recombinant proteins, in vitro kinetics; biochemical. Activated ERK2 phosphorylated constitutively active MKK1, described as feedback inhibition. MP1 and MP1/p14 scaffolds impeded this feedback. Direct; negative (in vitro). Abstract only.
- PMID 17928366 (DOI: 10.1096/fj.07-8650com): Rat primary hepatocytes; experimental (MEK1/MEK2 mutants). ERK2 phosphorylated MEK1 Thr292, releasing active ERK2 from MEK1. Together with PAK-mediated Ser298 phosphorylation, this controlled ERK2 nuclear translocation and proliferation. MEK2 did not undergo this regulation. Direct; context-specific: the effect is on MEK1-ERK2 complex dissociation and ERK2 localisation (positive for ERK nuclear output), not activation of MEK1 kinase. Abstract only.
- PMID 8226933 (DOI: none): Recombinant MEK1/MEK2/MEK3 and ERK1/ERK2, Swiss 3T3 lysates; biochemical. ERK phosphorylated MEKs, preferentially on threonine, and MEKs complexed with ERKs in vitro. Direct phosphorylation; no functional sign. Abstract only. [Linked to sibling edge MAPK1 -> RAF1]

### Conflicting or context-specific evidence
- Sign: inhibitory for MEK1 activation [14993270; 17254543]. In hepatocytes, the same Thr292 phosphorylation was framed as a release step that supports ERK2 nuclear signalling and proliferation [17928366]. This is not activation of MEK1, but it shows that the downstream consequence of the feedback can be pro-proliferative.
- MEK1-specific: Thr292 feedback regulation was not seen for MEK2 [17928366]. If the model has a MAP2K1 node only, this matches; a merged MEK node would overstate the feedback.
- Context: the key functional work is in adherent fibroblast/COS-type cells and hepatocytes, plus in vitro biochemistry. There is no NSCLC or ALK-fusion data.
- Many OmniPath-linked references concern MEK1 -> ERK2 (the opposite direction) or binding. These do not support MAPK1 -> MAP2K1 regulation.

### Excluded references
- PMID 17255949 (DOI: 10.1038/sj.emboj.7601523): Mxi2 (p38-alpha isoform) promotes ERK1/2 nuclear import. Off-topic.
- PMID 8670897 (DOI: none): MAPKK-1/ERK-2 and Rac in NFAT regulation in T cells. MEK -> ERK direction; off-topic for ERK -> MEK.
- PMID 12594221 (DOI: 10.1074/jbc.M300485200): Engineered ERK2 identifies EDD and Tpr as substrates. Off-topic.
- PMID 8157000 (DOI: 10.1002/j.1460-2075.1994.tb06424.x): Raf-1 phosphorylates MEK1 Ser217/Ser221. Raf -> MEK; off-topic for this edge.
- PMID 9351825 (DOI: 10.1093/emboj/16.21.6426): PAK1 phosphorylates MEK1 Ser298 and cooperates with Raf-1. PAK -> MEK; off-topic for ERK -> MEK.
- PMID 11823456 (DOI: 10.1074/jbc.M107776200): ERK2 point mutants that disrupt MEK1/2 binding have reduced activation by EGF. Concerns MEK -> ERK activation and binding; not ERK regulation of MEK.

### Open questions for researcher judgment
- An ERK2 -| MEK1 edge creates a two-node negative feedback loop (MAP2K1 -> MAPK1 -| MAP2K1). In asynchronous Boolean semantics this can produce oscillations or cyclic attractors under constant input. The researcher should decide whether this fast, partial feedback is worth representing at Boolean resolution, or is better omitted (with ERK -| SOS1/RAF1 feedbacks providing pathway-level adaptation).
- The remaining 20 OmniPath-linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["14993270", "10567369", "17254543", "17928366", "8226933"], "excluded_pmids": ["17255949", "8670897", "12594221", "8157000", "9351825", "11823456"], "edge": ["MAPK1", "bimodal", "MAP2K1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
