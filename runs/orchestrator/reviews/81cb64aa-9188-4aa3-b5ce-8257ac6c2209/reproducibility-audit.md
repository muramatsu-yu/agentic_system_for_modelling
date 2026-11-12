# Independent reproducibility audit — topology stage, EML4-ALK V1

Orchestrator transcription of the `reproducibility-auditor` subagent's returned report
(that agent has Read/Grep/Glob only and cannot write files). Verbatim in substance;
finding IDs, evidence paths, coverage statement and the recommendation are reproduced
exactly.

Session audited: `81cb64aa-9188-4aa3-b5ce-8257ac6c2209`, network
`2874b546-5701-494c-b398-1213866608fd`, state 1. Date: 2026-11-12.

## Recommendation: revision_required (conditional — coverage was partial)

## Declared tool limitation

The auditor had Read, Grep and Glob only, with no execution tool. It therefore
recomputed **no SHA256**, executed neither `build_sif.py` nor `verify_topology.py` nor
`validate_audit.py`, and computed no graph connectivity. Everything hash- or
execution-related in its report is read, not reproduced. It performed a manual
line-by-line re-derivation of the edge-set comparison instead.

## Coverage statement

| # | Area | Coverage |
|---|---|---|
| 1 | Lineage completeness | partially completed |
| 2 | CHANGES.md manual-input record | partially completed; no hash reproduced; builder not re-run; `disposition2.tsv` not reached |
| 3 | Verification record | mostly completed; script execution and connectivity not reproduced |
| 4 | Evidence integrity | partially completed; retraction check complete; 2 of 83 footers sampled; manifests unverified |
| 5 | Decision records 19-25 | mostly completed; a material numbering defect found |
| 6 | Declared gaps | completed as a judgement |

## Independently reproduced by reading (not by execution)

1. Edge-set equality: all 117 (source, target) pairs and effects identical between the
   exported SIF and `target-edges-v3.json`; no duplicates, extras or omissions. Only
   ordering differs. This reproduces the semantic claim behind `RESULT: MATCH`, not the
   script run.
2. Node set = 38, agreeing with the server's `node_count`.
3. Sign distribution 82 stimulation / 35 inhibition; 0 bimodal, 0 undefined confirmed by
   reading all 117 lines.
4. Declared inputs and leaves match the stage summary.
5. Edge-count arithmetic closes: 252 − 138 + 2 = 116 (state 0), + 1 = 117 (state 1); the
   CHANGES.md removal breakdown sums exactly to 138 (26+18+75+1+4+2+1+9+2).
6. The four `edit_interactions` edits match the decisions, with the optimistic
   concurrency guard evidencing inspect-before-mutate, and UniProt accessions mapping to
   the intended symbols.
7. Retracted PMID 25220053 appears only in `RPS6KB1__MYC.md` excluded references, never
   in any `supporting_pmids`. Claim confirmed.
8. `verify_topology.py` tests what it claims (pairs AND effects, duplicates, malformed
   lines, node sets). Two benign limitations: node sets are edge-derived so an isolated
   node is invisible; a duplicate pair in the intended JSON would be silently collapsed
   (verified not to occur — 117 distinct entries).
9. `build_sif.py` is deterministic by construction and asserts its own edge count. It
   does not consume a 138-item removal list; removals are implied by non-membership.

## Blocking gaps

**B1 — exported artifact exists only in the volatile MCP cache; no durable capture, no
hash manifest, no index entry.** `runs/network-curator/81cb64aa-…/` contains only the
invocation directory; `runs/index.json` lists no model artifact. Contrast the parent,
captured at `runs/orchestrator/edge-curation/candidate-a04af94a/`.

**B2 — the verification output required by d25 was not preserved as an artifact.** Only
prose in STAGE-SUMMARY and the registry row; no stdout capture, so `RESULT: MATCH /
exit 0` is an orchestrator transcription.

**B3 — CURRENT_STATE narrative sections contradict its own registry table.** Active
stage still declared `a04af94a` state 11; Current artifacts still said "No specialist
artifacts, no MCP sessions and no handoffs exist"; Next action still instructed work
already done. The registry table itself was correct.

**B4 — decision numbers cited throughout do not resolve against DECISIONS.md.** There is
no ID column, and row order is timestamp order: d21-d23 occupy rows 19-21, d19-d20 rows
22-23, d24/d25 rows 25/24. The strings "decision 20" and "decision 22" are baked into
the provenance blocks of the two manual edges inside the exported model and into the
`edit_interactions` rationales. Numbering is used consistently across all orchestrator
records, so this is an addressing defect, not a content divergence.

**B5 — no specialist report, and the captured final output is a truncated stub.** No
`report.md` under `runs/network-curator/81cb64aa-…/`; `invocation/.../final_report.md`
contains one line: "All 117 edges verified by direct comparison. Composing the report."

## Non-blocking observations

N1 the invocation record substantially compensates for the missing curator report as to
   *what was done*, but not for the absent in-session bimodal/undefined/connectivity
   audit. Deriving signs from the SIF is sound; detecting an isolated node from a SIF is
   structurally impossible (closed here only because the edge-derived node count equals
   the server's). Connectivity remained unverified at audit time.
N2 "ordered exact edits" in CHANGES.md is a classed summary, not an enumeration;
   reproduction is exact but per-edge justification lives in `disposition2.tsv`, not
   reached.
N3 the reproduction command overwrites the audited artifact in place.
N4 hash-manifest coverage of the evidence corpus is not demonstrated; 140 files vs 135
   manifest entries with unknown overlap, and inconsistent path conventions between
   manifests.
N5 "83 reports" is misleading against a directory of 140.
N6 "all passing evidence_contract.py" is unverified; 2 of 83 footers sampled, both conform.
N7 the `curation_file` history companion is not recorded in the registry.
N8 exploratory and evidence-bearing sessions (notably 025c0396, which stamps all 140
   report footers) have no registry row.
N9 `tool_calls.json` contains duplicated entries — a capture artifact, not duplicate
   execution.
N10 decision content vs applied change: no divergence found in the clauses checked,
   including d24(a)-(g) and d20's "not added" list.

## Hashes: none reproduced

`df9222ca…`, `94b78e0d…`, `dc221133…`, both `reports.sha256` manifests and the
invocation capture hashes were all read, not recomputed. "Nothing in this report should
be read as an integrity confirmation of any file."

## Checks the auditor could not perform

Recomputation of all hashes; re-execution of `build_sif.py` for determinism;
re-execution of `verify_topology.py` with captured stdout; footer validation across all
83 reports; a weak-component computation; reconciliation of the 138 implied removals
against `disposition2.tsv`.
