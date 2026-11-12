# Applying the approved edit set: server constraints and route options

Date: 2026-11-11. Orchestrator-authored, from a **read-only** network-curator
reconnaissance dispatch (no session created, no mutating call made). Backend
mcp-biomodelling-servers 2.5.2 / nekomata 1.10.3. Nothing has been applied.

## Facts established

1. **No live NeKo session exists.** `list_sessions` returns zero. Candidate
   `a04af94a-5f64-4857-913d-6d4ca69d2626` is resolvable only as files on disk;
   `status` and `list_network_history` on it both return `Unknown NeKo session`.
   Any further work must begin with `create_network(sif_file=...)`, producing a **new
   session ID and a fresh state lineage from 0**. State 11 is unreachable as a server
   state; its history survives only as the 3.68 MB JSON companion.
   The artifact SIF sha256 is
   `df9222cab994b1e877ca9608365e9f3acbd91705503d75b4bb2e84228ac01afc`, and the
   orchestrator's captured copy at
   `runs/orchestrator/edge-curation/candidate-a04af94a/Network.sif` is byte-identical
   (verified 2026-11-11).
2. **`remove_interaction` has no batch form.** Parameters are `node_A`, `node_B`,
   `session_id` only. 120 removals require 120 separate calls, each creating a history
   state. `remove_bimodal_interactions` / `remove_undefined_interactions` are
   predicate-driven, not list-driven, and so cannot express an arbitrary 120-edge set.
3. **`edit_interactions` cannot remove.** Operations are `add` and `set_effect` only,
   maximum 20 records per call, atomic per batch, and `expected_state_id` must be
   re-read between batches.
4. **SIF import is a mode of `create_network`** (`sif_file`, `parent_manifest`,
   `derived_from`). The server itself records `relationship: "edited-derivative"`.
   Non-gene node names are confirmed to import correctly and to survive BNET export,
   but arrive with `database_name: null` and `references: "SIF file"`.
5. **Sessions do not survive a dispatch**, so a long edit sequence cannot be split
   across dispatches without re-importing and restarting the lineage. An interrupted
   removal sequence leaves a half-curated topology with no rollback once the session
   dies.

## Route options

| Route | Calls | Provenance | Risk |
|---|---|---|---|
| **A. Per-edge** — import the candidate SIF byte-identically, then 120 `remove_interaction` calls plus `edit_interactions` batches for the 3 flips and 1 add | ~122 | Best: every removal and edit gets its own NeKo history state; flips and the manual edge keep `edit_interactions` evidence records (rationale, summary, PMIDs) | Highest: must complete in one dispatch, no rollback if interrupted, ~121 history states may hit the retention cap |
| **B. Derivative SIF** — build the 133-edge target SIF offline with CHANGES.md and import it in one call | 1 | Weakest: no per-edge NeKo history, no per-edge evidence records; conflicts with the CLAUDE.md rule that manual edges are applied with `edit_interactions`, never by hand-editing SIF | Lowest mechanically, but the provenance loss is a governance cost |
| **C. Hybrid** — import a documented derivative SIF carrying the 120 removals and the two non-gene nodes, then apply the 3 sign flips and `EML4 -> NEK9` with `edit_interactions` so they keep their evidence records | 2-3 | Removals lose per-edge NeKo rationale (but are fully recorded in `disposition2.tsv` with reason class and evidence path); every *literature-derived* and *manual-literature* edit keeps its NeKo evidence record | Low |

**Orchestrator recommendation: C.** It keeps the project rule where it matters — the
edits that assert biology (3 sign flips, 1 manual edge) go through `edit_interactions`
with their PMIDs — while the bulk removals, which are deletions rather than claims, ride
in one atomic reproducible import whose justification is already recorded per edge.
Route C also solves the ordering constraint by construction: the removals and the two
manual nodes arrive together, so the NEK axis is never transiently disconnected.

Route C still requires an explicit researcher decision, because decision 12 authorised
the edited-SIF route only for the manual non-gene nodes, not for bulk removals.

## Not yet done

No session created, no edit applied, no export. The edit list is prepared at
`runs/orchestrator/db-edge-audit/curation-edits-round2.json` (1 add, 3 set_effect,
120 remove).
