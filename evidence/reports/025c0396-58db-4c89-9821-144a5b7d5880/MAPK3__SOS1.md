## Edge: MAPK3 -> SOS1

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK3, bimodal, SOS1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 7 references to this edge, and all 7 were reviewed and retrieved. One primary study linked to the sibling edge MAPK1 -> SOS1 (8626428) is also cited, because it tests ERK pathway dependence without separating isoforms. No search_articles call was made. Access was abstract-level only.

### Evidence summary
Purified p42/p44 MAP kinase (ERK2/ERK1, with ERK1 = MAPK3) directly phosphorylates the C-terminal proline-rich tail of Sos1 at sites that match those phosphorylated in vivo after EGF stimulation. Several groups report a negative functional effect. Phosphorylation either lowers Grb2-Sos1 affinity (alanine mutants of the MAPK sites bind Grb2 more strongly), causes Grb2-SOS dissociation after insulin or other MAPK-activating stimuli (MEK inhibitor-sensitive, JNK-independent), or keeps Grb2 binding but uncouples the Sos1-Grb2 complex from Shc and the EGF receptor. The authors interpret this as feedback that limits Ras activation and makes it transient. No reviewed abstract reports that ERK activates SOS1. The "bimodal" label probably comes from database and computational sources (SignaLink, Reactome, NetworKIN, review) rather than a documented positive effect. Proposed sign for the model: inhibition. Directness: direct (ERK phosphorylation of the SOS1 C-terminal tail).

### Supporting evidence
- PMID 7478566 (DOI: none): Mouse fibroblasts (3T3), EGF; experimental (in vitro phosphorylation by purified p42/p44 MAPK, comparative tryptic phosphopeptide mapping). MAPK phosphorylated the mSos1 C-terminal tail at sites shared with EGF-stimulated cells. Phosphorylation did not affect Grb2 binding but reduced binding of mSos1-Grb2 to Shc and the EGF receptor. The authors propose an inhibitory role in attenuating Ras nucleotide exchange. Direct; inhibition. Abstract only.
- PMID 8816480 (DOI: 10.1128/MCB.16.10.5674): COS cells with human Sos1 constructs; experimental (site mapping, alanine mutants). Identified five MAPK sites in the hSos1 C-terminal region; four were phosphorylated after growth-factor stimulation. Alanine replacement increased Grb2 binding affinity. Direct; inhibition. Abstract only.
- PMID 7739560 (DOI: 10.1128/MCB.15.5.2791): 3T3-L1 adipocytes and CHO cells overexpressing the insulin receptor; experimental (insulin, PDGF, serum, PMA, v-ras/v-raf). Stimulus-induced SOS phosphorylation, reproduced by in vitro MAPK phosphorylation, paralleled Grb2-SOS dissociation. Grb2-Shc binding was unaffected. The authors propose this explains transient Ras activation. Direct; inhibition. Abstract only.
- PMID 8626428 (DOI: 10.1074/jbc.271.11.6328): CHO-IR cells and 3T3-L1 adipocytes; experimental (insulin, osmotic shock, anisomycin, PD98059, N17Ras). Feedback SOS phosphorylation and Grb2-SOS dissociation depended on the ERK pathway, not JNK, and were prevented by MEK inhibition. Direct pathway dependence; inhibition. Abstract only. [Linked to sibling edge MAPK1 -> SOS1]

### Conflicting or context-specific evidence
- Same sign, different mechanisms. Reduced Grb2-Sos1 affinity [8816480; 7739560; 8626428] versus intact Grb2 binding with loss of Shc/EGFR coupling [7478566]. All interpret the effect as negative.
- Isoform: the reagents (p42/p44 MAPK, MEK inhibition) do not separate ERK1 (MAPK3) from ERK2 (MAPK1).
- Context: fibroblasts, COS cells, CHO-IR and adipocytes; EGF and insulin signalling. There is no NSCLC or ALK-fusion data. The abstracts do not directly measure Ras-GTP after preventing SOS1 phosphorylation; the inhibitory effect on Ras is inferred.

### Excluded references
- PMID 23331499 (DOI: 10.1186/1752-0509-7-7): SignaLink 2 database. Database citation; no primary evidence.
- PMID 29145629 (DOI: 10.1093/nar/gkx1132): Reactome Pathway Knowledgebase update. Database citation; no primary evidence.
- PMID 9922370 (DOI: 10.1152/physrev.1999.79.1.143): Review of MAPK modules. Background only.
- PMID 17570479 (DOI: 10.1016/j.cell.2007.05.052): NetworKIN computational kinase-substrate prediction. Computational; no edge-specific experimental evidence in the abstract.

### Open questions for researcher judgment
- The ERK -| SOS1 negative loop (SOS1 -> KRAS -> RAF -> MEK -> ERK -| SOS1) may produce cyclic attractors under constitutive EML4-ALK input in asynchronous Boolean dynamics. The researcher should decide whether to include it, and from which ERK node(s).
- Other ERK-activated kinases (e.g., RSK) reportedly also phosphorylate SOS1. That was not assessed here.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["7478566", "8816480", "7739560", "8626428"], "excluded_pmids": ["23331499", "29145629", "9922370", "17570479"], "edge": ["MAPK3", "bimodal", "SOS1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
