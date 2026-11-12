# Response to the reproducibility audit — topology round 4

Date: 2026-11-12. Orchestrator-authored. Audit outcome: **revision_required**, with
coverage declared partial (the auditor had Read/Grep/Glob only, no execution tool, so it
reproduced no hash and ran no script).

The auditor found **no divergence between decisions 19-25 and the applied topology** in
every clause it checked, and independently re-derived the 117-edge set, the 38-node set,
the sign distribution and the edge-count arithmetic by reading. All five blocking items
concerned the durable record, not the model content. Each is addressed below.

## B1 — exported artifact only in the volatile MCP cache

**Accepted and fixed.** Immutable repository copies with hashes now live at
`runs/orchestrator/topology-round4/state1/` (`server-artifacts.sha256`): the SIF, the
`curation_file` history companion, the lineage sidecar, the `source-import` record, the
`.neko.json` sidecar and `session_meta.json`. The repo copy of the SIF hashes to
`dc221133…`, identical to the server original. The artifact table in CURRENT_STATE now
lists all six with their hashes.

**Residual, declared:** this is an orchestrator capture following the precedent set for
`a04af94a`, **not** a `scripts/capture` handoff capture, because no handoff has been
exported — the `scripts/capture` recorders all require an `export.handoff.json`
manifest. There is therefore still **no `runs/index.json` entry for the topology
artifact**, and the index must not be hand-edited. This closes when the handoff is
exported after approval.

## B2 — mandated verification output never persisted

**Accepted and fixed.** `runs/orchestrator/topology-round4/verification.txt` now records
the exact command, both input paths, five relevant SHA256 values, the verbatim stdout
and the exit status:

```
intended 117 edges; actual 117 edges
missing 0; unexpected 0; sign-mismatched 0
RESULT: MATCH
## exit status: 0
```

The connectivity claim the auditor flagged as unreproduced (N1) is now also a saved
artifact: `runs/orchestrator/topology-round4/structure-check.txt`, produced by
`structure_check.py`, confirming 117 edges, 38 nodes, 82 stimulation / 35 inhibition,
0 bimodal, 0 undefined, and **1 weak component** with the full node list.

## B3 — CURRENT_STATE narrative contradicted its own registry

**Accepted and fixed.** The Active stage section now describes session `81cb64aa…`
state 1 (38 nodes, 117 edges) instead of the superseded `a04af94a…` state 11; the
Current artifacts section replaces "No specialist artifacts, no MCP sessions and no
handoffs exist" with the artifact table and the invocation-record path; the Next action
no longer instructs work that is already done. The append-only registry was correct
throughout and was not touched.

## B4 — decision numbers do not resolve against DECISIONS.md

**Accepted; this is an orchestrator defect.** `d19` and `d20` were refused on their
first recording attempt (an unescaped `|` in the cell text) and were re-recorded after
`d21`-`d23`, so for this block **row position does not equal decision number**:
d21-d23 occupy rows 19-21, d19-d20 occupy rows 22-23, and d24/d25 are rows 25/24.

Fixed additively, without mutating decision history:
`runs/orchestrator/decisions-2026-11-11b/INDEX.md` maps each `dNN` to its exact
recording timestamp and row position. DECISIONS.md has no ID column and its schema is
enforced by `state.py`, so an ID column cannot be added without a schema change; the
index resolves references by timestamp instead.

**Residual, declared:** the strings "decision 20" and "decision 22" are baked into the
provenance blocks of the two manual edges inside the exported model and into the
`edit_interactions` rationales. Those references follow the INDEX numbering and are
internally consistent across CHANGES.md, STAGE-SUMMARY.md, `build_sif.py` and the
in-model provenance; they resolve correctly via INDEX.md but not by counting rows.

## B5 — no specialist report; captured final output is a stub

**Accepted; the cause was my instruction.** I told the curator "do not write any report
file to disk; return everything as text", which overrode the project convention that
specialists write a guarded immutable `report.md`. The capture then fired before the
report was composed, leaving a one-line `final_report.md` stub.

The curator has been resumed and asked to write
`runs/network-curator/81cb64aa-9188-4aa3-b5ce-8257ac6c2209/report.md`, explicitly
recording that its own step-4 check was a hand comparison rather than script output,
that the script run and hashes are orchestrator-sourced, and that the captured
`final_report.md` is a truncated stub.

## Non-blocking items

| Item | Response |
|---|---|
| N1 connectivity unverified | Fixed; now a saved artifact (see B2) |
| N2 CHANGES.md edits are classed, not enumerated | Accepted. Reproduction is exact because `build_sif.py` defines retention by membership in `target-edges-v3.json`; per-edge justification remains in `disposition2.tsv`. Reconciling the 138 implied removals against that file is listed as an open check |
| N3 reproduction command overwrites the audited artifact | Accepted; a temp-path variant should be documented in CHANGES.md |
| N4 manifest coverage incomplete and paths inconsistent | Fixed. `evidence/reports/025c0396-…/MANIFEST.sha256` now covers all **140** reports with consistent relative paths and verifies clean (`sha256sum -c`: ALL MATCH). 67 files were not covered by the older manifests |
| N5 "83 reports" misleading | Fixed; STAGE-SUMMARY now reads "83 written in rounds 3-4, of 140 in the directory" |
| N6 only 2 of 83 footers validated by the auditor | Noted. All 83 were footer-validated by the orchestrator when written (`report-validation-*.tsv`); that is orchestrator-sourced, not independently reproduced |
| N7 curation companion not in the registry | Addressed in the CURRENT_STATE artifact table with its hash `c0a49e63…`. The registry row itself is append-only and unchanged |
| N8 evidence-bearing session 025c0396 has no registry row | Accepted, not fixed. It is an exploratory session that anchors the evidence corpus; `registry-add` requires status `active`, which would misrepresent it. Flagged for the researcher |
| N9 duplicated entries in tool_calls.json | Noted; a capture artifact, no duplicate execution |
| N10 decision-to-application check | No divergence found in the clauses checked |

## Open checks the auditor could not perform

Carried forward rather than closed: re-execution of `build_sif.py` to confirm
determinism against `94b78e0d…`; independent recomputation of the hash manifests;
footer validation of all 83 reports by a second party; and reconciliation of the 138
implied removals against `disposition2.tsv`. The orchestrator has run the verification,
structure and manifest checks itself, so those remain single-sourced.
