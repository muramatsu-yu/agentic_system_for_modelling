## Edge: CASP3 -> BAD

**Verdict:** context-dependent
**Interaction type:** activation
**Confidence:** medium

Review scope: literal database edge [CASP3, stimulation, BAD] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. Two linked references were supplied and both were retrieved. One additional reference was surfaced by the bounded search run for the sibling edge BAD -> CASP3 and is used here because it addresses this claim directly. Access was abstract-level only; no full text was read.

### Evidence summary
Caspase cleavage of BAD at its N terminus is real and it makes BAD more pro-apoptotic: the truncated 15 kDa form is a stronger killer than full-length BAD, and a cleavage-resistant mutant is a weak one [11287608]. So the direction and the "stimulation" sign are defensible. The phase, however, is unambiguous in both usable sources: cleavage is detected only during ongoing cell death (interleukin-3 withdrawal, anti-Fas, TNF-alpha, TRAIL, Sindbis infection, irradiation, staurosporine), and one source makes the point that uncleaved BAD is actually pro-survival in healthy cells [15231831]. Encoding this as a standing edge therefore inverts BAD's resting-state behaviour. Proposed sign for the model: none (remove edge). Directness: direct proteolysis of BAD, although only one source pins the protease to caspase-3 specifically; the other says "caspases". Boolean role: execution-phase-only. Acts in a viable cell: no.

### Supporting evidence
- PMID 11287608 (DOI: 10.1128/MCB.21.9.3025-3036.2001): Mouse 32Dcl3 myeloid precursor cells (IL-3 deprivation) and human Jurkat T cells (anti-Fas, TNF-alpha, TRAIL); experimental (cleavage mapping, mutants, subcellular fractionation). BAD was cleaved at the N terminus during apoptosis to a 15 kDa form; the truncated protein was a more potent apoptosis inducer, localised to mitochondria, bound BCL-X(L) at least as well as wild type, and was more potent at inducing cytochrome c release, whereas a mutant resistant to caspase-3 cleavage was a weak inducer. Direct; names caspase-3 explicitly for the resistance mutant; entirely within an execution-phase context. Surfaced by the BAD -> CASP3 search.
- PMID 15231831 (DOI: 10.1074/jbc.M406775200): Mouse and human BAD, neurons and other cell types; experimental (splice variants, cleavage-site conservation, several death stimuli). Caspases convert BAD(L) into a pro-death fragment resembling the short splice variant, with the cleavage occurring selectively during cell death after growth-factor withdrawal. The same work shows endogenous and overexpressed BAD(L) inhibiting death in healthy cells, i.e. BAD is a pro-survival factor before its pro-apoptotic function is unlocked. Direct on the cleavage; the responsible protease is attributed to "caspases" rather than caspase-3 specifically.

### Conflicting or context-specific evidence
- The two usable sources differ on protease identity: one tests a caspase-3-resistant mutant, the other attributes cleavage to caspases generically, and it also reports a second murine-specific site not conserved in human BAD. For a human model this matters: the human protein is 43 residues shorter and was shown to respond to a narrower set of stimuli.
- The finding that full-length BAD is itself pro-survival before cleavage directly conflicts with the model's treatment of BAD as a uniformly pro-apoptotic node, independently of the CASP3 input.
- Neither study is in lung adenocarcinoma or an ALK-driven background.
- One linked reference is a correlative pharmacology study that measures Bcl2, Bax and cleaved caspase-3 in parallel without testing any causal link from caspase-3 to BAD; it was excluded rather than used as weak support.

### Excluded references
- PMID 29750154 (DOI: 10.1155/2018/4306579): Human osteosarcoma cell lines treated with ginsenoside Rg3; off-topic — the abstract reports correlated changes in Bcl2, Bax, cleaved caspase-3 and PI3K/AKT/mTOR under a natural-product treatment and makes no claim, causal or otherwise, about caspase-3 acting on BAD.

### Open questions for researcher judgment
- Whether the model should represent BAD's documented pro-survival state in healthy cells at all; a single Boolean BAD node cannot hold both the uncleaved pro-survival and the cleaved pro-death forms.
- Whether human BAD is cleaved by caspase-3 under the stimuli relevant to this project (ALK TKI withdrawal of survival signalling). Not addressed in any reviewed abstract.

```yaml
{"verdict": "context-dependent", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["11287608", "15231831"], "excluded_pmids": ["29750154"], "edge": ["CASP3", "stimulation", "BAD"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
