# Network-curator dispatch 01 — BLOCKED (no topology produced)

Date: 2026-10-28. Orchestrator-authored record of a failed dispatch.

## Outcome

The network-curator subagent returned `blocked`. No NeKo session was created, no
network was built, no mutation was performed, no export occurred, and the specialist
wrote no `report.md` (the guarded report path requires a session ID, which does not
exist). Nothing needs to be undone.

Technical invocation record (stop hook, null session):
`runs/orchestrator/unbound-invocations/network-curator/a5919e136dcbe0b0d/`.

## Fault

The `mcp__neko-agent__*` tool namespace was absent from the subagent's tool surface.
The subagent received `Write`, `Read`, `Grep`, `Glob` but neither `ToolSearch` nor
any NeKo tool, so the agent definition's `tools:` list was partially applied while
the inline `mcpServers` transport did not attach.

## Orchestrator diagnosis (read-only, no configuration changed)

| Check | Result |
|---|---|
| `.setup/environment/bin/mcp-neko-server` present | yes |
| `mcp-biomodelling-servers` installed | 2.5.1 |
| `nekomata` installed | 1.10.2 (import requires the server's pypath env var; a bare `import nekomata` failing is not a fault) |
| `omnipath` installed | 1.0.12 |
| MCP initialize + `tools/list` via stdio | succeeds, serverInfo NeKo 2.5.1, **34 tools** |
| Startup time | 1.17 s — no plausible attach timeout |
| Same probe under the agent's exact restricted env (`env -i`, only CONDA_PREFIX and PATH) | succeeds, 34 tools |
| Shadowing user-level `~/.claude/agents/` | none; directory does not exist |
| `scripts/check_isolation.py` | `passed: true` before dispatch |

The server, its environment and the agent definition are all healthy. The fault is
that the running client has not loaded the inline MCP transport. The five specialist
agent definitions were rewritten by setup on 2026-10-26 18:27 (still uncommitted);
`docs/automatic-setup.md` states that clients must be restarted after path changes.

## Required remediation

Restart the Claude Code client, then re-dispatch the task unchanged. This is a user
action; the orchestrator cannot restart the client.

## Remediation explicitly REJECTED

Registering a modelling MCP server globally, in project `.claude/settings.json`, or
in any project-wide allow rule. That would connect modelling tools to the main
session and destroy the orchestrator isolation the architecture depends on; it is
prohibited by CLAUDE.md and by `docs/automatic-setup.md`. No substitute domain
server and no hand-constructed topology were used.

## Reusable preparatory output from the blocked specialist

Model-derived, unverified by the orchestrator, carrying no approval. Retained
because it is reusable on re-dispatch.

Seed list assembled (37 gene identifiers, matching MODEL_SPEC):
`EML4, ALK, HSP90AA1, GRB2, SOS1, KRAS, HRAS, NRAS, RAF1, BRAF, MAP2K1, MAPK1,
MAPK3, PIK3CA, PTEN, AKT1, MTOR, RPS6KB1, JAK2, STAT3, PLCG1, NEK9, NEK7, KIF11,
EGFR, ERBB2, ERBB3, EGF, NRG1, BCL2L11, BAD, BCL2, MCL1, CASP3, CCND1, MYC, CDKN1B`

Proposed inference policy (NOT approved): `database=omnipath`, `only_signed=False`,
`max_len=2`, `path_policy=one_shortest`, `reuse_policy=discovered_paths`,
`consensus=True`.

## Substantive findings requiring a researcher decision

1. **Two MODEL_SPEC seed entities are abstract, not gene identifiers.**
   "condensate/granule assembly" (Assembly layer) and "microtubule stabilization"
   (NEK axis) have no OmniPath identifier and cannot be seeded. Hypothesis H1
   depends on the condensate node and H3 on microtubule association. If neither is
   represented, H1 and H3 cannot be tested in the topology and the model reduces to
   direct fusion-to-GRB2/SOS1 wiring. Options: omit them and carry H1/H3 only in
   Boolean rules at the MaBoSS stage; or add them later as explicitly authorized
   manual nodes. Not resolvable by the specialist.
2. **`consensus=True` combined with `only_signed=False` maximises the unsigned
   edge set**, enlarging the literature queue. `consensus=False` would accept a sign
   from any single sign record and shrink the queue, but assigns signs on weaker
   grounds than the researcher's stated rule. Interacts directly with the
   2026-10-28 bounded important-reactions decision.
3. **`ALK_TKI` is correctly not a seed node.** It is a perturbation applied by
   clamping at the Boolean-dynamics stage, not an OmniPath entity. Recorded so it is
   not later mistaken for a missing seed.
