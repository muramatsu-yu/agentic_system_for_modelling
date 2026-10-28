# Current state

## Scientific objective

Build an asynchronous stochastic Boolean model of the **EML4-ALK variant 1** fusion
oncoprotein in a generic ALK-positive NSCLC cell, covering ALK canonical downstream
signalling, the NEK9/NEK7/Eg5 microtubule axis, HSP90 chaperone dependence and
condensate/GRB2-SOS1 assembly, with readouts for proliferation, apoptosis, survival
signalling and EMT/migration, able to simulate ALK tyrosine-kinase inhibition and
EGF or HRG stimulation.

Variants 2 and 3 and non-EML4 ALK fusion partners are **out of scope for this
branch** and will be built as separate models elsewhere. See MODEL_SPEC.md.

## Active stage

`topology` — **blocked**. Network curator dispatched 2026-10-28 and returned
`blocked`: the NeKo MCP transport did not attach to the subagent. No NeKo session
exists, no network was built, no mutation or export occurred.

## Completed work

- 2026-10-27: Read-only MCP isolation guard run, `passed: true`, no modelling tools
  visible to the orchestrator. `live_inventory_verified: false` (a static check
  cannot prove a running client's already-granted inventory).
- 2026-10-28: Build parameters settled — `consensus=True` (decision 7) and the two
  abstract entities represented as explicit manual nodes `Condensate_assembly` and
  `MT_stabilization` rather than folded into Boolean rules (decision 8), making H1
  and H3 testable at the cost of two dedicated evidence reports.
- 2026-10-28: Network-curator dispatch 01 returned `blocked` (no topology). Fault
  diagnosed read-only: server, environment and agent definition are all healthy
  (MCP initialize + tools/list succeeds, 34 tools, 1.17 s, including under the
  agent's exact restricted environment); the running client has not loaded the
  inline MCP transport. Record: `runs/orchestrator/topology-dispatch-01/blocked.md`.
- 2026-10-28: Fusion representation settled (separate `EML4` and `ALK` nodes,
  decision 6); edge-direction review bounded to important reactions only
  (decision 5); assumptions A9 and A10 added as `proposed`. Network curator
  dispatched.
- 2026-10-27: Specification agreed with the researcher and written to
  MODEL_SPEC.md; decisions recorded in DECISIONS.md; assumptions A1-A8 recorded as
  `proposed` in ASSUMPTIONS.md; criterion `VC1-baseline-tki-response` declared in
  VALIDATION_PLAN.md.

## Session registry

| Specialist | Session ID | Stage | Status | Derived from | Handoff | Artifacts |
|---|---|---|---|---|---|---|
| _(none yet)_ | | | | | | |

## Current artifacts and handoffs

Orchestrator specification inputs: `runs/orchestrator/specification/` (the JSON
request files for the eight decisions and the declared criterion).

No specialist artifacts, no MCP sessions and no handoffs exist. The blocked
network-curator attempt created no session, so it has no registry row; its technical
record (task, sanitized transcript, tool calls, final report) was preserved by the
stop hook under
`runs/orchestrator/unbound-invocations/network-curator/a5919e136dcbe0b0d/` with a null
session. That record is not a scientific capture, is not in `runs/index.json`, and
authorizes nothing. Orchestrator diagnosis:
`runs/orchestrator/topology-dispatch-01/blocked.md`.

## Accepted conclusions

_(none)_

## Warnings and failed approaches

- Retaining unsigned OmniPath edges was chosen deliberately over a signed-only
  network. The original full-coverage review rule (a dedicated report for every
  retained unsigned edge) was **superseded on 2026-10-28** by the bounded
  important-reactions scope; see the next warning.
- `VC1-baseline-tki-response` is the only declared criterion. The EGF- and
  HRG-stimulated conditions and the EMT/migration readout are simulable but
  unvalidated; assumption A3 is untested under the current plan.
- Cross-model comparison with later sibling models (A7) is not enforced by anything
  in this branch.
- Edge-direction review is now bounded to an important-reactions subset (decision 5).
  Unsigned edges outside that subset rest on OmniPath annotation alone and their
  rules carry the `database-default` provenance tag, never `literature-derived`.
- Separate EML4/ALK nodes create two failure modes that the Boolean rules must close:
  importing wild-type ALK receptor biology (A9) and admitting states where one
  moiety is active and the other is not (A10).
- **Client restart required before any modelling work.** The specialist agent
  definitions were rewritten by setup on 2026-10-26 18:27 and remain uncommitted;
  `docs/automatic-setup.md` requires a client restart after path changes. Until the
  client is restarted the NeKo transport will not attach and every specialist
  dispatch will fail the same way.
- **Prohibited remediation, explicitly rejected:** registering a modelling MCP
  globally, in project settings, or via a project-wide allow rule. That would give
  the orchestrator modelling tools and destroy stage isolation. Not done, and must
  not be done to work around this fault.
- `VC1-baseline-tki-response` was worded before the separate-node decision and names
  a single `EML4_ALK_V1` input; it is to be read as `EML4=ON` and `ALK=ON`. Recorded
  in MODEL_SPEC.md rather than applied silently.

## Unresolved questions

- Which exact node set OmniPath yields for the NEK9/NEK7/Eg5 and condensate layers,
  and whether those layers are adequately covered. To be reported by the network
  curator before curation decisions are taken.
- Which concrete subset of edges counts as the "important reactions" whose direction
  and sign go to literature review (2026-10-28 decision). Cannot be named before the
  topology exists; the curator returns an ordered candidate list and the researcher
  confirms the subset before any review is dispatched.
- Whether `ALK_TKI`, `EGF` and `NRG1` exist as usable input nodes in the constructed
  network or must be added as explicitly authorized manual nodes.
- How the one-polypeptide constraint (A10) and the wild-type-ALK exclusion (A9) are
  enforced in the Boolean rules, once the rules exist.
- Whether NeKo's `add_nodes` accepts the two non-gene identifiers
  `Condensate_assembly` and `MT_stabilization` (decision 8). It documents gene
  symbols; the orchestrator cannot test this without creating a modelling session.
  The curator must confirm and report back. If it rejects them, the decision
  returns to the researcher and is not silently downgraded to folded rules.
- The candidate evidence reports for both manual nodes and their edges do not yet
  exist; neither node may enter the accepted topology before those reports are
  written and approved.


## Next action

**Restart the Claude Code client**, then re-dispatch the network-curator task
unchanged (the task text is reusable; nothing it did needs redoing). Before the
restart, checkpoint via the `checkpoint-model` skill.

Both open build questions are now decided and go into the re-dispatched task:
`consensus=True` (decision 7), and `Condensate_assembly` / `MT_stabilization` as
explicit manual nodes added after the gene build, with feasibility to be confirmed
by the curator (decision 8). See `runs/orchestrator/topology-dispatch-01/blocked.md`.

- Checkpoint 2026-10-28T04:28:36.488379+00:00: `e86b42ced24ba8b085c69e6872af14fe55dfb3b9` — Specification complete (7 decisions, A1-A10 proposed, VC1 pending); topology blocked because the inline neko-agent transport did not attach. Taken before a full client restart. No MCP sessions exist.
