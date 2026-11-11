# Exploratory topology comparisons — summary (decision 10)

Date: 2026-10-28. Orchestrator-authored. Every session below is **exploratory**: never
a candidate, never promoted, never exported as a handoff. Fixed settings in all builds:
OmniPath, only_signed=False, consensus=True, 37 MODEL_SPEC seeds. Metrics from
`compare_sif.py` (read-only) over each session's SIF export.

## Construction-setting comparison

| Build | Session | Nodes | Edges | Intermed. | Edges w/o seed end | Undef+bimodal | Median / max in-degree | ALK→MAPK1 paths ≤4 |
|---|---|---|---|---|---|---|---|---|
| max_len=2, one_shortest, discovered_paths (candidate 02) | 21c26abe-b315-45e0-b6ad-7c1c1018bfe6 | 118 | 2193 | 81 | 849 | 590+128 | 16.5 / 50 | 2933 |
| max_len=2, one_shortest, **reuse none** | 95b6cd66-545b-45c7-889e-346ae6910e9f | 141 | 2579 | 104 | 1071 | 682+139 | 16 / 56 | 3247 |
| **max_len=1**, one_shortest, discovered_paths | 025c0396-58db-4c89-9821-144a5b7d5880 | 37 | 326 | 0 | 0 | 73+22 | 9 / 17 | 212 |
| reuse none, first attempt (lost, see below) | ae722f24-8866-49b8-8fc3-22b7512e208c | — | — | — | — | — | — | — |

All builds: one component, all 37 seeds present, EML4 and KIF11 have no outputs, no
EML4→NEK edge, only HSP90 link is ALK→HSP90AA1 (undefined). max_len=1 is exactly the
seed-induced subgraph of the max_len=2 build (326 edges). `reuse_policy='none'` is
larger, not smaller. `all_shortest`, `all_bounded` and `induced_subgraph` were not run:
by definition they keep at least as many paths/edges, so they cannot reduce density.

**Conclusion:** max_len=1 is the minimum the construction settings can reach. The
remaining density (median 9 regulators per node) is intrinsic to OmniPath among these
hubs. Any further reduction is a biological curation choice.

## Manual-node feasibility

| Test | Session | Result |
|---|---|---|
| `add_nodes` (candidate 02) | 21c26abe-… | refused: "rejected by the resource database" |
| SIF import, 6-edge fixture | 13a92616-a13e-44ac-b57b-52e4ec2f8c48 | accepted; names kept; BNET export OK, no renaming |
| Edited-derivative import: max_len=1 SIF + 4 placeholder lines, with parent_manifest + derived_from | 3cb89b43-c808-4a8c-9bac-2918a5a026bd | accepted, 39 nodes / 330 edges; source-import record has `relationship: edited-derivative`, parent manifest and derived_from with SHA256s; database edges keep origin=resource, OmniPath references; appended edges are `origin: import`, `references: "SIF file"` |

## Infrastructure findings

1. **NeKo sessions live only as long as one dispatch.** The stdio server process exits
   when the subagent ends; `list_sessions` is empty in every new dispatch. Continuing
   work requires re-import of an exported SIF with lineage (verified above).
2. **Parallel curator dispatches share one server process.** When one finished, the
   client closed it and killed another's in-flight `create_network` (session ae722f24…).
   Run NeKo dispatches sequentially.
3. **BNET export enumerates bimodal edges.** With 22 bimodal edges it wrote one BNET per
   sign combination (2^22 possible); aborted after the 1800 s MCP idle timeout, leaving
   101,351 BNET variants (+ sidecars), 202,708 files, 28 GB in
   `~/.cache/mcp-biomodelling/artifacts/NeKo/3cb89b43-c808-4a8c-9bac-2918a5a026bd/.neko-bnet-uz2mkrwo/`.
   Server process has exited; file count stable. Not deleted (needs researcher approval).
4. **BNET export silently drops undefined edges from rules** (e.g. ALK→GRB2,
   ALK→HSP90AA1 absent from GRB2/HSP90AA1 rules). So no BNET/handoff can be exported
   from an uncurated network without either losing the H1/H2 entry edges or enumerating.
5. Stop-hook invocation recording races the handback; manual re-recording works
   (payloads and transcript hashes in this directory).

## Governance conflict for researcher

CLAUDE.md requires manual-literature edges to be applied with `edit_interactions`
between existing nodes, "never by hand-editing SIF". `add_nodes` refuses the manual
nodes and a SIF line is the only way to create them, so decision 8 cannot be executed
without either an exception to that rule or an upstream NeKo capability.
