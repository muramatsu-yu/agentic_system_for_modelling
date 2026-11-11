## Edge: GSK3B -> CCND1

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Candidate-node review (shortlist B, candidate GSK3B). Literal queued edge: [GSK3B, bimodal, CCND1]. Source: PubMed metadata/abstracts only.

### Evidence summary
GSK3B phosphorylates cyclin D1 at Thr286, which promotes CRM1-dependent nuclear export of cyclin D1. A non-phosphorylatable T286A mutant stays nuclear and is transforming. The supported sign is inhibition (post-translational, limiting nuclear cyclin D1 activity); the bimodal label is not supported. Only one supplied primary study supports the edge in the abstracts reviewed, and no ALK-positive study links GSK3B to cyclin D1. Confidence is therefore medium.

### Supporting evidence
- PMID 11124803 (DOI: 10.1101/gad.854900): Murine fibroblasts and immunocompromised mice; experimental. GSK-3B-dependent phosphorylation of cyclin D1 at Thr286 increased its binding to the exportin CRM1 and drove nuclear export during S phase. The T286A mutant stayed nuclear, transformed cells and promoted tumour growth. Direct; sign = inhibition of nuclear cyclin D1. Generic, non-lung. The abstract covers nuclear export. The related Thr286-dependent proteolysis of cyclin D1 is not described in this abstract.

### Conflicting or context-specific evidence
- PMID 37339995 (DOI: 10.1038/s41598-023-37006-2): Reviewed, not counted as support. In ALK-positive H3122 (V1) and H2228 (V3) cells, alectinib plus the SHP2 inhibitor SHP099 changed cyclin D1 expression and caused G1 arrest. The authors attribute this to suppressed RAS/MAPK signalling; GSK3B was not examined. In ALK NSCLC, cyclin D1 may be controlled mainly through MAPK-driven transcription, not GSK3B.
- In a Boolean model, cyclin D1 nuclear export (a change in localisation) is hard to tell apart from loss of activity. Representing it as inhibition is a modelling abstraction.

### Excluded references
- PMID 10385618 (DOI: 10.1101/gad.13.12.1501): Review on CDK inhibitors; no abstract available; cannot evaluate GSK3B-CCND1 from the record.
- PMID 10486203 (DOI: 10.1006/geno.1999.5875): Off-topic. Cloning of the GSK3B promoter; cyclin D1 is not studied.

### Open questions for researcher judgment
- The best-known primary study of GSK3B-dependent cyclin D1 proteolysis was not among the supplied references and was not retrieved under the search cap. If cyclin D1 degradation (not just export) needs a citation, a dedicated follow-up is required.
- Does the base network already give CCND1 a MAPK/ERK-dependent input? If so, GSK3B would add a second, AKT-dependent brake.

```yaml
{"verdict":"supported","interaction_type":"inhibition","confidence":"medium","supporting_pmids":["11124803"],"excluded_pmids":["10385618","10486203"],"edge":["GSK3B","bimodal","CCND1"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
