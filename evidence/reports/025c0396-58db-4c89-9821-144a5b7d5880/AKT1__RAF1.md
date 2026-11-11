## Edge: AKT1 -> RAF1

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [AKT1, bimodal, RAF1] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 24 references to this edge. This review covers a sample of 10 of those 24 (curated sources first), as supplied by the orchestrator. All 10 were retrieved. No search_articles call was made because the linked references resolved direction and sign. Access was abstract-level only; no full text was read.

### Evidence summary
The primary experimental abstracts agree that AKT (PKB) binds RAF1 (C-RAF/Raf-1) and phosphorylates it on a conserved regulatory serine (Ser259). This phosphorylation inhibits Raf-1 kinase activity and downstream MEK-ERK signalling. No reviewed abstract reports that AKT activates RAF1. The "bimodal" OmniPath label seems to come from records that only co-mention AKT and Raf-MAPK outputs (e.g., PAK inhibition reducing both) or from binding-only interactome data, not from evidence of a positive regulation. The inhibitory crosstalk depends on context. In the reviewed abstracts it occurred in differentiated myotubes but not myoblasts, and only with strong, fast AKT activation (high-dose IGF-I) in MCF-7 breast cancer cells. Low-dose IGF-I and PMA did not trigger it. Proposed sign for the model: inhibition. Directness: direct (AKT phosphorylation of RAF1 Ser259; a PKA study independently shows that Ser259 phosphorylation is the main inhibitory mechanism of Raf-1).

### Supporting evidence
- PMID 10576742 (DOI: 10.1126/science.286.5445.1741): Human breast cancer cell line (MCF-7 per the related 12048182 study); experimental (co-association, in vivo phosphorylation, PI3K inhibitors, IGF/EGF stimulation). Akt bound Raf and phosphorylated a conserved serine in its regulatory domain in vivo. This inhibited the Raf-MEK-ERK pathway and switched the cellular response from cell-cycle arrest to proliferation. Direct; supports existence, direction (AKT -> RAF1) and negative sign. Abstract only.
- PMID 10576741 (DOI: 10.1126/science.286.5445.1738): Mouse skeletal muscle cells (myoblasts and differentiated myotubes); experimental (IGF-I, PI3K inhibition, transgenes). PI3K-Akt inhibited Raf-MEK-ERK in differentiated myotubes but not in myoblast precursors. The difference correlated with stage-specific Akt-Raf complex formation. Direct physical complex; negative sign; context-dependent (differentiation stage). Abstract only.
- PMID 12048182 (DOI: 10.1074/jbc.M111974200): Human MCF-7 breast cancer cells; experimental (IGF-I dose and time course, PMA). High-dose IGF-I activated Akt fast and strongly enough to suppress Raf kinase activity through Ser259 phosphorylation. Low-dose IGF-I (still mitogenic) and PMA did not trigger this crosstalk. Direct; negative sign; dependent on ligand type, dose and timing. Abstract only.
- PMID 11971957 (DOI: 10.1128/MCB.22.10.3237-3246.2002): Mouse/monkey cell lines (3T3, COS); experimental (phosphosite mapping, S259A mutants). Shows that phosphorylation of Raf-1 Ser259 (here by PKA) is the main inhibitory mechanism: S259 mutation increased basal Raf-1 activity and made it resistant to inhibition. Supports the mechanism by which AKT-mediated Ser259 phosphorylation is inhibitory. It does not test AKT itself. Abstract only.

### Conflicting or context-specific evidence
- Context dependence of occurrence, not of sign. The crosstalk was absent in myoblasts [10576741] and at low IGF-I doses [12048182]. In those settings AKT and RAF1 may act independently rather than in opposition. No reviewed abstract reports a positive AKT -> RAF1 effect.
- None of the supporting studies is in lung adenocarcinoma or ALK-fusion cells. Whether EML4-ALK-driven AKT activity is strong enough to suppress RAF1 via Ser259 in NSCLC cells is not addressed. In the model, KRAS->RAF1 (or BRAF->RAF1) activation and AKT1 -| RAF1 will compete in the RAF1 rule.
- AKT acts on RAF1 (C-RAF) Ser259. Whether AKT similarly restrains BRAF (B-Raf) is not covered by these abstracts.

### Excluded references
- PMID 16854453 (DOI: 10.1016/j.advenzreg.2006.01.004): Review (McCubrey et al.) of Raf/MEK/ERK and PI3K/PTEN/AKT in transformation and drug resistance. Mentions that activated Akt can phosphorylate and inactivate Raf-1 in some cells. Background only, consistent with the inhibitory sign; not used as primary evidence.
- PMID 22798428 (DOI: 10.1158/1541-7786.MCR-12-0082): Mesothelioma; PAK inhibition attenuated both AKT and Raf-MAPK signalling. Does not test AKT -> RAF1; co-mention only (a possible source of the spurious positive record).
- PMID 10618391 (DOI: 10.1073/pnas.97.1.179): Mass-spectrometry identification of Vav-2 as an EGFR/PDGFR substrate. Off-topic.
- PMID 16189514 (DOI: 10.1038/nature04209): High-throughput yeast two-hybrid human interactome map (CCSB-HI1). Binding only at most; no direction or sign.
- PMID 19197339 (DOI: 10.1038/embor.2009.4): PEBP4 scaffolds the RAF1-MEK interaction in human myoblasts. Does not address AKT regulation of RAF1. Off-topic.
- PMID 11997508 (DOI: 10.1128/MCB.22.11.3717-3728.2002): cAMP-induced Raf-1 phosphorylation (S43, S233, S259) in NIH 3T3 cells. About cAMP/PKA, not AKT. Off-topic for this edge.

### Open questions for researcher judgment
- If the RAF1 Boolean rule combines activating inputs (e.g., KRAS, BRAF) with AKT1 inhibition, a rule such as "KRAS AND NOT AKT1" would make AKT a dominant suppressor of RAF1. That may be too strong given the dose and context dependence in [12048182] and [10576741]. The researcher should choose the logical form.
- The remaining 14 OmniPath-linked references were not reviewed (bounded sample).
- No ALK-fusion or NSCLC-specific evidence for AKT-mediated RAF1 Ser259 phosphorylation was found within the bounded retrieval.

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["10576742", "10576741", "12048182", "11971957"], "excluded_pmids": ["16854453", "22798428", "10618391", "16189514", "19197339", "11997508"], "edge": ["AKT1", "bimodal", "RAF1"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
