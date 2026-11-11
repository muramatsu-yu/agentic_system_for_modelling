# Network-curator transport probe — NOT_ATTACHED; root cause identified

Date: 2026-10-28. Orchestrator-authored record. No modelling work was attempted.

## Pre-checks

- `python3 scripts/check_isolation.py` (read-only): `passed: true`, `errors: []`,
  `live_inventory_verified: false`.
- Orchestrator tool surface: no `mcp__neko-agent__*`, `mcp__maboss-agent__*`,
  `mcp__physicell-agent__*` or `mcp__biomass-agent__*` tools; only PubMed and IDE
  MCP tools are deferred-visible.
- No project `.mcp.json` exists.

## Probe

Read-only infrastructure dispatch to `network-curator` after the full client restart
(modelled on the live isolation check in `docs/ode-workflow.md`). Technical record:
`runs/orchestrator/unbound-invocations/network-curator/ad854d61583444c97/`.

Result: the subagent saw only `Write`, `Read`, `Grep`, `Glob` (plus the handback tool).
No ToolSearch, no NeKo tools, no other modelling tools, no delegation tools.
`list_sessions` was not callable. Verdict **NOT_ATTACHED**. No session, no file, no
mutation.

## Root cause

The Claude Code extension log
(`~/.vscode-server/data/logs/20261028T134721/exthost1/Anthropic.claude-code/Claude VSCode.log`,
line 2218) states:

> [ERROR] Skipping frontmatter MCP servers for agent 'network-curator': the folder its
> definition file came from is not trusted (source: projectSettings). Run Claude Code
> in that folder once and accept the trust dialog, or set
> projects["/home/cyoko/agentic_system_for_modelling"].hasTrustDialogAccepted: true in
> /home/cyoko/.claude.json.

`~/.claude.json` confirms `hasTrustDialogAccepted: false` for this project path. The
same error appears once in the 2026-10-27 session log, i.e. it also caused dispatch 01.
No `mcp-logs-neko-agent` directory exists: the client never attempted to launch the
server. The earlier diagnosis in `runs/orchestrator/topology-dispatch-01/blocked.md`
(restart after setup path changes) was therefore incomplete; a restart alone cannot
fix this.

## Remediation

User action: accept the workspace trust dialog for this folder (e.g. run `claude` once
in a terminal in this directory and accept), then start a new Claude Code session and
re-run the probe. The orchestrator did not edit `~/.claude.json`: workspace trust is a
user security decision.

Trusting the folder enables the specialist frontmatter transports only; with no project
`.mcp.json` and an empty project allow list, it does not register modelling servers to
the main session. The isolation guard and orchestrator tool check must be repeated
after the change.

## Re-probe after workspace trust accepted — ATTACHED

The researcher ran `claude` in this folder and accepted the trust dialog.
`~/.claude.json` now shows `hasTrustDialogAccepted: true`; `check_isolation.py` still
`passed: true`; orchestrator still has no modelling tools. A second read-only probe in
the same session (record:
`runs/orchestrator/unbound-invocations/network-curator/af59e5235d84fa0ab/`) returned
**ATTACHED**: ToolSearch present; 32 `mcp__neko-agent__*` tools (the server's 34 minus
the blocked `delete_session` and `clean_generated_files`); no MaBoSS, PhysiCell or
BioMASS tools; no Agent/Task tool; `list_sessions` →
`{"server":"NeKo","count":0,"sessions":[]}`. No session created, no file written.
