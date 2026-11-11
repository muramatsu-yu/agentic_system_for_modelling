## Edge: MAPK3 -> RAF1

**Verdict:** context-dependent
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK3, bimodal, RAF1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 10 references to this edge, and all 10 were reviewed and retrieved. No search_articles call was made; the linked references resolved direction and showed the sign conflict. Access was abstract-level only.

### Evidence summary
ERK1 (MAPK3) directly phosphorylates Raf-1 (RAF1/C-RAF), with conflicting functional outcomes, which explains the "bimodal" record. Negative feedback: after mitogen stimulation, MEK/ERK-dependent hyperphosphorylation of Raf-1 at proline-directed ERK sites blocks the Ras/Raf-1 interaction and desensitises Raf-1, until PP2A/Pin1 recycle it. ERK feedback phosphorylation of B-Raf also disrupts B-Raf/C-Raf heterodimers and lowers C-Raf activation (indirect inhibition of RAF1). Positive feedback: ERK1 phosphorylation of Raf-1 S289/S296/S301 after EGF stimulation sustained Raf-1 activation in the already-active pool. Over the time scale of pathway adaptation in growth-factor signalling, the reviewed abstracts favour net desensitisation of RAF1 by ERK. Proposed sign for the model: inhibition. Directness: direct (ERK phosphorylation of Raf-1 S/TP feedback sites); also indirect via BRAF feedback phosphorylation and loss of BRAF/CRAF heterodimers.

### Supporting evidence
- PMID 15664191 (DOI: 10.1016/j.molcel.2004.11.055): Mammalian cell lines (mouse/Xenopus systems), PDGF stimulation; experimental. Five of six Raf-1 downregulating sites are proline-directed ERK targets, and all need MEK signalling. Hyperphosphorylation inhibits the Ras/Raf-1 interaction and desensitises Raf-1. Direct; inhibition. ERK isoform not specified. Abstract only.
- PMID 16407412 (DOI: 10.1091/mbc.e04-12-1123): COS cells, EGF stimulation; experimental (MS mapping, phospho-specific antibodies, in vitro ERK1 kinase assay, alanine mutants). ERK1 phosphorylated Raf-1 S289/S296/S301, which depended on endogenous ERK activity in vivo. ERK1 expression sustained Raf-1 activation through these sites. Direct; activation (positive feedback); conflicting sign. Explicitly ERK1. Abstract only.
- PMID 19933846 (DOI: 10.1128/MCB.00569-09): Mouse NIH 3T3 and other cells; experimental. ERK feedback phosphorylation of B-Raf blocked Ras binding and B-Raf/C-Raf heterodimerization. Mutating the feedback sites increased heterodimerization and C-Raf activation. Indirect (via BRAF); inhibition. Abstract only.

### Conflicting or context-specific evidence
- Negative feedback [15664191; 19933846] versus positive feedback [16407412]. The studies differ in the sites, stimulus (PDGF versus EGF) and time frame. Positive feedback acts on a pre-activated Raf-1 pool, while negative feedback reduces Ras coupling and responsiveness to new stimuli.
- Only 16407412 names ERK1 specifically. The negative-feedback studies use MEK inhibition or generic "ERK", so ERK1 versus ERK2 is not resolved.
- Context: fibroblast/COS-type cells; no NSCLC or ALK-fusion data.

### Excluded references
- PMID 9922370 (DOI: 10.1152/physrev.1999.79.1.143): Review of MAPK modules. Background only.
- PMID 18988627 (DOI: 10.1093/nar/gkn892): HPRD database update. Database citation.
- PMID 23331499 (DOI: 10.1186/1752-0509-7-7): SignaLink 2 database. Database citation.
- PMID 9446616 (DOI: 10.1074/jbc.273.5.3021): IFN-gamma activates Raf-1 through Jak1, independently of Ras, in HeLa cells. Jak1 -> Raf-1; off-topic for ERK1 -> RAF1.
- PMID 18691976 (DOI: 10.1016/j.molcel.2008.07.007): Cell-cycle kinome phosphoproteomics in HeLa cells. High-throughput; no ERK1 -> Raf-1 functional evidence in the abstract.
- PMID 14654779 (DOI: 10.1038/sj.onc.1207185): ERK2-mediated feedback phosphorylation of a B-Raf C-terminal SPKTP motif in B cells and PC12 cells. Concerns B-Raf; does not address C-Raf/RAF1 in the abstract.
- PMID 19541618 (DOI: 10.1073/pnas.0901590106): ERK docking on KSR1 leads to feedback phosphorylation of KSR1 and B-Raf, promoting their dissociation. Concerns KSR1/B-Raf, not C-Raf. Off-topic for RAF1.

### Open questions for researcher judgment
- Encode MAPK3 -| RAF1, omit it, or merge ERK isoforms into one node with a single feedback edge. This is a modelling decision. A negative loop RAF1 -> MAP2K1 -> MAPK3 -| RAF1 may cause oscillation in asynchronous Boolean dynamics.
- A positive edge (MAPK3 -> RAF1) would add a RAS-independent self-sustaining loop. The reviewed abstracts describe positive feedback only for an already-activated Raf-1 pool, so they do not support that.

```yaml
{"verdict": "context-dependent", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["15664191", "16407412", "19933846"], "excluded_pmids": ["9922370", "18988627", "23331499", "9446616", "18691976", "14654779", "19541618"], "edge": ["MAPK3", "bimodal", "RAF1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
