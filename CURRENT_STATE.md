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

`topology` — **construction strategy settled; no accepted topology; no active NeKo session.**
Base = 37 MODEL_SPEC seeds, OmniPath, max_len=1, only_signed=False, consensus=True,
one_shortest, discovered_paths (decisions 7, 9, 11); **no intermediate nodes** (decision 14,
a deferral: PTPN11, SHC1, GSK3B, FOXO3 deferred); manual nodes `Condensate_assembly` and
`MT_stabilization` to enter through an edited SIF copy with lineage (decisions 8, 12).
Backend: mcp-biomodelling-servers 2.5.2 / nekomata 1.10.3 (release 1.0.3), base topology
verified identical to 2.5.1. The earlier max_len=2 candidate `21c26abe-…` is superseded.
Targeted review signed the critical edges (findings, **not yet applied**): ALK→GRB2
stimulation, PIK3CA→AKT1 activation, AKT1⊣CDKN1B, AKT1→MYC, ALK⊣GSK3B (indirect).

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
| network-curator | 21c26abe-b315-45e0-b6ad-7c1c1018bfe6 | topology | superseded | — | pending | Candidate under researcher review, not accepted. NeKo network 5cccb421-7d82-4f76-8cb8-1656d5b27ed9 state 1 (gene-only, 118 nodes/2193 edges); manual nodes refused; invocation runs/network-curator/21c26abe-b315-45e0-b6ad-7c1c1018bfe6/invocation/ab9647da7e7cc01bb; review record runs/orchestrator/topology-dispatch-02/review.md |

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
- *(Resolved 2026-11-10: plugins set `false` in user `~/.claude/settings.json`, backup `.setup/backups/user-settings.20261110T093725Z.json`; also `false` in project `.claude/settings.json`; `check_isolation.py` `passed: true`. Project backend confirmed 2.5.1 everywhere; only the disabled user plugins are 2.5.2.)* **ISOLATION BROKEN (detected 2026-11-10) — all modelling work halted.** The four
  `@marcorusc` modelling plugins (neko, maboss, physicell, biomass, backend 2.5.2,
  installed 2026-10-28T07:28Z) are enabled in user `~/.claude/settings.json`, exposing
  modelling tools to the orchestrator. `check_isolation.py` returns `passed: false`.
  No plugin tool was called. Its `--apply` only plans `~/.claude.json`, so it would not
  fix this; the researcher must disable the plugins. Pinned backend remains 2.5.1.
- **Workspace trust required before any modelling work (diagnosed 2026-10-28,
  supersedes the restart diagnosis below).** `~/.claude.json` has
  `hasTrustDialogAccepted: false` for this project, and the client log shows
  "Skipping frontmatter MCP servers for agent 'network-curator': the folder ... is
  not trusted". A restart alone does not fix this. The user must accept the trust
  dialog; the orchestrator does not edit trust settings.
- *(Superseded diagnosis)* **Client restart required before any modelling work.** The specialist agent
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

**Next (new chat): begin topology edge curation.** In order:
1. Re-run `python3 scripts/check_isolation.py` and confirm the orchestrator has no modelling tools.
2. Build the candidate in a fresh NeKo session: 37 seeds at max_len=1 with the decision-11 policies;
   check coverage with `analyze_gene_set` (2.5.2 drops missing seeds silently). Run NeKo
   dispatches one at a time (parallel curators share one server) and re-record invocations if
   the stop hook races. NeKo sessions do not survive a dispatch: continue later work by SIF
   import with `parent_manifest`/`derived_from`.
3. Manual nodes: write candidate evidence reports for each manual node and edge, then an edited
   SIF copy with CHANGES.md (decision 12); researcher approval before inclusion.
4. Curation scope still to be confirmed by the researcher: the important-reactions subset
   (decision 5), the incoming ALK edges W1-W4 (A9), and application of the reviewed signs via
   `edit_interactions set_effect`. BNET export is refused while bimodal edges remain.
Key records: `runs/orchestrator/intermediate-shortlist/SUMMARY.md`,
`runs/orchestrator/exploration/SUMMARY.md`.

### Earlier next-action notes (historical, superseded)

**2026-11-11:** upstream release 1.0.3 merged (`e7aa1db`, after checkpoint `bf9e59d`); managed environment `.setup/environment-mcp-2.5.2-neko-1.10.3` (mcp-biomodelling-servers 2.5.2, nekomata 1.10.3) installed by setup and wired into the five agent definitions; old 2.5.1 environment kept. Isolation guard and `setup --check` pass. 2.5.2 re-check of the shortlist: base topology identical, candidate counts unchanged, no report regenerated (`runs/orchestrator/intermediate-shortlist/SUMMARY.md`). Still awaiting researcher node selection.

**2026-11-10:** isolation restored (guard `passed: true`), NeKo transport re-probed ATTACHED, approved BNET output deleted (decision 13). Intermediate-node shortlist reviewed (19 candidate reports under `evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/candidates/`); synthesis `runs/orchestrator/intermediate-shortlist/SUMMARY.md`. **Awaiting researcher choice of extra seeds** before building the max_len=1 candidate (decision 11) with manual nodes via edited SIF (decision 12).

**Exploration under decision 10 done (2026-10-28):** see `runs/orchestrator/exploration/SUMMARY.md`. max_len=1 (37 nodes/326 edges) is the minimum construction settings reach; SIF edited-derivative import with lineage can carry the manual nodes; NeKo sessions do not survive a dispatch; BNET export enumerates bimodal edges and drops undefined ones. Awaiting researcher: construction strategy, governance of manual-node SIF route, approval to delete the 28 GB exploratory BNET temp directory.

Researcher reviews candidate session `21c26abe-b315-45e0-b6ad-7c1c1018bfe6` (connectivity audit, layer coverage, wild-type-ALK edges, ordered important-edge list; `runs/network-curator/21c26abe-b315-45e0-b6ad-7c1c1018bfe6/invocation/ab9647da7e7cc01bb/final_report.md`) and decides: (1) how to represent `Condensate_assembly` / `MT_stabilization` now that `add_nodes` refuses them; (2) whether to keep the dense 2193-edge build or first run a reduced-density comparison session; (3) the important-reactions subset; (4) handling of incoming ALK edges W1-W4. No literature review, curation or export before those decisions.

Prior trust/transport remediation is complete; see `runs/orchestrator/topology-dispatch-02/transport-probe.md`.

- Checkpoint 2026-10-28T04:28:36.488379+00:00: `e86b42ced24ba8b085c69e6872af14fe55dfb3b9` — Specification complete (7 decisions, A1-A10 proposed, VC1 pending); topology blocked because the inline neko-agent transport did not attach. Taken before a full client restart. No MCP sessions exist.

- Checkpoint 2026-11-11T01:25:59.599399+00:00: `bf9e59df49f089a33f8e220ec627687834b1b378` — Exploration under decision 10 done; max_len=1 base (d11); SIF manual-node route (d12); BNET temp deleted (d13); 19 candidate reports for intermediate-node shortlist; isolation restored. Taken before merging upstream release 1.0.3. No active MCP sessions in memory; candidate 21c26abe registered pending.

- Checkpoint 2026-11-11T02:26:59.603888+00:00: `718f1e8d7c9d1cd38fb13d8fa4718344ac21f342` — Backend 2.5.2 (release 1.0.3) merged and verified; critical ambiguous edges reviewed (ALK->GRB2 stimulation, PIK3CA->AKT1 activation); decision 14: no intermediate nodes, PTPN11/SHC1/GSK3B/FOXO3 deferred; candidate 21c26abe superseded. Edge curation not started; no active MCP session.
