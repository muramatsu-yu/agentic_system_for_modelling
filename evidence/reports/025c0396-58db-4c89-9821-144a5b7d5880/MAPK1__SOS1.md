## Edge: MAPK1 -> SOS1

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK1, bimodal, SOS1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 5 references to this edge, and all 5 were reviewed and retrieved. Two primary studies linked to the sibling edge MAPK3 -> SOS1 (7478566, 7739560) are also cited, because they use p42/p44 MAP kinase (ERK2/ERK1) without separating isoforms. No search_articles call was made. Access was abstract-level only.

### Evidence summary
Growth-factor- and insulin-activated MAP kinase (ERK) directly phosphorylates the C-terminal proline-rich tail of SOS1 on several serines (human Sos1 S1132/S1167/S1178/S1193 and others). This is negative feedback: phosphorylation reduces Grb2 binding (alanine mutants bind Grb2 more strongly) or uncouples the Sos1-Grb2 complex from Shc and the EGF receptor. Insulin-stimulated, ERK pathway-dependent SOS phosphorylation and Grb2-SOS dissociation are blocked by a MEK inhibitor, and JNK activation does not reproduce them. The abstracts link this to transient Ras activation. No reviewed abstract reports a positive effect of ERK on SOS1. The "bimodal" label is probably explained by database records (SignaLink, review) and binding/phosphorylation co-occurrence rather than a documented activating effect. Proposed sign for the model: inhibition. Directness: direct (ERK phosphorylation of the SOS1 C-terminal tail, reducing Grb2/receptor coupling).

### Supporting evidence
- PMID 8816480 (DOI: 10.1128/MCB.16.10.5674): COS cells, human Sos1 constructs, growth-factor (EGF) stimulation; experimental (site mapping, alanine mutants). Identified MAP kinase phosphorylation sites in the hSos1 C-terminal proline-rich region; four were phosphorylated after growth-factor stimulation. Alanine replacement increased Grb2 binding affinity. Direct; inhibition (phosphorylation reduces Grb2-Sos1 association). Abstract only.
- PMID 8626428 (DOI: 10.1074/jbc.271.11.6328): CHO cells expressing the human insulin receptor and mouse 3T3-L1 adipocytes; experimental (insulin, osmotic shock, anisomycin, PD98059, N17Ras). The ERK pathway (not JNK) caused feedback SOS phosphorylation and dissociation of the Grb2-SOS complex, which a MEK inhibitor prevented. Direct dependence on ERK pathway activity; inhibition. Abstract only.
- PMID 7739560 (DOI: 10.1128/MCB.15.5.2791): 3T3-L1 adipocytes and CHO-IR cells; experimental (insulin, PDGF, serum, PMA, v-ras/v-raf). Insulin and other MAP kinase pathway activators caused SOS phosphorylation (reproduced by in vitro MAP kinase phosphorylation) and uncoupling of SOS from Grb2. The authors propose this accounts for transient Ras activation. Direct; inhibition. Abstract only. [Linked to sibling edge MAPK3 -> SOS1]
- PMID 7478566 (DOI: none): Mouse fibroblasts (3T3), EGF; experimental (in vitro p42/p44 MAPK phosphorylation, tryptic phosphopeptide mapping). Purified p42/p44 MAP kinase phosphorylated the mSos1 C-terminal tail at sites matching EGF-induced in vivo sites. Phosphorylation did not change Grb2 binding but reduced binding of the mSos1-Grb2 complex to Shc and the EGF receptor. Direct; inhibition (by a different coupling mechanism). Abstract only. [Linked to sibling edge MAPK3 -> SOS1]

### Conflicting or context-specific evidence
- Mechanism differs between studies, but the sign does not. Reduced Grb2-Sos1 affinity [8816480; 7739560; 8626428] versus intact Grb2 binding with loss of Shc/EGFR association [7478566]. All conclude the effect is negative.
- Context: much of the functional work uses insulin signalling in CHO-IR cells and 3T3-L1 adipocytes [8626428; 7739560]. The EGF context is covered by [8816480; 7478566]. There is no NSCLC or ALK-fusion data. In EML4-ALK cells, Grb2-SOS1 recruitment is cytoplasmic (fusion kinase/SHC1/GRB2) rather than at a ligand-bound receptor. Whether ERK feedback on SOS1 acts the same way there is not tested.
- Isoform: p42/p44 (ERK2/ERK1) are used together or not specified; no abstract separates MAPK1 from MAPK3.
- None of the abstracts directly measures Ras-GTP after blocking SOS1 phosphorylation. The inhibitory effect on Ras is inferred from complex dissociation (proposed in [7739560]).

### Excluded references
- PMID 10197981 (DOI: 10.1101/gad.13.7.804): Oncogenic Ras, through ERK, phosphorylates Smad2/Smad3 linker sites in mammary and lung epithelial cells. Concerns Smad2/3, not SOS1. Off-topic.
- PMID 23331499 (DOI: 10.1186/1752-0509-7-7): SignaLink 2 database. Database citation; no primary evidence.
- PMID 9922370 (DOI: 10.1152/physrev.1999.79.1.143): Review of MAPK modules. Background only.

### Open questions for researcher judgment
- An ERK -| SOS1 edge creates a negative loop (SOS1 -> KRAS -> RAF -> MEK -> ERK -| SOS1). In asynchronous Boolean dynamics with a sustained upstream input (constitutive EML4-ALK), this may produce oscillatory or cyclic attractors rather than a stable ON state. The researcher should decide whether to include it.
- Other ERK-dependent kinases (e.g., RSK) are reported elsewhere to phosphorylate SOS1. That was not assessed in this bounded review, so the share of feedback that is directly ERK-mediated versus routed through RSK is unresolved here.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["8816480", "8626428", "7739560", "7478566"], "excluded_pmids": ["10197981", "23331499", "9922370"], "edge": ["MAPK1", "bimodal", "SOS1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
