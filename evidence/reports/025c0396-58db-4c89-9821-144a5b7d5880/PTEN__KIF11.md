## Edge: PTEN -> KIF11

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

Database-edge review. Literal queued edge: [PTEN, stimulation, KIF11]. One reference PMID was supplied. Source access: abstract only for He 2016; full text for the EML4-ALK papers used as context.

### Evidence summary
The single supplied reference describes a strictly mitotic relation: PTEN associates and co-localises with EG5 during mitosis, and PTEN depletion causes aberrant EG5 phosphorylation and abrogates EG5 recruitment to the mitotic spindle apparatus, producing shorter, disorganised spindles and chromosome misalignment in metaphase. Read as "PTEN is required for proper Eg5 phosphorylation state and spindle recruitment", the sign is activation and the direction PTEN -> Eg5 is supported, but the context is spindle assembly in HeLa cells and mouse material, not interphase Eg5 behaviour. In the EML4-ALK axis modelled here, interphase Eg5 recruitment to microtubules is attributed to NEK7-dependent phosphorylation at S1033 and to the presence of the V3 fusion on microtubules; PTEN plays no described role in that recruitment. Leaving this edge active makes simulated Eg5 activity PTEN-gated and independent of NEK7, which does not reflect the interphase evidence.
Proposed sign for the model: activation only if KIF11 is interpreted as a mitotic-spindle node; none (remove or render inactive) if KIF11 stands for interphase Eg5 in the V3 morphology/migration axis.
Directness: direct physical association and phosphorylation-state dependence reported, but mechanism (phosphatase activity versus scaffolding) is not resolved in the abstract.
Variant specificity: generic (cell-cycle biology; no EML4-ALK context).
Status in V1 base model: present-but-inactive for the migration axis — recommend excluding it from the logic that gates interphase Eg5, or constraining it to a mitotic interpretation of KIF11.

### Supporting evidence
- PMID 27492783 (DOI: 10.1038/ncomms12355): human HeLa cells and mouse material; experimental; abstract only. PTEN associates and co-localises with EG5 during mitosis; PTEN depletion induces aberrant EG5 phosphorylation and abrogates EG5 recruitment to the mitotic spindle, causing shorter spindles, chromosome misalignment in metaphase and catastrophic mitotic failure. Direct for a PTEN requirement in Eg5 spindle recruitment; mitosis-specific and silent on interphase.

### Conflicting or context-specific evidence
- PMID 38458397 (DOI: 10.1016/j.jbc.2024.107144): full text; context, not support. Interphase recruitment of Eg5 to microtubules in EML4-ALK V3 cells depends on NEK7 and on the S1033 site, with no PTEN involvement described; Eg5 normally does not associate with interphase microtubules at all, being recruited to spindle microtubules mainly through CDK1 T926 phosphorylation. This places the PTEN result in a different cell-cycle compartment from the modelled axis.
- PMID 39682703 (DOI: 10.3390/cells13231954): full text; context, not support. Interphase Eg5 localisation follows the V3-NEK9-NEK7 complex and is lost when the fusion leaves microtubules; PTEN is not part of this pathway.
- The abstract reports aberrant Eg5 phosphorylation on PTEN loss without stating whether PTEN acts as a phosphatase on Eg5, so the molecular sign could also be read as PTEN restraining inappropriate phosphorylation rather than activating Eg5.

### Excluded references
- none

### Open questions for researcher judgment
- What does KIF11 represent in this model: mitotic spindle competence (PTEN-relevant) or interphase Eg5 in the V3 morphology axis (NEK7-relevant)? The incoming logic must follow that decision, and currently a database default makes Eg5 PTEN-dependent and NEK7-independent.
- If both roles are wanted, two nodes or an explicit cell-cycle context would be required; this is a topology decision for the researcher, not something the literature resolves.
- No study examines PTEN and Eg5 in ALK-positive NSCLC cells, so transfer of this edge into the EML4-ALK context is an assumption.

```yaml
{"verdict":"context-dependent","interaction_type":"activation","confidence":"medium","supporting_pmids":["27492783"],"excluded_pmids":[],"edge":["PTEN","stimulation","KIF11"],"neko_session_id":"025c0396-58db-4c89-9821-144a5b7d5880"}
```
