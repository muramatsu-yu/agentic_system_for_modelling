## Edge: RAF1 -> BCL2

**Verdict:** insufficient evidence
**Interaction type:** binding
**Confidence:** medium

### Evidence summary
All 5 linked references were reviewed at abstract level; no search was performed. The record mainly reflects a physical RAF1-BCL2 association, framed largely in the reverse direction: BCL2 recruits or targets Raf-1 to mitochondria (8929532), and BCL2 domain mutants that lose function also lose Raf-1 binding (8910675). Functionally, active Raf-1 improves BCL2-mediated apoptosis resistance and kinase-dead Raf-1 abolishes it (8929532). The proposed mechanism is Raf-1 phosphorylating BAD and displacing it from BCL2 (15849194), so the effect on BCL2 runs through BAD. In liver cancer cells, reduced Raf-1-BCL2 association coincided with increased BCL2 expression (12488548), a correlation that points the other way for BCL2 levels. No reference shows Raf-1 modifying BCL2 itself. Proposed sign for the model: none (remove edge), because the functional effect is mediated by BAD and already represented by RAF1 -| BAD -| BCL2. If the researcher keeps it, activation would be the sign consistent with the functional data. Directness: no direct RAF1 -> BCL2 regulation shown; the effect is indirect via BAD phosphorylation and displacement, and the binding is BCL2-directed docking.

### Supporting evidence
- PMID 8929532 (DOI: 10.1016/s0092-8674(00)81383-5): Cultured mammalian cells. Experimental study (GFP-Raf-1 localisation, targeted active and kinase-dead Raf-1). BCL2 targets Raf-1 to mitochondria (reverse direction). Untargeted active Raf-1 improved BCL2-mediated resistance to apoptosis and kinase-inactive Raf-1 abolished BCL2's protection; mitochondrial Raf-1 led to BAD phosphorylation. Functional cooperation (positive), mechanism via BAD.
- PMID 15849194 (DOI: 10.1074/jbc.M413374200): Mammalian cell lines. Experimental study. Pak1-activated Raf-1 binds BCL2 at mitochondria, phosphorylates BAD Ser112, and Raf-1-BCL2 complex formation coincides with loss of BCL2-BAD binding. Indirect: frees BCL2 by displacing BAD. No direct modification of BCL2 reported.
- PMID 8910675 (DOI: none): Review of the authors' own structure-function data. BCL2 mutants lacking BH1, BH2 or BH4 lose anti-apoptotic function and fail to bind Raf-1 and BAG-1, which cooperate with BCL2 to suppress death. Binding plus cooperation; no causal direction from Raf-1 to BCL2.
- PMID 12488548 (DOI: 10.1124/mol.63.1.159): Human liver cancer cell lines HepG2 and Huh7. Experimental study (farnesyltransferase inhibitor FTI-277, dominant-negative Ras). Ras inhibition increased BCL2 expression and reduced Raf-1-BCL2 association. Correlative; no Raf-1-specific perturbation. If anything it points to an opposite (negative) association with BCL2 levels, which counts as context-specific evidence.

### Conflicting or context-specific evidence
- Direction: the main mechanistic paper (8929532) describes BCL2 acting on Raf-1 (mitochondrial targeting), the reverse of the database direction.
- Sign: functional cooperation is positive (8929532), whereas the FTI/dominant-negative Ras data (12488548) correlate lower Ras/Raf-1-BCL2 association with higher BCL2 expression. The two readouts differ (BCL2 function versus BCL2 abundance).
- The positive functional effect depends on BAD phosphorylation (8929532, 15849194). In a Boolean model with RAF1 -| BAD and BAD -| BCL2, a direct RAF1 -> BCL2 edge would double-count the same mechanism.

### Excluded references
- PMID 9194558 (DOI: 10.1038/42867): short review of BCL2 as an ion channel and adaptor protein. The abstract does not address Raf-1 specifically, so it is insufficient.

### Open questions for researcher judgment
- Whether to drop RAF1 -> BCL2 as redundant with RAF1 -| BAD -| BCL2, or keep it as a positive shortcut. Removal is recommended because the evidence is binding-plus-BAD-mediated.
- Whether the BCL2 node represents BCL2 abundance or anti-apoptotic activity. The Raf-1 functional data concern activity, while the FTI data concern abundance.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["8929532", "15849194", "8910675", "12488548"], "excluded_pmids": ["9194558"], "edge": ["RAF1", "undefined", "BCL2"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
