## Edge: RAF1 -> BRAF

**Verdict:** insufficient evidence
**Interaction type:** binding
**Confidence:** medium

Review scope: literal OmniPath edge [RAF1, undefined, BRAF] in NeKo session 025c0396-58db-4c89-9821-144a5b7d5880. OmniPath links 17 references to this edge. This review covers a sample of 10 of those 17 (curated sources first), as supplied by the orchestrator. All 10 were retrieved. The linked references did not resolve a RAF1 -> BRAF causal direction, so one bounded search_articles call was made (CRAF/Raf-1 AND BRAF AND transactivation/heterodimer AND activation AND asymmetric/allosteric/kinase-dead; 13 hits, all retrieved as metadata). Access was abstract-level only.

### Evidence summary
The linked and searched abstracts firmly establish that RAF1 (C-RAF) and BRAF form a physical, RAS-inducible, 14-3-3-dependent heterodimer, and that the BRAF/CRAF heterodimer is highly active. Where an abstract resolves functional direction inside the heterodimer, it is consistently BRAF acting as the allosteric or transphosphorylating activator of CRAF (the reverse of this edge). That includes wild-type BRAF and kinase-impaired or kinase-dead BRAF, including a class 3 BRAF variant common in lung adenocarcinoma. No reviewed abstract shows that RAF1 activates (or inhibits) BRAF catalytic activity. So the OmniPath record appears to reflect symmetric heterodimer binding plus the reverse-direction BRAF -> CRAF transactivation, not a demonstrated RAF1 -> BRAF regulation. Proposed sign for the model: none (remove edge); represent the heterodimer through the supported BRAF -> RAF1 edge. Directness: not established (binding only in this direction).

### Supporting evidence
These references support the verdict (binding / reverse direction), not a RAF1 -> BRAF regulatory edge.
- PMID 11325826 (DOI: none): Human cell line; experimental (co-immunoprecipitation, deletion mutants). Active Ras induced cRaf-BRaf heterodimerization through cRaf Ser621/14-3-3. Shows binding only; no direction of activation.
- PMID 16364920 (DOI: 10.1016/j.molcel.2005.10.022): Human cells; experimental. Wild-type and mutant B-RAF activated C-RAF through 14-3-3-mediated hetero-oligomerization and C-RAF transphosphorylation. Reverse direction (BRAF -> RAF1). Abstract only.
- PMID 15035987 (DOI: 10.1016/s0092-8674(04)00215-6): Mouse NIH3T3 cells, Xenopus oocytes, structural; experimental. Kinase-impaired B-RAF mutants signalled by activating endogenous C-RAF. Reverse direction. Abstract only.
- PMID 20141835 (DOI: 10.1016/j.cell.2009.12.040): Melanoma models and mice; experimental. Kinase-dead or drug-inhibited BRAF drove RAS-dependent BRAF-CRAF binding and CRAF activation. Reverse direction. Abstract only.
- PMID 22510884 (DOI: 10.1038/emboj.2012.100): Human colorectal cell lines; experimental. Paradoxical activation of Raf-1 by kinase-inactivated B-Raf needed the B-Raf dimer interface. Reverse direction. Abstract only.
- PMID 31929109 (DOI: 10.1074/jbc.RA119.011536): Human cell lines, biochemistry and molecular dynamics; experimental plus computational. The kinase-dead class 3 variant BRAF D594G (class 3 mutations are frequent in lung adenocarcinoma) dimerised more readily and acted as an allosteric activator of wild-type CRAF. B/CRAF heterodimers were the most thermodynamically stable RAF dimers. Reverse direction (BRAF activates CRAF). Abstract only. [Search result]
- PMID 29992710 (DOI: 10.1002/cbic.201800359): Recombinant full-length human BRAF (HEK293-derived), in vitro kinetics; experimental. The BRAF/CRAF heterodimer was the most active form compared with the respective homodimers. Heterodimer activity only; the abstract does not attribute it to CRAF activating BRAF. Abstract only. [Search result]
- PMID 24090449 (DOI: 10.1021/sb400090s): HEK293 cells, optogenetic CRY2 dimerisation; experimental. Light-induced heterodimerisation of C-RAF with kinase-dead B-RAF showed B-RAF enhancing C-RAF activity (B-RAF as scaffold/activator for C-RAF). Reverse direction. Abstract only. [Search result]

### Conflicting or context-specific evidence
- In principle, RAF dimer transactivation could run in both directions, and a heterodimer may let either protomer act as activator. However, none of the reviewed abstracts demonstrates CRAF acting as the activator of BRAF. The direction that is shown is BRAF -> CRAF [16364920; 15035987; 20141835; 22510884; 31929109; 24090449].
- The heterodimer is the most active RAF species [29992710; 31929109], but this concerns dimer output to MEK, not regulation of BRAF by RAF1.

### Excluded references
- PMID 1971006 (DOI: 10.1111/j.1471-4159.1990.tb04883.x): Creatine and GABA synthesis in rat striatum. Off-topic; probably a mis-linked database citation.
- PMID 16093354 (DOI: 10.1091/mbc.e05-02-0090): Identifies Raf-1 S471 and the homologous B-Raf S578 as phosphosites needed for each kinase's own activity. About homologous regulatory sites, not RAF1 regulation of BRAF. Off-topic for direction.
- PMID 16803888 (DOI: 10.1074/jbc.M605273200): Rheb decreases B-Raf/C-Raf heterodimerization and the activity of both. Correlative; no direction between RAF1 and BRAF.
- PMID 20130576 (DOI: 10.1038/nature08833): RAF inhibitors activate wild-type RAF isoforms through dimerization. The abstract does not resolve direction within the dimer.
- PMID 22169110 (DOI: 10.1016/j.ccr.2011.11.004): Paradoxical BRAF and CRAF activation by ABL inhibitors in CML. The abstract does not resolve direction within the dimer.
- PMID 25155755 (DOI: 10.1016/j.ccr.2014.07.007): BRAF-MEK1 complex structure. Does not involve RAF1 regulating BRAF.
- PMID 42925506 (DOI: 10.1016/j.celrep.2026.118165): Cryo-EM of a 14-3-3-bound BRAF/CRAF heterodimer; activity intermediate between homodimers; asymmetric contact of BRAF NtA with CRAF. The abstract does not establish that CRAF regulates BRAF. [Search result]
- PMID 42182431 (DOI: 10.64898/2026.05.11.724350): Preprint version of 42925506. Duplicate; same limitation. [Search result]
- PMID 42720827 (DOI: 10.1007/s10555-026-10378-3): Review (Langerhans cell histiocytosis). States that kinase-dead BRAF transactivates CRAF. Review; background only. [Search result]
- PMID 38388830 (DOI: 10.1038/s41594-024-01233-6): Drosophila CNK-HYP-KSR-MEK scaffold and RAF activation. Off-topic (KSR). [Search result]
- PMID 29433126 (DOI: 10.1038/nature25478): MEK-KSR1 allosterically activates BRAF. Off-topic (KSR, not RAF1). [Search result]
- PMID 27820802 (DOI: 10.1038/nchembio.2231): NS1 monobody blocks RAS dimerization and CRAF-BRAF heterodimerization. Binding only; no direction. [Search result]
- PMID 27571413 (DOI: 10.1021/acschembio.6b00529): Linked vemurafenib inhibitors lock BRAF V600E dimers in an inactive state. Mentions non-directional drug-induced transactivation of a wild-type RAF subunit (BRAF or CRAF); does not test RAF1 -> BRAF. [Search result]
- PMID 26885666 (DOI: 10.7554/eLife.11999): Registered replication protocol for 20141835. No new data. [Search result]
- PMID 26344764 (DOI: 10.1016/j.celrep.2015.08.014): Thermodynamic model of inhibitor effects on kinase dimers. Computational; no direction. [Search result]

### Open questions for researcher judgment
- Keeping both BRAF -> RAF1 and RAF1 -> BRAF would create a two-node positive feedback loop. In an asynchronous Boolean model this can lock both RAFs ON after transient input, independent of RAS. The literature reviewed does not support that self-sustaining loop.
- If a "RAF dimer" abstraction is preferred, a single RAF node or an explicit heterodimer readout could replace the two reciprocal edges. This is a topology decision for the researcher.
- The remaining 7 OmniPath-linked references were not reviewed (bounded sample). A CRAF -> BRAF transactivation report could exist outside this sample and the single search.

```yaml
{"verdict": "insufficient evidence", "interaction_type": "binding", "confidence": "medium", "supporting_pmids": ["11325826", "16364920", "15035987", "20141835", "22510884", "31929109", "29992710", "24090449"], "excluded_pmids": ["1971006", "16093354", "16803888", "20130576", "22169110", "25155755", "42925506", "42182431", "42720827", "38388830", "29433126", "27820802", "27571413", "26885666", "26344764"], "edge": ["RAF1", "undefined", "BRAF"], "neko_session_id": "025c0396-58db-4c89-9821-144a5b7d5880"}
```
