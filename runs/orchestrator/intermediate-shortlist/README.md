# Intermediate-node shortlist — selection record

Date: 2026-11-10. Orchestrator-authored. Requested by the researcher after decision 11
(max_len=1 base). Candidates would be added as researcher-named extra seeds; no node is
added until the researcher chooses. Literature reviews are candidate reports under
`evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/candidates/` (the exploratory
max_len=1 build, where none of these nodes is present).

## Selection basis

Start: intermediates the max_len=2 build (session 21c26abe-…) used, ranked by edges to
seeds (SRC 36, PTPN11 30, PTK2 30, GSK3B 28, IRS1 25, PIK3R1 25, PRKCA 24, MAPK14 24,
SHC1 23, …). Kept only those on a modelled route (ALK→RAS/MAPK, ALK→PI3K/AKT, AKT→
apoptosis/cell cycle, NEK axis) whose loss would remove a mechanism the specification
names. Added GAB1 on biological grounds although OmniPath did not pull it in.

| Candidate | Route | Reviewer batch |
|---|---|---|
| SHC1 | ALK → SHC1 → GRB2/SOS1 → RAS | A |
| PTPN11 (SHP2) | ALK → SHP2 → SOS1/RAS | A |
| GAB1 | ALK → GAB1 → SHP2 / PI3K (scaffold) | A |
| PIK3R1 (p85α) | ALK → p85 → PIK3CA → AKT | A |
| FOXO3 | AKT ⊣ FOXO3 → BIM, p27 | B |
| GSK3B | AKT ⊣ GSK3B ⊣ MCL1, cyclin D1, MYC | B |
| NEK6 | NEK9 → NEK6 → Eg5 (parallel to NEK7) | B |

## Considered and not shortlisted (orchestrator judgement; researcher may override)

- SRC, PTK2, PRKCA, MAPK14: high connectivity but not on a route the specification
  models; mainly bypass-resistance or generic signalling.
- IRS1: ALK–IRS1 links are NPM-ALK / wild-type-ALK context and overlap the flagged
  W3 edge (A9).
- TP53: frequent co-mutation in ALK+ NSCLC, but tumour-suppressor biology is outside the
  current scope table.
- CDK1, PLK1: mitotic activators of NEK9; relevant only if the NEK axis is engaged,
  which A3 proposes is not the case for V1.
