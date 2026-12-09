# Machine handoff — 2026-12-09

Orchestrator-authored note for resuming this model on another PC. It is a pointer,
**not** a source of truth: scientific state lives in CURRENT_STATE.md, DECISIONS.md,
ASSUMPTIONS.md, MODEL_SPEC.md, DATA_DICTIONARY.md and VALIDATION_PLAN.md. Read those
first, starting with the CURRENT_STATE.md session registry.

- Branch: `model/EML4ALK-V1` (pushed to `origin`; `main` is the upstream template).
- Model: asynchronous stochastic Boolean model of EML4-ALK variant 1 (see MODEL_SPEC.md).

## Where the work stands

Stage: **`topology`**. Nothing has been reviewed, approved or exported for MaBoSS.

- Active NeKo candidate (registry): `504c7cc8-21d3-471f-898e-28a6c96b4394`, network
  `39bf5327-2e4c-4088-908a-b7a3a62674ec` state 5, 38 nodes / 112 edges. It derives from
  `81cb64aa-…` (now superseded) with the five decision-26 removals applied.
  The exported SIF matches `runs/orchestrator/rule-design/target-edges-v6.json`.
  Repository copies and hashes are in `runs/orchestrator/topology-round5/state5/`.
- Decision 26 (2026-11-13) recorded the round-5 removals and declared
  `VC1-baseline-tki-response-r2`, which replaces the original VC1. The original VC1
  row stays `pending` only because state.py has no supersede operation.
- **Blocker:** `runs/orchestrator/topology-round5/BNET-SEMANTICS-BLOCKER.md`. NeKo's
  BNET exporter ORs same-sign activators, so NEK9, AKT1, EGFR, ERBB2 and RAF1 come out
  as disjunctions where conjunctions are intended. As exported, the BNET fails VC1 and
  falsifies H3. The proposed fix is to correct these five rules with
  `change_maboss_rule` at the MaBoSS stage, before any simulation. Their provenance
  tags still need a researcher decision.
- Round-5 rule-design work (proposal screening only, not simulation and not validator
  output): `runs/orchestrator/rule-design/ROUND5-SUMMARY.md`, `READOUTS.md`, plus the
  `screen_v*.py` and `make_rules_v*.py` scripts and their outputs.

## Known record gaps (fix before the next checkpoint)

1. The "Active stage" and "Next action" prose in CURRENT_STATE.md still describes
   round 3/4 (`81cb64aa` as active). Treat the **session registry table** as
   authoritative: `504c7cc8` is active and `81cb64aa` is superseded.
2. `runs/index.json` has no round-5 entries, and `runs/network-curator/504c7cc8-…/`
   does not exist. The round-5 artifacts exist only as orchestrator copies under
   `runs/orchestrator/topology-round5/`.
3. `VALIDATION_CRITERIA.yaml` is still the empty template.

## MCP sessions do not transfer

NeKo/MaBoSS server sessions live in the server process and do not survive a dispatch,
let alone a machine change (see `runs/orchestrator/exploration/SUMMARY.md`). Resume
from the durable artifacts in `runs/`. Any re-import creates a **new** session, which
needs a new registry row (`state.py registry-add`) and lineage back to `504c7cc8`.

## Remaining tasks (in order; each researcher decision is marked)

1. Reconcile record gaps 1–2 above using state.py and the capture scripts.
2. **Researcher decision:** approve the five conjunction rule corrections and their
   provenance tags, and record them as an explicit precondition on the handoff.
3. Run validate-stage on the round-5 topology (scientific review plus
   reproducibility audit); both reviews must pass.
4. **Researcher decision:** exact approval of session, state and outputs. Then run
   `scripts/gate.py check`, export the NeKo-to-MaBoSS handoff and capture it.
5. At the MaBoSS stage: apply the five rule corrections and read them back, then
   define the four readouts (Proliferation, Apoptosis, survival signalling,
   EMT/migration; see `rule-design/READOUTS.md`) with an exclusivity proof.
   Write executable VC1-r2 criteria into VALIDATION_CRITERIA.yaml.
6. Open items: deferred nodes PTPN11, SHC1, GSK3B, FOXO3 (d14) and PDPK1 (d23); the
   deferred edge MYC -> EML4 (d18); A3/A7 untested; baseline ERK/PI3K/mTOR
   oscillation to be evaluated in MaBoSS.

## Setup on the new PC (Linux or WSL)

Requires Git, Python 3.11+, Claude Code, and either conda (miniforge) or uv.

```sh
git clone https://github.com/muramatsu-yu/agentic_system_for_modelling.git
cd agentic_system_for_modelling
git switch model/EML4ALK-V1
# Option A, same as the old PC: setup-managed conda environment pinned to
# mcp-biomodelling-servers 2.5.2 and nekomata 1.10.3
python3 scripts/setup.py --client claude --environment-mode managed --manager conda --with-biomass
# Option B, lighter: launch the servers with the pinned uvx plugin command
#   python3 scripts/setup.py --client claude --environment-mode plugin --with-biomass
python3 scripts/setup.py --check --non-interactive
python3 scripts/check_isolation.py
claude      # accept the workspace-trust dialog, then check /agents and /mcp (pubmed)
```

Setup rewrites `.claude/agents/*.md` with machine-specific absolute paths. **Do not
commit those edits.** `resolved-requirements.txt` in this folder records the exact
package set of the old PC's environment (Python 3.11.18), for reference.

Before any modelling work:

- Re-run the isolation guard. The `@marcorusc` modelling plugins must be disabled in
  user `~/.claude/settings.json` as well; the project file already sets them `false`.
- If ODE work is planned, re-run the ODE readiness check in docs/ode-workflow.md
  (the backend changed machines).
- Optional sanity check: `python3 scripts/run_tests.py`.
