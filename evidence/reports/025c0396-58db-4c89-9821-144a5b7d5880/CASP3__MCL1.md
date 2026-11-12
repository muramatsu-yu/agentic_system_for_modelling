## Edge: CASP3 -> MCL1

**Verdict:** context-dependent
**Interaction type:** inhibition
**Confidence:** high

Review scope: literal database edge [CASP3, inhibition, MCL1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. Three linked references were supplied and all three were retrieved. No search_articles call was made. Access was abstract-level only; no full text was read.

### Evidence summary
Caspase-3 cleaves Mcl-1 at Asp-127 and Asp-157, removing the N-terminal domain and releasing the pro-apoptotic partners it sequesters [15637055]. A second study independently identifies Mcl-1L as a substrate of both granzyme B and caspase-3, with loss of Mcl-1L freeing Bim to permeabilise mitochondria [15014070]. Direction and sign are therefore correct. Phase is not: both datasets are generated in cells being killed — TRAIL-treated Jurkat cells, and cytotoxic-lymphocyte-style granzyme B delivery — and in the TRAIL system the cleavage is a required amplification step downstream of caspase-8 and caspase-3 activation, not an input that sets resting Mcl-1 levels. Proposed sign for the model: none (remove edge). Directness: direct proteolysis of MCL1 by caspase-3. Boolean role: execution-phase-only. Acts in a viable cell: no.

### Supporting evidence
- PMID 15637055 (DOI: 10.1074/jbc.M412819200): Human Jurkat leukaemia T cells, TRAIL-induced apoptosis; experimental (site-directed mutagenesis, interaction mapping). TRAIL-induced death required specific cleavage of Mcl-1 at Asp-127 and Asp-157 by caspase-3; mutation of both sites made cells resistant to TRAIL; the C-terminal Mcl-1 fragment became pro-apoptotic and cooperated with tBid, Bak and VDAC1. Bcl-2 and Bcl-X(L) were not similarly affected, so the effect is Mcl-1-selective. Direct; wholly within an execution-phase context; the authors position it as potentiating mitochondrial perturbation after caspase-8/caspase-3 are already active.
- PMID 15014070 (DOI: 10.1074/jbc.M313234200): Human HeLa and Jurkat cells, granzyme B plus replication-deficient adenovirus (cytotoxic-lymphocyte-free killing); experimental (in-vitro translation, co-immunoprecipitation). Mcl-1L, which sits mainly on the outer mitochondrial membrane, is a substrate for granzyme B and for caspase-3, with the two enzymes targeting different sites; Mcl-1L binds all three Bim isoforms and its degradation releases Bim to drive cytochrome c release. Direct for the caspase-3 substrate claim; again only during active killing.

### Conflicting or context-specific evidence
- In these systems Mcl-1 is lost by proteolysis, not by the proteasomal route that dominates in untreated cells: TRAIL did not activate proteasomal degradation of Mcl-1 in Jurkat cells [15637055]. The model's MCL1 node, if it is meant to track the steady-state protein, is governed in a viable cell by synthesis and ubiquitin-dependent turnover, which this edge does not represent.
- One linked reference deals almost entirely with granzyme B cleavage-site mapping and the properties of granzyme-B-derived Mcl-1 fragments; its abstract does not establish caspase-3 cleavage, so it was excluded rather than counted as a third independent source.
- Cell contexts are leukaemic T cells, HeLa and breast carcinoma; none is lung adenocarcinoma or ALK-driven. The stimuli (TRAIL, granzyme B) are immune-mediated death signals absent from the modelled perturbations (ALK TKI, EGF, heregulin).
- Note a sign interaction with the rest of the module: this edge, together with the caspase-3 edges onto BCL2 and BAD, means any transient executioner activity strips all three anti-apoptotic/pro-survival brakes at once, which is precisely the amplification these papers describe — and precisely what should not be running at an untreated baseline.

### Excluded references
- PMID 15713684 (DOI: 10.1074/jbc.M411377200): Human breast carcinoma, HeLa and Jurkat cells; abstract insufficient for this edge — it maps granzyme B cleavage of Mcl-1 after Asp-117/127/157 and characterises granzyme-B-derived fragments and Mcl-1/Bim disruption, without demonstrating caspase-3-mediated cleavage. Caspase-3 appears only as an indexing term, and inferring support from that would be inference from metadata rather than from reported results.

### Open questions for researcher judgment
- Whether MCL1 in this model represents protein abundance (set mainly by synthesis and proteasomal turnover in a viable cell) or functional free Mcl-1. The answer determines whether a caspase cleavage edge belongs on this node at all.
- Whether caspase-3-mediated Mcl-1 cleavage occurs in ALK-positive NSCLC under TKI treatment, where Mcl-1 loss is usually reported as a transcriptional/turnover event. Not addressed by any reviewed abstract.

```yaml
{"verdict": "context-dependent", "interaction_type": "inhibition", "confidence": "high", "supporting_pmids": ["15637055", "15014070"], "excluded_pmids": ["15713684"], "edge": ["CASP3", "inhibition", "MCL1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
