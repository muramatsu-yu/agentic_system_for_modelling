## Edge: BCL2L11 -> CASP3

**Verdict:** supported
**Interaction type:** activation
**Confidence:** high

Review scope: literal database edge [BCL2L11, stimulation, CASP3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. The database record carries no linked reference, so one bounded search_articles call was made for Bim-dependent Bax/caspase/cytochrome c apoptosis; a second bounded search served the sibling edge CASP3 -> BCL2L11. Access was abstract-level only; no full text was read.

### Evidence summary
BIM-to-caspase-3 activation is well supported by primary experimental work even though the database lists no reference. In neurons deprived of trophic support, induction and JNK-dependent phosphorylation of BIM(EL) are required for BAX-dependent cytochrome c release, caspase activation and death [12818176]; after focal cerebral ischaemia, BimL binds Bax and drives Bax translocation to mitochondria, and blocking that interaction prevents apoptosis [15356200]. In a human oncogene-driven setting closer to this project, raising Bim in KIT-D816V mast cells by proteasome inhibition produced caspase-3 activation and apoptosis, and a caspase-3 inhibitor reduced the death [23152053]. The relationship is real and positively signed but it is not a direct enzymatic step. Proposed sign for the model: activation. Directness: indirect — BIM neutralises/antagonises MCL1, BCL2 and BCL-X(L) and activates BAX/BAK, causing mitochondrial outer membrane permeabilisation and cytochrome c release, which with APAF1 forms the apoptosome that activates caspase-9, which in turn cleaves procaspase-3. The BAX, cytochrome c and caspase-activation steps are shown in the reviewed sources; the APAF1 and caspase-9 steps are textbook but are not individually resolved in these abstracts. Boolean role: amplifying/permissive — BIM triggers caspase-3 only when the anti-apoptotic reserve (MCL1, BCL2) is not holding it, so the rule should be gated on those nodes rather than making BIM alone sufficient. Acts in a viable cell: yes — this is the pre-commitment input that decides whether apoptosis starts.

### Supporting evidence
- PMID 12818176 (DOI: 10.1016/s0896-6273(03)00355-6): Mouse/rat sympathetic and cerebellar neurons, trophic factor deprivation; experimental (pathway inhibition and activation, phospho-site mutagenesis). Trophic factor deprivation induced and phosphorylated BIM(EL) at Ser65; BIM(EL) and HRK were critical for BAX-dependent cytochrome c release, caspase activation and apoptosis; JNK inhibition prevented BIM induction/phosphorylation and abrogated apoptosis. Indirect route (BIM -> BAX -> cytochrome c -> caspase activation), direction and positive sign both supported; caspase-3 is not resolved separately from other caspases in the abstract.
- PMID 15356200 (DOI: 10.1523/JNEUROSCI.1745-04.2004): Rat, transient focal cerebral ischaemia, neurons; experimental (JNK inhibitor SP600125, co-immunoprecipitation, TUNEL). BimL was induced and phosphorylated, interacted with Bax, and Bax translocated to mitochondria; inhibiting JNK blocked the BimL-Bax interaction and neuronal apoptosis. Supports the BIM -> BAX intermediate step specifically; indirect with respect to caspase-3.
- PMID 23152053 (DOI: 10.1038/cddis.2012.157): Human cord-blood-derived mast cells and HMC-1 lines carrying KIT V560G and D816V activating mutations; experimental (proteasome inhibitor MG132, caspase-3 inhibitor). Increased Bim protein accompanied caspase-3 activation and apoptosis, and a caspase-3 inhibitor reduced the apoptosis; reduced ERK activity was the upstream cause of Bim accumulation. Human, oncogene-driven, with caspase-3 named explicitly — the closest context match available; still indirect and based on a pharmacological rather than genetic Bim manipulation.

### Conflicting or context-specific evidence
- Two of the three sources are neuronal and rodent; the human source is a mast-cell leukaemia line. No reviewed study is in lung adenocarcinoma or ALK-positive cells, although the KIT-D816V setting is a close functional analogue of an RTK-fusion-driven survival signal restraining Bim.
- Sufficiency is not established anywhere. In each system Bim acts against a background of limited anti-apoptotic protein; where MCL1 or BCL2 is abundant, Bim is sequestered and no caspase activation follows. Encoding BIM as sufficient for CASP3 would overstate the evidence and is the likeliest proximate cause of caspase-3 being ON at an untreated baseline.
- The sources use different Bim isoforms and different activation modes (transcriptional induction, phosphorylation, stabilisation after blocked degradation). A single Boolean BCL2L11 node collapses all of these.

### Excluded references
- None. All three search-surfaced references used here were retrieved and judged usable; no supplied reference existed for this edge.

### Open questions for researcher judgment
- Whether to keep the long-range BCL2L11 -> CASP3 edge or to make the route explicit by adding BAX/BAK, cytochrome c/APAF1 and CASP9 nodes. The long-range edge is a defensible abstraction but it hides the point at which MCL1 and BCL2 actually exert their veto.
- The exact Boolean rule for CASP3. The evidence supports something like BIM active AND anti-apoptotic reserve absent, not BIM alone; the precise form is a modelling decision requiring researcher approval.
- Whether ALK-positive NSCLC cells show Bim-dependent caspase-3 activation on TKI treatment specifically. Not covered by the reviewed abstracts.

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "high", "supporting_pmids": ["12818176", "15356200", "23152053"], "excluded_pmids": [], "edge": ["BCL2L11", "stimulation", "CASP3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
