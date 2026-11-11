# Intermediate-node shortlist — review summary for researcher decision

Date: 2026-11-10. Orchestrator-authored synthesis. Evidence: 19 immutable candidate
reports under `evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/candidates/`
(all pass `validate_footer`; hashes in `reports.sha256`). Access level: PubMed
abstracts (one partial full-text keyword search of PMID 27811184). Classifications are
**proposals**; the researcher decides. Selection basis: `README.md`.

## Structural context (max_len=1 base, session 025c0396-…)

- ALK's only entry to RAS is `ALK → GRB2`, which is **undefined**; BNET export drops
  undefined edges, so ALK reaches neither RAS/MAPK nor PI3K in an exported model unless
  ALK→GRB2 is signed or a signed adaptor route is added.
- No `ALK → PIK3CA` edge; PIK3CA is reached only via GRB2/SOS1/RAS. OmniPath has no
  ALK–PIK3R1 edge either (also absent at max_len=2).
- Already direct in the base: `AKT1 ⊣ BCL2L11`, `AKT1 → MCL1`, `MAPK1/3 ⊣ BCL2L11`,
  `AKT1 → CDKN1B` (bimodal), `AKT1 → MYC` (bimodal); `AKT1 → CCND1` absent.
- Adding a seed at max_len=1 imports **all** its direct OmniPath edges to other seeds,
  not only the reviewed ones (counts below, from the max_len=2 build).

## Candidates

| Node | Route | Reviewer proposal | Edges added / sign-ambiguous | Key evidence (supporting PMIDs) | Lost if omitted |
|---|---|---|---|---|---|
| PTPN11 (SHP2) | ALK → SHP2 → SOS1/RAS | **recommended** | 30 / 7 (incl. signed ALK→PTPN11) | H3122 V1 phospho-loss on crizotinib, knockdown sensitises (27811184); SHP099+alectinib synergy in H3122/H2228 (37339995); resistance node (29505033) | Signed ALK→RAS entry; SHP2-inhibitor combinations; RTK-bypass convergence |
| SHC1 | ALK → SHC1 → GRB2/SOS1 → RAS | optional (recommended if TKI resistance in scope) | 23 / 2 (incl. signed ALK→SHC1) | Co-purifies with V1 in H3122, released by crizotinib (27811184); resistance PDX (39310759) | Parallel signed adaptor; largely redundant with GRB2 *if* ALK→GRB2 is signed |
| GAB1 | ALK → GAB1 → SHP2 | optional | 17 / 4 to seeds (+7 to other candidates); **no ALK edge in OmniPath** — ALK dependence would need a manual-literature edge (corrected after the 2.5.2 build) | ALK→GAB1 low confidence (27811184 partial); GAB1→SHP2 generic | One SHP2 adaptor route; MET-bypass integrator |
| PIK3R1 (p85α) | ALK → p85 → PIK3CA | optional | 25 / 2; **no ALK edge in OmniPath** | NPM-ALK only (15680399, 16135792, 14968112, 17086210); EML4-ALK→PI3K/AKT pathway-level (26019170); V1 interactome may list PIK3R2 instead (unverified) | Little; would not connect ALK to PI3K in OmniPath |
| FOXO3 | AKT ⊣ FOXO3 → BIM, p27 | **recommended** | 12 / 9 | AKT⊣FOXO3 (10102273, 11154281); FOXO3→BIM (11050388); FOXO3→p27 (11094066); ALK-NSCLC only indirect (35459209) | Transcriptional AKT→BIM/p27 mechanism; direct AKT1⊣BCL2L11 already exists, so mainly mechanism, not new logic. In V1, BIM induction on TKI is attributed to ERK loss (context PMIDs) |
| GSK3B | AKT ⊣ GSK3B ⊣ MCL1, CCND1, MYC | **recommended, leaning required** | 28 / 19 (incl. undefined ALK→GSK3B) | GSK3B⊣MCL1 (16543145, 17387146; NSCLC TKI via FBW7 28522751); ⊣MYC (15150404, 11018017); ⊣CCND1 (11124803); ALCL ALK→AKT⊣GSK3B→MCL1 (22179823) | AKT-dependent protein-stability brake on three seeds; adds the missing AKT→CCND1 link. Costly: many ambiguous edges |
| NEK6 | NEK9 → NEK6 → Eg5 | optional, probably omit | 7 / 3 | Mitotic NEK9→NEK6→Eg5 (12840024, 12101123, 19001501); no EML4-ALK evidence | Nothing logical; duplicates NEK7 (already seed); V1 not microtubule-associated (A3) |

## Orchestrator observations (not decisions)

1. The most consequential structural question is not which adaptor to add but whether
   ALK reaches RAS at all after export. Either sign `ALK → GRB2` (literature review,
   PMIDs exist: SIGNOR 20554525 etc.) or add PTPN11 and/or SHC1, whose ALK edges are
   already signed `stimulation` in OmniPath.
2. Reviewer B found that every reviewed "bimodal" OmniPath edge has one clear sign in
   the literature (AKT1⊣FOXO3, FOXO3→BIM, FOXO3→p27, AKT1⊣GSK3B, GSK3B⊣CCND1,
   GSK3B⊣MYC, NEK6⊣EML4). This suggests bimodal labels are often resolvable.
3. OmniPath reference PMID 10671551 supplied for GSK3B→MYC is an unrelated
   *H. pylori* paper — database provenance errors exist.

## Re-check under backend 2.5.2 / nekomata 1.10.3 (2026-11-11)

Exploratory session `77ef5582-f22b-410e-96d7-e6947e96615e` (server log: NeKo 2.5.2): 37 seeds
+ 7 candidates, max_len=1, same fixed policies. Comparison: `backend_check.py`, output
`backend_check_2.5.2.json`.

- All 44 genes resolved (`analyze_gene_set` missing: none); 44 nodes, 481 edges, one component.
- The 37-seed subgraph is **identical** (edges and signs) to the 2.5.1 base (session 025c0396-…).
- Per-candidate edge and sign-ambiguity counts are unchanged from the table above.
- Literature reports are PubMed-only and backend-independent. **No report needs regeneration.**
- Not measured before: unreferenced (`references: null`) candidate edges — PTPN11 6, SHC1 5,
  GAB1 6, PIK3R1 8 (incl. PIK3R1→CCND1, PIK3R1→MYC), FOXO3/GSK3B/NEK6 0. The 37-seed base
  itself has 74 unreferenced edges of 326.
- 13 candidate–candidate edges exist (e.g. GAB1↔PTPN11 bimodal, SHC1→PIK3R1, GAB1→PIK3R1,
  SHC1⊣FOXO3), so choosing several adaptors together adds wiring among them.
- 2.5.2 now fails BNET export with "Generated multiple BNET models" while bimodal edges
  remain, instead of writing 2^n files.

## Critical ambiguous edges — targeted sign review (2026-11-11)

Reports (all pass `validate_footer`; hashes in `critical-edges.sha256`), PubMed abstracts only.
Signs below are **review findings, not applied**: applying them is curation
(`edit_interactions set_effect` with evidence, under explicit authorization).

| Edge (DB label) | Finding | Category | Context of evidence |
|---|---|---|---|
| ALK → GRB2 (undefined) | stimulation, high | resolved after search | linked ref 20554525 is NPM-ALK only; ALK-fusion granules concentrating GRB2/SOS1 (33848463, 39488530), variant not named |
| PIK3CA → AKT1 (bimodal) | activation, medium | resolved from linked refs (16787925, 19117013, 21041639) | generic class I PI3K; p110β implicated in ALK+ NSCLC (excluded, off-isoform); 34130229 is V3 disease context only |
| AKT1 → CDKN1B (bimodal) | inhibition, high | resolved from linked refs (12042314, 12244301-3; 16 of 41 sampled) | generic; T157/T198 cytoplasmic retention. Report's prose list of unsampled refs has a clerical error (footer unaffected) |
| AKT1 → MYC (bimodal) | activation (indirect, via GSK3B), medium | resolved after search (both linked refs off-topic) | generic |
| ALK → GSK3B (undefined, candidate) | inhibition, indirect via PI3K/AKT, medium | resolved from linked ref 22179823 | NPM-ALK only; a direct edge would duplicate ALK→…→AKT1⊣GSK3B |

Earlier-reviewed core edges, by category (from `supporting_pmids` vs linked refs):
mainly linked — AKT1⊣FOXO3, GSK3B⊣MCL1, GSK3B⊣MYC, GSK3B⊣CCND1, NEK6⊣EML4, GAB1→PTPN11;
mainly search — AKT1⊣GSK3B, ALK→SHC1, ALK→PTPN11, SHC1→SOS1, PTPN11→KRAS.
Still uncertain: none of the critical edges; PIK3R1 isoform choice and ALK→PIK3R1 remain
context-dependent/low.

### Updated structural interpretation

- With ALK→GRB2 = stimulation and PIK3CA→AKT1 = activation, the **37-seed base alone** gives ALK
  signed routes ALK→GRB2→SOS1→RAS→RAF/BRAF→MEK→ERK and ALK→GRB2→SOS1→RAS→PIK3CA→AKT1. No
  adaptor is structurally required for connectivity any more.
- Direct base edges already carry the net logic FOXO3 and GSK3B would add for p27 (AKT1⊣CDKN1B),
  BIM (AKT1⊣BCL2L11), MYC (AKT1→MYC) and MCL1 (AKT1→MCL1, unreferenced). GSK3B would add only
  AKT→CCND1 control (absent in base) and a referenced mechanism for MCL1.
- ALK→GRB2 caveat: fusion condensates sequester GRB2/SOS1 and dampen other RTKs, which recover on
  ALK-TKI. Relevant to the EGF/HRG scenarios (H4), not to adaptor choice.

### Revised proposed classification (researcher decides)

| Node | Before | Now | Reason |
|---|---|---|---|
| PTPN11 | recommended | recommended (pharmacology) | not needed for connectivity; needed only to represent SHP2 inhibition / RTK-bypass convergence |
| SHC1 | optional | optional | redundant parallel adaptor once ALK→GRB2 is signed |
| GSK3B | recommended, leaning required | optional-to-recommended | adds AKT→CCND1 and a referenced MCL1 brake; costs 19 sign-ambiguous edges |
| FOXO3 | recommended | optional | AKT1⊣BCL2L11 and AKT1⊣CDKN1B already capture its net sign |
| PIK3R1, GAB1, NEK6 | optional | optional / omit | unchanged |
