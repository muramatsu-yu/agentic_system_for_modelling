## Edge: AKT1 -> PTEN

**Verdict:** insufficient evidence
**Interaction type:** unclear
**Confidence:** medium

Review scope: literal OmniPath edge [AKT1, inhibition, PTEN] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 11 unique references to this edge. This review covers the sample of 10 supplied by the orchestrator (curated sources first). All 10 were retrieved. No search_articles call was made: the linked set already showed the relevant mechanisms and that the dominant documented direction is the reverse (PTEN -| AKT1). Access was abstract-level only; no full text was read.

### Evidence summary
Most of the sample documents the canonical reverse direction: PTEN dephosphorylates PIP3, antagonises PI3K, and lowers AKT phosphorylation and signalling (PTEN -| AKT1). Only one abstract tests an AKT effect on PTEN [12077256]. In Jurkat T cells, constitutively active PKB increased PTEN C-terminal serine phosphorylation (S380/S385) and slowed PTEN degradation. Treatments that lowered D3-phosphoinositides had the opposite effect. The authors frame this as homeostatic feedback that stabilises PTEN, i.e., a positive effect of AKT on PTEN abundance. Separately, phosphorylation of the PTEN tail (S380/T382/T383) both stabilises PTEN and restrains its activity [10866658]. CK2-mediated tail phosphorylation inhibits PTEN activity toward PIP3 [12297295]. Neither of these identifies AKT as the kinase. So the net sign of any AKT -> PTEN effect is unresolved: abundance goes up, specific activity may go down, and no abstract measures net PTEN lipid-phosphatase output after AKT activation. Inhibition is not established. Proposed sign for the model: none (remove edge). Directness: unresolved. The only AKT -> PTEN observation [12077256] does not show that PKB phosphorylates PTEN directly; the C-tail sites are documented CK2 targets. Boolean role: n.a.

### Supporting evidence
- PMID 12077256 (DOI: 10.4049/jimmunol.169.1.286): Human Jurkat T cells (PTEN-null, PTEN re-expressed) and primary human T cells; experimental. Reintroduced PTEN was strongly phosphorylated on Ser380/Ser385. Lowering D3-phosphoinositides reduced this phosphorylation and sped PTEN degradation, whereas co-expressing constitutively active PKB increased phosphorylation and slowed degradation. Feedback stabilisation of PTEN; positive effect on abundance; contradicts a simple inhibition sign. Directness not shown.
- PMID 10866658 (DOI: 10.1128/MCB.20.14.5010-5018.2000): Human tumour cell lines; experimental (tail deletion and phospho-site mutants). The PTEN C-terminal tail is needed for stability but also restrains PTEN function. Tail-dependent regulation depends on phosphorylation of S380, T382 and T383. Mechanistic context: tail phosphorylation has opposite effects on abundance and activity. The kinase is not identified as AKT.
- PMID 12297295 (DOI: 10.1016/s0014-5793(02)03274-x): Human tumour cells and fibroblasts; experimental (mass spectrometry, in vitro CK2 phosphorylation). PTEN is phosphorylated in vivo at Ser370/Ser385 (and Thr366), CK2 phosphorylates these sites, and phosphorylation inhibits PTEN activity toward PIP3. CK2 inhibition reduced Akt activation only in PTEN+/+ cells. Shows inhibitory tail phosphorylation by CK2, not AKT.
- PMID 20605778 (DOI: 10.1074/jbc.M110.117093): Human A549 lung adenocarcinoma and prostate cancer cells; experimental (siRNA, inhibitors, PTEN re-expression). PTEN, with PHLPP, PP2A and calcineurin, was needed for rapid depletion of nuclear phosphorylated Akt. PTEN -| AKT (reverse direction).
- PMID 10790335 (DOI: 10.1006/dbio.2000.9680): Drosophila mosaic genetics; experimental. dPTEN loss phenotypes were suppressed by mutations in Dakt1, placing PTEN upstream of Akt. PTEN -| AKT (reverse direction).
- PMID 20596030 (DOI: 10.1038/leu.2010.145): Human imatinib-resistant eosinophilic/CML leukaemia cells; experimental. Epigenetic PTEN silencing sustained AKT/ERK/STAT5 activation, and forced PTEN expression suppressed these pathways. PTEN -| AKT (reverse direction).

### Conflicting or context-specific evidence
- The only direct test of AKT -> PTEN [12077256] points to PTEN stabilisation (positive on abundance), the opposite of the database sign on that measure. Tail phosphorylation that stabilises PTEN can also reduce its activity [10866658, 12297295]. The net functional sign depends on which effect dominates, and no reviewed abstract measured that.
- The AKT -> PTEN observation is in T cells, not epithelial cancer cells. The reverse-direction evidence includes human lung adenocarcinoma A549 cells [20605778].
- In the model, AKT1 -| PTEN together with PTEN -| AKT1 (via PIP3) would form a mutual-inhibition (positive, bistable) loop. That could create artificial memory of AKT1 activation after ALK TKI, without evidence to support it.

### Excluded references
- PMID 10592173 (DOI: 10.1093/nar/28.1.27): KEGG database description. Not primary evidence.
- PMID 11035045 (DOI: 10.1074/jbc.M009134200): CK2 phosphorylates the PTEN C-terminus, which protects PTEN from proteasomal degradation. Concerns CK2, not AKT; mechanistic background only.
- PMID 15987703 (DOI: 10.1093/hmg/ddi225): LKB1 binds and phosphorylates PTEN. Concerns LKB1, not AKT; off-topic.
- PMID 19903340 (DOI: 10.1186/1476-4598-8-98): Prostate cancer; nuclear PTEN inhibits BMI1, and BMI1 reduces PTEN's ability to inhibit AKT. Does not test AKT -> PTEN; off-topic.

### Open questions for researcher judgment
- Whether to remove the edge and keep only the canonical PTEN -| AKT1 (or PTEN -| PIP3/PI3K-output) regulation. The reviewed abstracts do not support an inhibitory AKT1 -> PTEN edge, and the one direct observation points to stabilisation.
- One OmniPath-linked reference was outside the sample and was not reviewed.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "unclear", "confidence": "medium", "supporting_pmids": ["12077256", "10866658", "12297295", "20605778", "10790335", "20596030"], "excluded_pmids": ["10592173", "11035045", "15987703", "19903340"], "edge": ["AKT1", "inhibition", "PTEN"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
