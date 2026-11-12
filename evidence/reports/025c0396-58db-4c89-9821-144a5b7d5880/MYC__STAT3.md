## Edge: MYC -> STAT3

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** low

Review scope: literal OmniPath edge [MYC, inhibition, STAT3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. The single unique linked reference [17093053] was retrieved; because it did not resolve direction or sign, one search_articles call was made (MYC or c-Myc in title AND STAT3 in title AND repress/represses/inhibits/inhibition/downregulates/negatively in title), returning 22 hits of which the first 10 were listed and the top 4 screened by metadata. Access was abstract/metadata-level only; no full text was read. Note that 17093053 is also linked to MYC -| MAPK1 in this cluster. Source: PubMed.

### Evidence summary
No retrieved source tests whether c-Myc causally inhibits STAT3. The only linked reference is a genome-wide c-Myc ChIP-PET and expression study in human B-lymphoid tumour cells whose abstract reports aggregate counts (>4,000 occupied loci, 668 regulated targets, 48 transcription factors) but names no individual target, so it cannot establish that STAT3 is a Myc-repressed gene; at best it would support occupancy, which is not mechanistic support for repression. The bounded search surfaced only literature running in the opposite direction, in which STAT3 is upstream of MYC: HDAC8-dependent STAT3 stabilisation sustains MYC in AML [42014858], IL-6/STAT3 autocrine signalling maintains c-MYC in colorectal cancer [40410534], STAT3/MYC blockade in triple-negative breast cancer [40282497], and Hsp110 inhibition inactivating a p-STAT3/c-Myc axis in breast cancer [39550832]. None of these perturbs MYC and measures STAT3, so they establish the dominant axis orientation without formally refuting a reverse effect. Proposed sign for the model: none (remove edge) unless a direction-matched primary source is produced. Directness: not established — no causal relation in the stated direction was found; any MYC-to-STAT3 effect would at minimum require transcription of an intermediate (for example a SOCS-family or phosphatase gene), which no retrieved abstract documents. Boolean role: n.a.

### Supporting evidence
- PMID 42014858 (DOI: 10.1038/s41375-026-02950-1): Human KMT2A-rearranged AML cells, mouse KMT2A::MLLT3 model and patient-derived xenografts; genetic knockout, pharmacological inhibition and biochemistry; experimental. HDAC8 binds STAT3 and promotes its deacetylation/stabilisation; HDAC8 inhibition degrades STAT3 and thereby downregulates MYC. Places STAT3 upstream of MYC (reverse of the stated edge); no MYC-to-STAT3 regulation is tested. Indirect for this edge.
- PMID 40410534 (DOI: 10.1007/s12672-025-02498-z): Human colorectal cancer cell lines (HCT116, RKO, HT29, SW480) and HCT116 xenografts in nude mice; pharmacological perturbation with Western blot/immunohistochemistry; experimental. Sunitinib malate disrupts an autocrine IL-6/STAT3/c-MYC/TWIST/MMP2 axis, with c-MYC downregulated downstream of STAT3. Reverse direction; indirect for this edge.
- PMID 40282497 (DOI: 10.3390/cancers17081321): Human triple-negative breast cancer cells plus zebrafish xenografts; natural-product pharmacology with protein and genomic analyses; experimental. Phyto-sesquiterpene lactones act by blocking a STAT3/MYC pathway, again with MYC downstream. Reverse direction; indirect for this edge.
- PMID 39550832 (DOI: 10.1016/j.biopha.2024.117694): Human breast cancer cell lines with TCGA/GEO analysis; compound screening and in vitro validation; experimental plus computational. The Hsp110 inhibitor AN-329 acts through a p-STAT3/c-Myc axis, with c-Myc downstream of phospho-STAT3. Reverse direction; indirect for this edge.

### Conflicting or context-specific evidence
- All direction-informative evidence retrieved points the other way (STAT3 -> MYC), which is already the orientation encoded elsewhere in the model; nothing retrieved supports a negative MYC-to-STAT3 input in growth-factor or oncogenic signalling in epithelial cancer cells.
- The contexts retrieved are AML, colorectal, breast and B-lymphoid tumour cells; none is NSCLC or ALK-positive.
- An absence of direction-matched tests is not the same as refutation, which is why this is recorded as insufficient evidence rather than contradicted.

### Excluded references
- PMID 17093053 (DOI: 10.1073/pnas.0604129103): abstract insufficient — genome-wide c-Myc binding/target mapping in human B cells; STAT3 is not named in the abstract, no sign is reported for any individual target, and binding-site occupancy alone would not constitute mechanistic support for repression.

### Open questions for researcher judgment
- Whether the OmniPath record traces to a specific target-gene table in the ChIP-PET supplement; if STAT3 appears there as a Myc-occupied and downregulated gene, the edge would still be transcriptional, cell-type-specific (B-lymphoid) and would need a dedicated re-review before use in an epithelial model.
- Whether any MYC-driven negative regulator of STAT3 within model scope justifies an explicitly indirect edge; that would require its own candidate report.
- 18 further search hits beyond the four screened were not reviewed (bounded retrieval).

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "low", "supporting_pmids": ["42014858", "40410534", "40282497", "39550832"], "excluded_pmids": ["17093053"], "edge": ["MYC", "inhibition", "STAT3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
