## Edge: CASP3 -> AKT1

**Verdict:** context-dependent
**Interaction type:** inhibition
**Confidence:** high

Review scope: literal database edge [CASP3, inhibition, AKT1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. Three linked references were supplied and all three were retrieved. No search_articles call was made because the linked references resolved existence, direction and sign. Access was abstract-level only; no full text was read.

### Evidence summary
Caspase-3 cleaves AKT1 and the cleavage inactivates the kinase, so the molecular event and the database sign are both real. Every reviewed study observes it in cells that are already committed to, or actively executing, apoptosis: cytokine withdrawal [12124386], Fas/anoikis-type death cited therein, in-vitro proteolysis of purified Akt1 [17544405], and p53-dependent, integrin-triggered death [10579725]. The cleavage is described by the authors themselves as a mechanism that shuts off the survival signal "to allow apoptosis to occur" — that is, downstream of commitment, not a tonic input that sets AKT activity in a growing cell. Nothing in the reviewed material shows basal caspase-3 activity setting AKT1 status in a viable, oncogene-driven cell. Proposed sign for the model: none (remove edge). Directness: direct (caspase-3 proteolysis of AKT1 at Asp-462/DQDD456 and additional non-consensus sites). Boolean role: execution-phase-only. Acts in a viable cell: no.

### Supporting evidence
- PMID 12124386 (DOI: 10.1074/jbc.M203805200): Mouse cytokine-dependent haematopoietic cell line; cytokine withdrawal; experimental (mutagenesis, cleavage-site mapping). Caspases degraded Akt during apoptosis with Akt1 Asp-462 as the primary site; the D462N cleavage-resistant mutant was more stable and enhanced survival, while the truncation mimicking the cleavage product lost kinase activity and acted as a dominant negative promoting death. Direct; the context is apoptosis already initiated by factor withdrawal.
- PMID 17544405 (DOI: 10.1016/j.febslet.2007.05.033): Human Akt1 protein, in vitro; biochemical study. Caspase-3 cleaved Akt1 at the consensus site DQDD(456) and at several non-consensus sites; phosphorylation of Akt1 conferred site-specific resistance to cleavage. Direct, but a cell-free system with recombinant active caspase-3, so it carries no information about phase in an intact cell.
- PMID 10579725 (DOI: 10.1083/jcb.147.5.1063): Human carcinoma cell lines (colorectal/breast lineage), alpha6beta4 integrin clustering, wild-type versus mutant p53; experimental. In p53 wild-type cells, integrin clustering reduced AKT/PKB protein levels; the caspase-3 inhibitor Z-DEVD-FMK blocked that reduction and restored integrin-driven AKT activation, and recombinant caspase-3 cleaved AKT in vitro. Direct. This is the closest any reviewed source comes to caspase-3 acting as a regulatory input rather than an execution-phase event, but the cells in question were being driven into apoptosis by the same stimulus, so it still is not evidence of tonic regulation in a surviving cell.

### Conflicting or context-specific evidence
- No reviewed source contradicts the existence or the sign of the interaction; the disagreement is entirely about phase. In [10579725] caspase-3 activity limited AKT activation in cells responding to an integrin stimulus, which reads as regulation; in [12124386] the same cleavage is explicitly described as a commitment-enforcing step after the apoptotic decision.
- None of the three studies is in lung adenocarcinoma or in an ALK-driven cell. The mechanism is generic protease–substrate chemistry, so it transfers, but the quantitative question — whether the low basal caspase-3 activity of a surviving NSCLC cell cleaves enough AKT1 to matter — is not addressed by any of them.
- Modelling consequence specific to this network: in a Boolean model with no protein resynthesis, a single transient CASP3 pulse latches AKT1 permanently OFF, which converts a reversible, execution-phase proteolysis into an irreversible upstream switch. That behaviour is an artefact of the Boolean abstraction, not a literature claim.

### Excluded references
- None. All three linked references were retrieved and used.

### Open questions for researcher judgment
- Whether to drop the edge entirely or to retain it gated on an explicit apoptotic-commitment condition. The literature supports the second option only if the model gains a commitment variable; with the current node set, a plain CASP3 -| AKT1 edge will mis-fire at baseline.
- Whether any basal caspase-3 activity in a viable ALK-positive NSCLC cell is sufficient to lower AKT1 activity. No reviewed abstract measures this, and it cannot be resolved from the material available here.
- Whether the model instead needs the opposite arm (AKT1 restraining caspase activation through BAD/BCL2/MCL1). That is a separate claim and would need its own report.

```yaml
{"verdict": "context-dependent", "interaction_type": "inhibition", "confidence": "high", "supporting_pmids": ["12124386", "17544405", "10579725"], "excluded_pmids": [], "edge": ["CASP3", "inhibition", "AKT1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
