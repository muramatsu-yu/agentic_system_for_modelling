## Edge: AKT1 -> CASP3

**Verdict:** contradicted
**Interaction type:** unclear
**Confidence:** high

Review scope: literal OmniPath edge [AKT1, stimulation, CASP3] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 2 unique references, and both were retrieved. No search_articles call was made because the linked references resolved direction. Access was abstract-level only; no full text was read.

### Evidence summary
Both linked references describe the reverse relationship. Caspases, including caspase-3, cleave AKT1 (at Asp-462 after cytokine withdrawal, and at consensus and non-consensus sites in vitro). Cleavage inactivates AKT and can produce a dominant-negative fragment, so the effect is CASP3 -| AKT1. Both abstracts describe AKT as an anti-apoptotic survival kinase that counters caspase-mediated apoptosis. Neither reports AKT1 activating caspase-3. The "stimulation" record seems to come from an enzyme-substrate (protease cleavage) relationship read in the wrong direction and with the wrong sign. Proposed sign for the model: none (remove edge). Directness: n.a. for the stated direction; the documented interaction is direct proteolysis of AKT1 by caspase-3 (reverse direction). AKT1's anti-apoptotic effect on caspase activation, if needed, is indirect (e.g., via BAD/BCL2 family nodes already in the network); the reviewed abstracts do not specify that route. Boolean role: n.a.

### Supporting evidence
- PMID 12124386 (DOI: 10.1074/jbc.M203805200): Mouse cytokine-dependent cell line, cytokine withdrawal; experimental (mutagenesis, cleavage mapping). Caspases degraded Akt during apoptosis, with Akt1 Asp-462 as the main cleavage site. The cleavage-resistant D462N mutant was more stable and improved survival, while the truncation mimicking the cleavage product lost kinase activity and acted as a dominant negative that promoted death. The abstract frames AKT as preventing caspase- and mitochondria-mediated apoptosis. Direct; reverse direction (CASP3/caspases -| AKT1); contradicts AKT1 -> CASP3 stimulation.
- PMID 17544405 (DOI: 10.1016/j.febslet.2007.05.033): Human Akt1 protein, in vitro caspase-3 cleavage; biochemical study. Caspase-3 cleaved Akt1 at a consensus site (DQDD456) and several non-consensus sites. Akt1 phosphorylation conferred site-specific resistance to cleavage (e.g., DAKE398 in the kinase domain), proposed as a way the anti-apoptotic role of Akt1 is protected. Direct; reverse direction (CASP3 -> AKT1 cleavage); no AKT1 activation of caspase-3.

### Conflicting or context-specific evidence
- No reviewed abstract supports AKT1 stimulating CASP3. Both describe AKT1 as anti-apoptotic, which conflicts with the database sign.
- Both studies are in non-NSCLC systems (mouse cytokine-dependent cells; in vitro human protein). The mechanism (caspase cleavage of AKT during apoptosis) is generic.

### Excluded references
- None. Both linked references were retrieved and used.

### Open questions for researcher judgment
- Whether the model needs an explicit AKT1 -| CASP3 (indirect, anti-apoptotic) edge or a CASP3 -| AKT1 (cleavage) edge. Neither is established as a model edge by this review, and each would need its own dedicated report before inclusion. If the apoptosis readout already receives AKT1 input through BAD/BCL2, an extra AKT1 -> CASP3 edge would double-count.

```yaml
{"verdict": "contradicted", "interaction_type": "unclear", "confidence": "high", "supporting_pmids": ["12124386", "17544405"], "excluded_pmids": [], "edge": ["AKT1", "stimulation", "CASP3"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
