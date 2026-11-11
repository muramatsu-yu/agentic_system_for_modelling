## Edge: GAB1 -> PTPN11

**Verdict:** supported
**Interaction type:** activation
**Confidence:** medium

Review scope: candidate-node review (shortlist A, GAB1). Literal edge [GAB1, stimulation, PTPN11]. Context: human EML4-ALK V1 lung adenocarcinoma. This was a PMID-less candidate. One bounded search_articles call was made (GAB1[Title] AND SHP2/PTPN11 synonyms[Title]). No second search or related-article lookup was needed. Abstracts only.

### Evidence summary
Several primary studies in generic RTK contexts (c-Met, EGF, Flt3) show that tyrosine-phosphorylated GAB1 binds SHP2 through SHP2's SH2 domains, at the GAB1 Y627 region, and that this binding is needed for SHP2 activation and downstream Ras/MAPK signalling. A GAB1 mutant lacking its SHP2-binding motifs blocked the EGF-induced increase in SHP2 phosphatase activity, which is direct evidence for a positive sign. Direction (GAB1 binds and activates SHP2) and positive sign are robust in generic biology. No reviewed study tested GAB1–SHP2 coupling in ALK-fusion cells. In NPM-ALK lymphoma the SHP2 partner reported is GAB2.

### Supporting evidence
- PMID 10871282 (DOI: 10.1083/jcb.149.7.1419): MDCK cells and yeast two-hybrid, c-Met/HGF signalling. Phosphorylated Gab1 interacts with Shp2, PI3K, Shc and CRKL. The Gab1–Shp2 association, but not PI3K, CRKL or Shc binding, was essential for c-Met/Gab1-specific branching morphogenesis. A Shp2-binding-deficient Gab1 blocked HGF-induced MAPK activation. Direct binding plus functional necessity. Abstract only.
- PMID 12370245 (DOI: 10.1083/jcb.200205017): Human epidermal keratinocytes, regenerated human epidermis and Gab1-/- mouse epidermis, EGF signalling. EGF induced Gab1 phosphorylation and SHP-2 binding. Gab1 Y627F (SHP-2-binding-deficient) or dominant-negative SHP-2 reduced Ras/MAPK activity, which active Ras rescued. Places Gab1–SHP-2 upstream of Ras. Direct binding plus genetic epistasis. Abstract only.
- PMID 14974085 (DOI: 10.1002/humu.20005): Mammalian cell lines (COS, CHO and similar) expressing Noonan syndrome SHP2 mutants, EGF. Co-expression of Gab1-FF, which lacks SHP2-binding motifs, blocked the EGF-mediated increase in SHP2 phosphatase activity and sharply reduced ERK2 activation. Direct evidence that Gab1 binding activates SHP2. Abstract only.
- PMID 11027663 (DOI: 10.1006/bbrc.2000.3662): Flt3 ligand-responsive haematopoietic cells. Gab1 and Gab2 are tyrosine-phosphorylated after Flt3 ligand and associate with phosphorylated Shp-2, p85, Grb2 and Shc. Association only. Abstract only.
- PMID 35307375 (DOI: 10.1016/j.taap.2022.115988): Human KRAS-mutant NSCLC lines. A SHP2 inhibitor (hexachlorophene) suppressed formation of the SHP2/Grb2/Gab1/SOS1 complex. Indirect support that a GAB1–SHP2 complex exists in NSCLC cells. Not ALK. Abstract only.

### Conflicting or context-specific evidence
- No ALK-fusion study in the retrieved set shows GAB1–SHP2 coupling. In NPM-ALK cells the SHP2-containing complex includes GAB2 (the NPM-ALK/Shp2 study cited in the ALK__PTPN11 report). GAB1 versus GAB2 usage downstream of EML4-ALK is unresolved.
- The reverse regulatory effect (SHP2 acting on GAB1 phosphosites, such as PI3K-binding sites) has been reported, as in the LEOPARD-syndrome study excluded below. So the relationship has a feedback component that a single positive edge does not capture.

### Excluded references
- PMID 12769687 (DOI: 10.2174/1568009033481976): Review (background only). Describes Gab1 and SHP-2 as Ras regulators.
- PMID 16638574 (DOI: 10.1016/j.febslet.2006.03.088): Off-question (reverse direction). Shows that low-activity LEOPARD SHP-2 mutants promote Gab1/PI3K binding, meaning SHP-2 regulates Gab1 phosphosites.
- PMID 36628230 (DOI: none): Abstract insufficient. Describes a Gab1/SHP2/ERK1/2 axis in hilar cholangiocarcinoma cells regulating invadopodia and VEGF, without mechanistic detail on SHP2 activation by GAB1.

### Open questions for researcher judgment
- GAB1 -> PTPN11 is mechanistically sound in generic RTK biology. Whether EML4-ALK uses GAB1 (rather than GAB2 or GRB2-bound SHP2 directly) to activate SHP2 in lung adenocarcinoma cells cannot be resolved from the available abstracts.
- If GAB1 and PTPN11 are both added, the ALK -> GAB1 -> PTPN11 chain would rest on low-confidence ALK -> GAB1 evidence (see the ALK__GAB1 report).

```yaml
{"verdict": "supported", "interaction_type": "activation", "confidence": "medium", "supporting_pmids": ["10871282", "12370245", "14974085", "11027663", "35307375"], "excluded_pmids": ["12769687", "16638574", "36628230"], "edge": ["GAB1", "stimulation", "PTPN11"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
