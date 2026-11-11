## Edge: GSK3B -> MYC

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** high

Candidate-node review (shortlist B, candidate GSK3B). Literal queued edge: [GSK3B, bimodal, MYC]. Source: PubMed metadata/abstracts only.

### Evidence summary
GSK3 phosphorylates c-Myc at Thr58, but only after ERK has first phosphorylated Ser62. Thr58 phosphorylation creates a binding site for the SCF(Fbw7) ubiquitin ligase, which leads to c-Myc ubiquitination and proteasomal degradation. PI3K signalling stabilises Myc by restraining GSK3. The supported sign is inhibition (post-translational destabilisation); the bimodal label is not supported. The mechanism is generic. No ALK-positive NSCLC study tested GSK3B -> MYC; in ALK-fusion settings, MYC is reported downstream of STAT3 and of Wnt/beta-catenin.

### Supporting evidence
- PMID 11018017 (DOI: 10.1101/gad.836800): Mammalian cell lines; experimental. Ser62 phosphorylation (via Ras/ERK) stabilised Myc, while Thr58 phosphorylation, which needs prior Ser62 phosphorylation and is likely carried out by GSK-3, was associated with degradation. The Ras-dependent PI3K pathway controlled Myc accumulation, probably through GSK-3. Sign = inhibition. The abstract describes GSK-3 as the "likely" kinase.
- PMID 15150404 (DOI: 10.1073/pnas.0402770101): Human cell lines (HeLa, fibroblasts) plus in vitro ubiquitination; experimental. GSK3 phosphorylation of Thr58 controlled Fbw7 binding to c-Myc and Fbw7-mediated ubiquitination and degradation. Direct; sign = inhibition. Generic context.

### Conflicting or context-specific evidence
- PMID 39551860 (DOI: 10.1038/s41698-024-00757-w): Reviewed, not counted as support. In patient-derived ALK+ NSCLC cells that persisted under alectinib, knocking down tankyrase stabilised Axin, lowered beta-catenin and reduced c-MYC transcription. This is a transcriptional Wnt/beta-catenin route to MYC in ALK NSCLC; GSK3B is not named in the abstract, though it is a component of the Axin destruction complex in the generic literature.
- PMID 40957487 (DOI: 10.1016/j.cellsig.2025.112128): Reviewed, not counted as support. In NPM-ALK-expressing Ba/F3 cells, c-Myc was a STAT3 target gene that depended on STAT3 Y705 phosphorylation. This is a STAT3 transcriptional route, separate from GSK3B. Lymphoma model, not NSCLC.
- Because Thr58 phosphorylation needs Ser62 to be phosphorylated first (11018017), ERK and GSK3B act together on MYC stability, with opposite signs. A single GSK3B -| MYC edge leaves out this ERK dependence.

### Excluded references
- PMID 10671551 (DOI: 10.1074/jbc.275.7.5081): Off-topic or mis-attributed. This is a Helicobacter pylori thioredoxin system paper with no GSK3B or MYC content.

### Open questions for researcher judgment
- Does the base network already give MYC a STAT3 or ERK input? If so, would GSK3B add useful logic (protein stability during TKI-induced AKT loss), or redundancy?
- The supplied list contains a mis-attributed reference (10671551), which suggests the OmniPath provenance for this edge should be spot-checked.

```yaml
{"verdict":"supported","interaction_type":"inhibition","confidence":"high","supporting_pmids":["11018017","15150404"],"excluded_pmids":["10671551"],"edge":["GSK3B","bimodal","MYC"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
