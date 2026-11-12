# CHANGES.md — round-4 edited derivative SIF

Manual-input record required by CLAUDE.md and decision 25. Orchestrator-authored,
2026-11-12. Nothing in this directory is an approved model; the import it feeds is a
candidate pending validate-stage review and researcher approval.

## Base

| Field | Value |
|---|---|
| Base artifact | `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/a04af94a-5f64-4857-913d-6d4ca69d2626/Network.sif` |
| Orchestrator capture (byte-identical) | `runs/orchestrator/edge-curation/candidate-a04af94a/Network.sif` |
| Base SHA256 | `df9222cab994b1e877ca9608365e9f3acbd91705503d75b4bb2e84228ac01afc` |
| Base content | 252 edges, 37 nodes, NeKo session a04af94a-5f64-4857-913d-6d4ca69d2626 state 11 |
| Parent manifest for import | `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/a04af94a-5f64-4857-913d-6d4ca69d2626/Network.sif.lineage.json` |
| derived_from for import | `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/a04af94a-5f64-4857-913d-6d4ca69d2626/Network.sif` |

## Output

| Field | Value |
|---|---|
| Output path | `runs/orchestrator/topology-round4/eml4alk-v1-round4.sif` |
| Output SHA256 | `94b78e0d424dbeeae7a6a8ab01ddbd5107d62a47922db997b4def8c77d35edb4` |
| Output content | 116 edges, 38 nodes |

## Ordered exact edits

Applied by `build_sif.py` in this order. Every retained edge keeps its original
`# Reference PMID:` and `# NeKo provenance:` comment block verbatim, so database
references and recorded curation edits survive the import (confirmed by the 2026-10-28
import probe, session 3cb89b43, where 652 edges retained `origin: resource`).

1. **Remove 138 edges** from the base. Per-edge action, reason class and evidence path
   are in `runs/orchestrator/db-edge-audit/disposition2.tsv` and, for the round-4
   additions, decision 24. Breakdown:
   - 26 reviewed-not-supported (decision 22)
   - 18 unreferenced flagged edges (decision 22)
   - 75 mechanistic-shortcut duplicates (decision 22)
   - 1 researcher drop, BCL2 to MYC (decision 22)
   - 4 caspase-3 execution-phase back-edges: CASP3 to AKT1, BAD, BCL2, MCL1 (decision 24)
   - 2 contradicted: CASP3 to BCL2L11, MYC to BCL2 (decision 24)
   - 1 unreferenced duplicate: MAP2K1 to SOS1 (decision 24)
   - 9 rule-inert amplifying/attenuating edges (decision 24)
   - 2 PTEN edges, with the PTEN node (decision 24)
2. **Add 2 manual non-gene edges** with new provenance blocks:
   - `EML4_V3_MT_association -> NEK9` (stimulation). Evidence
     `evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/candidates/EML4_V3_MT_association__NEK9.md`
     (supported, high). Supporting PMIDs 39682703, 38458397, 25740311, 32184261, 34661367, 35656694.
   - `NEK7 -> MT_stabilization` (stimulation). Evidence
     `evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/candidates/NEK7__MT_stabilization.md`
     (context-dependent, medium; the stabilisation claim is abstract-level). Supporting
     PMIDs 32184261, 39682703, 29899413.
3. **Deliberately NOT in this file**, applied afterwards with NeKo `edit_interactions`
   so they keep their evidence records:
   - 3 sign flips, left here at their original `stimulation`: MAPK3 to MAP2K1,
     RPS6KB1 to PIK3CA, MAPK1 to CDKN1B (all to `inhibition`, literature-derived).
   - 1 manual-literature edge between existing nodes: `EML4 -> NEK9` (stimulation),
     evidence `candidates/EML4__NEK9.md`.

## Authorization

Decisions 19-25 in DECISIONS.md, researcher-approved. Decision 25 explicitly extends
the decision-12 edited-SIF authorization from manual non-gene nodes to the bulk
removals of this round, and requires edge-by-edge verification after import.

## Reproduction

```
cd runs/orchestrator/topology-round4
python3 -I build_sif.py ../edge-curation/candidate-a04af94a/Network.sif \
    ../rule-design/target-edges-v3.json eml4alk-v1-round4.sif
```

Verification after import:

```
python3 -I runs/orchestrator/topology-round4/verify_topology.py \
    runs/orchestrator/rule-design/target-edges-v3.json <exported SIF>
```
