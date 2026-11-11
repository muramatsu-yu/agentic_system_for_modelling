## Edge: MAPK1 -> RAF1

**Verdict:** context-dependent
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK1, bimodal, RAF1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 27 references to this edge. This review covers a sample of 10 of those 27 (curated sources first), as supplied by the orchestrator. All 10 were retrieved. Only one of the 10 (15664191) is a primary study of ERK regulating Raf-1. Two primary studies linked to the sibling edge MAPK3 -> RAF1 (16407412, 19933846) are also cited, because they use "ERK" generically or ERK1, and they explain the bimodal record. No search_articles call was made. Access was abstract-level only.

### Evidence summary
Activated ERK directly phosphorylates Raf-1 (RAF1/C-RAF) on several proline-directed S/TP sites, with two reported functional outcomes. The better-supported one is negative feedback. After mitogen (PDGF) stimulation, MEK/ERK-dependent hyperphosphorylation of six Raf-1 sites (five of them ERK targets) blocks the Ras/Raf-1 interaction and desensitises Raf-1 to further stimuli, until PP2A/Pin1 recycle it. ERK feedback phosphorylation of B-Raf also disrupts B-Raf/C-Raf heterodimerization and lowers C-Raf activation, an indirect inhibitory route to RAF1. In contrast, ERK1 phosphorylation of Raf-1 S289/S296/S301 after EGF stimulation has been reported to sustain Raf-1 activity (positive feedback) on a pre-activated Raf-1 pool. This explains the "bimodal" label. In growth-factor signalling in epithelial and fibroblast cells, the reviewed abstracts favour net desensitisation (inhibition) over the time scale of pathway adaptation. Positive feedback may apply transiently to the already-active pool. Proposed sign for the model: inhibition. Directness: direct (ERK phosphorylation of Raf-1 S/TP feedback sites); there is also an indirect route via BRAF feedback phosphorylation that disrupts BRAF/CRAF heterodimers.

### Supporting evidence
- PMID 15664191 (DOI: 10.1016/j.molcel.2004.11.055): Mammalian cell lines (mouse/Xenopus systems), PDGF stimulation; experimental (phosphosite mapping, mutants, MEK inhibition). Six Raf-1 sites contribute to Raf-1 downregulation after mitogen stimulation. Five are proline-directed ERK targets, and all need MEK signalling. Hyperphosphorylation inhibits the Ras/Raf-1 interaction and desensitises Raf-1; PP2A and Pin1 then return Raf-1 to a signalling-competent state. Direct; inhibition (negative feedback). ERK isoform not specified in the abstract. Abstract only.
- PMID 16407412 (DOI: 10.1091/mbc.e04-12-1123): COS cells and other mammalian cells, EGF stimulation; experimental (MS phosphosite mapping, phospho-specific antibodies, in vitro ERK1 kinase assays, S289/296/301A mutants). ERK1 phosphorylated Raf-1 S289/S296/S301 in vitro, and in vivo phosphorylation depended on endogenous ERK activity. ERK1 expression sustained Raf-1 activation in a manner that depended on these sites. Direct; activation (positive feedback), so conflicting sign. Abstract only. [Linked to sibling edge MAPK3 -> RAF1]
- PMID 19933846 (DOI: 10.1128/MCB.00569-09): Mouse NIH 3T3 and other cells, PDGF; experimental (feedback-site mutants, Pin1). ERK-dependent feedback phosphorylation of B-Raf blocked binding to activated Ras and disrupted heterodimerization with C-Raf. Mutating the B-Raf feedback sites increased heterodimerization and C-Raf activation. Indirect (via BRAF); inhibition of RAF1 activation. Abstract only. [Linked to sibling edge MAPK3 -> RAF1]

### Conflicting or context-specific evidence
- Sign conflict: negative feedback (desensitisation; loss of Ras binding) [15664191; 19933846] versus positive feedback (sustained activation of the pre-activated Raf-1 pool through S289/S296/S301) [16407412]. The studies differ in the sites examined, the stimulus (PDGF versus EGF) and the time frame. The abstracts do not reconcile them.
- Isoform: 16407412 used ERK1 explicitly. The other studies refer to "ERK" generically. No abstract separates ERK2 (MAPK1) from ERK1.
- Context: fibroblast/COS-type cells; no NSCLC or ALK-fusion data. RAF1 activity in EML4-ALK cells depends on RAS input. The relative weight of ERK -| RAF1 feedback versus ALK -> RAS drive under ALK TKI is not addressed.

### Excluded references
- PMID 9922370 (DOI: 10.1152/physrev.1999.79.1.143): Review of MAPK three-kinase modules (yeast to human). Background only.
- PMID 11409918 (DOI: 10.1006/mcbr.2001.0286): Insulin receptor, IRS, Raf-1 and ERKs co-immunoprecipitate in Hep3B cells. Complex/binding only; no direction or sign.
- PMID 15849194 (DOI: 10.1074/jbc.M413374200): Pak1 phosphorylates Raf-1 S338/S339, driving mitochondrial translocation and BAD phosphorylation. Pak1 -> Raf-1; off-topic for ERK.
- PMID 18988627 (DOI: 10.1093/nar/gkn892): HPRD database update. Database citation; no primary evidence.
- PMID 23180781 (DOI: 10.1093/nar/gks1147): InnateDB database update. Database citation; no primary evidence.
- PMID 23331499 (DOI: 10.1186/1752-0509-7-7): SignaLink 2 database. Database citation; no primary evidence.
- PMID 18775330 (DOI: 10.1016/j.molcel.2008.07.024): ERK dimers are needed for activating cytoplasmic substrates through scaffold complexes. Does not address Raf-1 regulation. Off-topic.
- PMID 8226933 (DOI: none): Properties of MEK1/2/3 and ERK phosphorylation of MEK. Concerns MEK, not Raf-1. Off-topic for this edge.
- PMID 8388392 (DOI: none): Cloning of human MEK1 and MEK2. Off-topic.

### Open questions for researcher judgment
- Whether to encode MAPK1 -| RAF1 (negative feedback, the dominant reading), drop the edge to avoid a fast negative loop (RAF1 -> MAP2K1 -> MAPK1 -| RAF1), or keep it only as a delayed or attenuating influence. This is a modelling choice; asynchronous Boolean dynamics may oscillate with the loop.
- The positive-feedback report [16407412] concerns sustaining activity in already-active Raf-1. A Boolean activation edge would let ERK maintain RAF1 without RAS, which the abstracts do not support.
- The remaining 17 OmniPath-linked references were not reviewed (bounded sample).

```yaml
{"verdict": "context-dependent", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["15664191", "16407412", "19933846"], "excluded_pmids": ["9922370", "11409918", "15849194", "18988627", "23180781", "23331499", "18775330", "8226933", "8388392"], "edge": ["MAPK1", "bimodal", "RAF1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
