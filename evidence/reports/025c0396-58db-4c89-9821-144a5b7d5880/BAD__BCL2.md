## Edge: BAD -> BCL2

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

### Evidence summary
This review covers a sample of 10 of the 19 linked references (curated-source-first sample), assessed at abstract level; no search was performed. Several experimental studies show that unphosphorylated BAD binds BCL2 (and BCL-XL) directly through its BH3 domain and neutralises their protective function, promoting death (8929531, 9305851, 9388232, 15694340, 11483855). Phosphorylation of BAD releases it from BCL2/BCL-XL and sends it to 14-3-3 (8929531, 10611223). The "bimodal" annotation is most plausibly explained by mutual sequestration: the anti-apoptotic proteins also sequester BAD (11583631, 11483855). That is the reverse functional direction and does not change the sign of BAD's effect on BCL2. Proposed sign for the model: inhibition. Directness: direct (BH3-mediated heterodimerisation that sequesters or neutralises BCL2). Context: generic. The studies used mouse haematopoietic cells, yeast two-hybrid and in vitro binding assays, and mammalian cell lines, not NSCLC.

### Supporting evidence
- PMID 8929531 (DOI: 10.1016/s0092-8674(00)81382-3): IL-3-dependent haematopoietic cells. Experimental study (phosphorylation-site mutants, subcellular fractionation). BAD heterodimerises with BCL-XL or BCL2 and neutralises their protective effect; only non-phosphorylated BAD heterodimerises at membranes, while phosphorylated BAD is bound by 14-3-3 in the cytosol. Direct. Sign: inhibition.
- PMID 9305851 (DOI: 10.1074/jbc.272.39.24101): Mammalian cells. Experimental study (deletion mapping, L151A BH3 mutant). The BAD BH3 domain is needed both for heterodimerisation and for pro-death activity, and the BCL2 BH3 domain contributes to the BCL2/BAD interaction. Direct. Sign: inhibition. The abstract focuses mainly on BCL-XL.
- PMID 9388232 (DOI: 10.1074/jbc.272.49.30866): Human BAD in mammalian cells and yeast two-hybrid, plus quantitative in vitro binding. Human BAD induces apoptosis and binds BCL2 and BCL-XL through its BH3 domain, including BCL2 mutants that no longer bind BAX/BAK. Direct binding plus pro-apoptotic activity. Sign: inhibition, inferred from the BH3-dependent death activity.
- PMID 15694340 (DOI: 10.1016/j.molcel.2004.12.030): Biosensor affinity measurements and mouse/human cells. BAD binds BCL2, BCL-XL and BCL-W tightly, A1 weakly and MCL1 not at all; BAD cooperates with NOXA to kill cells. Direct, selective binding. Sign: inhibition, through neutralisation of BCL2-like proteins.
- PMID 7834748 (DOI: 10.1016/0092-8674(95)90411-5): Yeast two-hybrid, lambda cloning and mammalian cells. BAD was identified as a BCL2- and BCL-XL-interacting protein that displaces BAX and promotes death. Direct binding to BCL2 is shown, but see the conflicting evidence below on functional reversal of BCL2 specifically.
- PMID 11483855 (DOI: 10.1023/a:1011319901057): Yeast two-hybrid, recombinant proteins and CHO cells. Underphosphorylated BAD binds all anti-apoptotic BCL2 proteins tested, including BCL2, and direct binding was confirmed with recombinant BAD. Co-expressed BCL2 blocked BAD-induced apoptosis. Direct binding is established; the functional readout runs in both directions (mutual antagonism).
- PMID 10611223 (DOI: 10.1128/MCB.20.2.453-461.2000): Mouse FL5.12 lymphoid and NIH 3T3 cells. Experimental study. PAK1 phosphorylation of BAD at Ser112/Ser136 sharply reduces BAD binding to BCL2 and BCL-XL. This indirectly supports that active, unphosphorylated BAD is the form that engages BCL2.

### Conflicting or context-specific evidence
- The original BAD-cloning study (7834748) reports that BAD binds BCL-XL more strongly than BCL2 in mammalian cells and reversed BCL-XL's death-repressor activity but not BCL2's. That makes the functional inhibition of BCL2 specifically weaker or context-dependent compared with BCL-XL. Later quantitative work (15694340) still reports tight BAD binding to BCL2.
- The anti-apoptotic proteins sequester BH3-only proteins, including BAD (11583631, excluded below because it describes the reverse direction). Physically the interaction is reciprocal, so any "activation" record in the database probably reflects a reverse-direction or binding-only annotation rather than BAD activating BCL2.
- No NSCLC- or ALK-specific data are in the sample.

### Excluded references
- PMID 11583631 (DOI: 10.1016/s1097-2765(01)00320-3): reverse functional direction. Shows that BCL2/BCL-XL sequester BH3-only molecules, BAD included, preventing BAX/BAK activation (BCL2 acting on BAD). Not evidence for the sign of BAD -> BCL2.
- PMID 9463381 (DOI: 10.1093/emboj/17.4.1029): binding only. Concerns BCL2 BH4-domain requirements; BH4 deletion does not stop BCL2 binding BAD. No data on BAD's functional effect on BCL2.
- PMID 17145710 (DOI: 10.1093/nar/gkl958): IntAct database description paper. Not primary evidence.

### Open questions for researcher judgment
- In the Boolean model, should BAD inhibit BCL2 as a node-level regulator, or should a combined anti-apoptotic readout be modelled? BAD mainly neutralises BCL-XL (BCL2L1), with weaker evidence for neutralising BCL2, so if BCL2L1 is not a model node, BCL2 is effectively standing in for both.
- Whether the BAD node represents unphosphorylated, active BAD. The inhibition sign assumes that it does.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["8929531", "9305851", "9388232", "15694340", "7834748", "11483855", "10611223"], "excluded_pmids": ["11583631", "9463381", "17145710"], "edge": ["BAD", "bimodal", "BCL2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
