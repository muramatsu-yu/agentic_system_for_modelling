# Data dictionary

Node set of the active topology: NeKo session `81cb64aa-9188-4aa3-b5ce-8257ac6c2209`,
network `2874b546-5701-494c-b398-1213866608fd`, state 1 (38 nodes, 117 edges).
Source SIF `runs/orchestrator/topology-round4/state1/Network.sif`
(sha256 `dc221133910444cd03046fc51478d64089fe766b2f0f2fae3e6ce5f4c46148c0`).
Identifiers are HGNC gene symbols except where marked non-gene. Gene nodes denote the
activity of the gene product in this cell context, not mRNA or protein abundance.
Created 2026-11-12 in response to scientific review finding F1.

**Three node meanings are UNRESOLVED and require researcher decisions** before rules or
readouts are written over them: `MT_stabilization`, `NEK9` and `HSP90AA1`.

| Name | Type | Biological meaning | Unit | Source | Version | Notes |
|---|---|---|---|---|---|---|
| `AKT1` | gene | Activity of AKT1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 2, out-degree 8 |
| `ALK` | gene | ALK kinase-domain catalytic activity of the EML4-ALK V1 fusion. NOT wild-type ALK receptor biology (A9) | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 3 |
| `BAD` | gene | Activity of BAD in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 7, out-degree 2 |
| `BCL2` | gene | Activity of BCL2 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 5, out-degree 3 |
| `BCL2L11` | gene | Activity of BCL2L11 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 6, out-degree 3 |
| `BRAF` | gene | Activity of BRAF in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 6, out-degree 3 |
| `CASP3` | gene | Activity of CASP3 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | terminal leaf; in-degree 3, out-degree 0 |
| `CCND1` | gene | Activity of CCND1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | terminal leaf; in-degree 5, out-degree 0 |
| `CDKN1B` | gene | Activity of CDKN1B in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 5, out-degree 1 |
| `EGF` | gene (ligand input) | EGF stimulation | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | input (no regulators); in-degree 0, out-degree 1 |
| `EGFR` | gene | Activity of EGFR in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 4, out-degree 7 |
| `EML4` | gene | EML4 moiety of the fusion: trimerisation/oligomerisation and the truncated TAPE domain. Target of HSP90 dependence | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 2 |
| `EML4_V3_MT_association` | non-gene input | **V3-type** microtubule association of the fusion (trimerisation domain plus basic region). Structural property of the breakpoint, constant per variant. OFF in V1 | dimensionless Boolean (0/1) | manual (decision 20) | NeKo state 1 | input (no regulators); in-degree 0, out-degree 1 |
| `ERBB2` | gene | Activity of ERBB2 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 3, out-degree 6 |
| `ERBB3` | gene | Activity of ERBB3 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 3, out-degree 4 |
| `GRB2` | gene | Activity of GRB2 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 4, out-degree 2 |
| `HRAS` | gene | Activity of HRAS in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 3 |
| `HSP90AA1` | gene | **UNRESOLVED (scientific review F1).** Modelled as chaperone availability for clients. All functional evidence comes from pan-HSP90 inhibitors, so assigning it to the HSP90AA1 gene is a modelling convention, not a literature finding. Researcher decision required | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 5 |
| `JAK2` | gene | Activity of JAK2 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 3, out-degree 5 |
| `KIF11` | gene | Eg5 kinesin. Terminal leaf (d23); see scientific review F5 on the bypassed Eg5 step | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | terminal leaf; in-degree 1, out-degree 0 |
| `KRAS` | gene | Activity of KRAS in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 3 |
| `MAP2K1` | gene | Activity of MAP2K1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 4, out-degree 2 |
| `MAPK1` | gene | Activity of MAPK1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 13 |
| `MAPK3` | gene | Activity of MAPK3 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 13 |
| `MCL1` | gene | Activity of MCL1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 4, out-degree 1 |
| `MTOR` | gene | Activity of MTOR in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 2 |
| `MT_stabilization` | non-gene state | **UNRESOLVED (scientific review F1).** Either acetylated-tubulin/nocodazole-resistant microtubule stabilisation, or a proxy for elongated mesenchymal morphology. Only the latter is firmly NEK7-dependent in full-text-verified work. Researcher decision required | dimensionless Boolean (0/1) | manual (decision 20) | NeKo state 1 | terminal leaf; in-degree 1, out-degree 0 |
| `MYC` | gene | Activity of MYC in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 6, out-degree 4 |
| `NEK7` | gene | NEK7 kinase activity downstream of NEK9 | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 2 |
| `NEK9` | gene | **UNRESOLVED (scientific review F1).** Either NEK9 recruited to interphase microtubules (evidence confidence high) or NEK9 catalytically active (medium). Researcher decision required | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 2, out-degree 1 |
| `NRAS` | gene | Activity of NRAS in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 1, out-degree 3 |
| `NRG1` | gene (ligand input) | Heregulin/NRG1 stimulation | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | input (no regulators); in-degree 0, out-degree 2 |
| `PIK3CA` | gene | Activity of PIK3CA in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 7, out-degree 1 |
| `PLCG1` | gene | Activity of PLCG1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | terminal leaf; in-degree 6, out-degree 0 |
| `RAF1` | gene | Activity of RAF1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 9, out-degree 2 |
| `RPS6KB1` | gene | Activity of RPS6KB1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 3, out-degree 3 |
| `SOS1` | gene | Activity of SOS1 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 3, out-degree 3 |
| `STAT3` | gene | Activity of STAT3 in the modelled cell context | dimensionless Boolean (0/1) | OmniPath via NeKo | NeKo state 1 | in-degree 5, out-degree 3 |

Provenance of the edges between these nodes is recorded per edge in the SIF
(`# NeKo provenance:` blocks) and per decision in `runs/orchestrator/db-edge-audit/disposition2.tsv`.
`PTEN` and `Condensate_assembly` were present in earlier candidates and are deliberately
absent here (decisions 24 and 19 respectively).
