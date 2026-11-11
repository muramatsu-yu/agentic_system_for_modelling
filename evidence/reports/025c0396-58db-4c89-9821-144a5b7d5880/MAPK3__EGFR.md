## Edge: MAPK3 -> EGFR

**Verdict:** supported
**Interaction type:** inhibition
**Confidence:** medium

Review scope: literal OmniPath edge [MAPK3, bimodal, EGFR] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 15 references to this edge. This review covers a sample of 10 of those 15 (curated sources first), as supplied by the orchestrator. All 10 were retrieved. The linked references establish direct ERK phosphorylation of EGFR Thr669, and one linked study (27531070) states the negative-feedback sign. Primary functional evidence for EGFR itself came from the single search_articles call made for the sibling edge MAPK1 -> EGFR (EGFR AND Thr669 AND ERK/MAPK; 7 hits). Those results are reused here. No further search was issued for this edge. Access was abstract-level only.

### Evidence summary
ERK1 (MAPK3) and ERK2 directly phosphorylate EGFR at juxtamembrane Thr669 with near-identical substrate specificity; they are the two EGF-stimulated EGFR Thr669 kinases purified from human carcinoma cells. In growth-factor signalling (EGF, heregulin, FGF), ERK-dependent Thr669 phosphorylation is negative feedback. It suppresses EGFR tyrosine phosphorylation in the asymmetric dimer, lowers dimerization and downstream signalling, and desensitises the receptor. The same ERK-mediated mechanism at the conserved ErbB2 Thr677 dampens ErbB2/ErbB3 signalling. The "bimodal" label is most likely explained by context-specific findings: a TNF-alpha setting where ERK/p38-modified EGFR supported survival, and an older mutant study where Thr669/Ser671 removal changed internalisation without blocking signalling. p38 can also phosphorylate Thr669. In canonical growth-factor/oncogenic signalling in epithelial cancer cells the dominant sign is inhibition. Proposed sign for the model: inhibition. Directness: direct (ERK phosphorylation of EGFR Thr669; ERK1 and ERK2 not distinguished functionally).

### Supporting evidence
- PMID 1651322 (DOI: none): Human KB tumour cells; biochemical purification. Two growth-factor-stimulated kinases phosphorylate EGFR Thr669 (MAP2 kinase and the ERT kinase). Direct phosphorylation; no functional sign. Abstract only.
- PMID 1939237 (DOI: none): Human epidermoid carcinoma cells; biochemical. Identifies these EGF-stimulated EGFR Thr669 kinases as ERK1 and ERK2, with very similar substrate specificity. Direct; establishes ERK1 (MAPK3) as an EGFR Thr669 kinase. Abstract only.
- PMID 27531070 (DOI: 10.1038/srep31502): Human breast cancer cells (BT-474, MDA-MB-453), HEK293; experimental (trametinib, SCH772984, ErbB2 T677A). The abstract states as established background that ERK-mediated EGFR Thr669 phosphorylation negatively regulates the asymmetric EGFR homodimer. It shows experimentally that ERK-mediated phosphorylation of the conserved ErbB2 Thr677 gives feedback inhibition of ErbB2/ErbB3. Negative sign; the EGFR statement is background in this abstract. Abstract only.
- PMID 23822636 (DOI: 10.1111/cas.12225): Human MDA-MB-468 breast cancer cells and HEK293 lines; experimental (EGF, heregulin, U0126, T669A). ERK-dependent Thr669 phosphorylation was needed for ligand-induced downregulation of constitutive EGFR tyrosine phosphorylation in EGFR homodimers and EGFR-ErbB3 heterodimers. Direct; negative. Abstract only. [Search result, shared with MAPK1 -> EGFR]
- PMID 36184515 (DOI: 10.1248/bpb.b22-00489): Human A431 and MDA-MB-468 cells; experimental (9,10-phenanthrenequinone). MEK/ERK-mediated Thr669 phosphorylation inhibited constitutive EGFR tyrosine phosphorylation. Direct; negative; non-physiological stimulus. Abstract only. [Search result, shared]
- PMID 33096081 (DOI: 10.1016/j.bpj.2020.10.008): Live-cell imaging of EGFR dimerization; experimental. Thr669 phosphorylation negatively regulated EGFR dimerization and downstream signals. Negative sign of the modification; kinase not named in the abstract. Abstract only. [Search result, shared]
- PMID 38598298 (DOI: 10.1091/mbc.E24-01-0040): Lens epithelial cells; experimental (FGF, TGF-beta). FGF desensitised EGFR through Thr669 phosphorylation by ERK and p38. Negative; non-cancer context. Abstract only. [Search result, shared]
- PMID 19687304 (DOI: 10.1128/MCB.00375-09): Human HeLa cells, TNF-alpha; experimental. TAK1-ERK mediated TNF-induced Thr669 phosphorylation, and the modified EGFR was needed to prevent apoptosis (with the p38-mediated Ser1046/1047 arm). Context-specific; the sign in this non-canonical setting is not negative. Abstract only. [Search result, shared]
- PMID 2115882 (DOI: none): Mouse B82 cells, EGFR T669A/S671A mutant; experimental. Removing the sites left autophosphorylation and EGF-stimulated transcription normal, but impaired 85-kDa substrate phosphorylation and ligand-induced internalisation. Context-specific; no net negative effect on signalling shown; kinase not identified. Abstract only.
- PMID 7688742 (DOI: none): Human A431 and Wilms tumour preparations; biochemical. An EGFR-associated 40-kDa MAPK-family Thr669 kinase not recognised by ERK1- or ERK2-selective antibodies. Suggests a non-ERK1/2 Thr669 kinase also exists. Abstract only. [Search result, shared]

### Conflicting or context-specific evidence
- Sign: inhibitory in growth-factor contexts [23822636; 36184515; 33096081; 38598298; 27531070]; pro-survival in TNF-alpha non-canonical signalling [19687304]; mutation of the sites changed trafficking but not overall transcriptional signalling [2115882]. The feedback seems to dampen rather than abolish EGFR signalling.
- Kinase identity: ERK1 and ERK2 are interchangeable on this substrate [1939237]. p38 [38598298; 19687304] and a distinct EGFR-associated MAPK-family kinase [7688742] can also target Thr669. The functional studies use MEK/ERK inhibitors that do not resolve MAPK3 versus MAPK1.
- No study is in ALK-fusion NSCLC. Relevance to EGFR bypass signalling under ALK TKI is plausible but untested in these abstracts.

### Excluded references
- PMID 16785992 (DOI: 10.1038/sj.onc.1209737): Cisplatin-induced p38 MAPK phosphorylation of EGFR Thr669 drives internalisation in MDA-MB-468 cells. About p38, not ERK1/MAPK3; off-topic for this edge (notes that Thr669 is shared with p38).
- PMID 34086370 (DOI: 10.15252/embj.2020107182): FGFR recycling induces EGFR Thr693 phosphorylation that primes FGFR- and EGF-mediated outputs in breast cancer cells. The abstract does not attribute Thr693 phosphorylation to ERK1; not usable for MAPK3 -> EGFR.
- PMID 2543683 (DOI: none): EGF-stimulated threonine kinase activity controls Thr669 phosphorylation. Kinase not identified; no functional sign.
- PMID 15302935 (DOI: 10.1073/pnas.0404720101): HeLa nuclear phosphoproteome. High-throughput; off-topic.
- PMID 15901825 (DOI: 10.1074/mcp.M500070-MCP200): EGFR phosphosite mapping by MS. No kinase assignment or function.
- PMID 1651323 (DOI: none): ERT kinase phosphorylates c-Myc and c-Jun; consensus motif. Not about the effect on EGFR.
- PMID 40507823 (DOI: 10.3390/ijms26115011): Dihydrocapsaicin reduced EGFR Thr669 phosphorylation. Correlative pharmacology. [Search result, shared]

### Open questions for researcher judgment
- Including ERK -| EGFR closes a negative feedback loop that may cause oscillation in asynchronous Boolean dynamics. The researcher should decide whether to include it, and on which ERK node(s).
- If MAPK1 and MAPK3 stay as separate nodes, adding an identical inhibitory edge from each is consistent with the evidence, which does not separate isoforms.
- The remaining 5 OmniPath-linked references were not reviewed (bounded sample).

```yaml
{"verdict": "supported", "interaction_type": "inhibition", "confidence": "medium", "supporting_pmids": ["1651322", "1939237", "27531070", "23822636", "36184515", "33096081", "38598298", "19687304", "2115882", "7688742"], "excluded_pmids": ["16785992", "34086370", "2543683", "15302935", "15901825", "1651323", "40507823"], "edge": ["MAPK3", "bimodal", "EGFR"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
