# Current state

## Scientific objective

Build an asynchronous stochastic Boolean model of the **EML4-ALK variant 1** fusion
oncoprotein in a generic ALK-positive NSCLC cell, covering ALK canonical downstream
signalling, the NEK9/NEK7/Eg5 microtubule axis, HSP90 chaperone dependence and
GRB2/SOS1 assembly (condensate representation withdrawn by decision 19), with readouts for proliferation, apoptosis, survival
signalling and EMT/migration, able to simulate ALK tyrosine-kinase inhibition and
EGF or HRG stimulation.

Variants 2 and 3 and non-EML4 ALK fusion partners are **out of scope for this
branch** and will be built as separate models elsewhere. See MODEL_SPEC.md.

## Active stage

`topology` — **round-4 candidate applied and verified; reviewed, NOT approved, NOT exported.**
Active NeKo session `81cb64aa-9188-4aa3-b5ce-8257ac6c2209` (network
`2874b546-5701-494c-b398-1213866608fd`, **state 1**): **38 nodes, 117 edges**
(82 stimulation / 35 inhibition, 0 bimodal, 0 undefined, one weak component).
Produced from the superseded candidate `a04af94a-5f64-4857-913d-6d4ca69d2626` state 11
by an edited-derivative SIF import (138 removals plus the manual non-gene nodes
`EML4_V3_MT_association` and `MT_stabilization`) followed by one `edit_interactions`
batch of 4 (3 literature-derived sign flips, 1 manual-literature `EML4 -> NEK9`).
`Condensate_assembly` was withdrawn entirely (d19); `PTEN` was removed (d24).
Verified `RESULT: MATCH` against the intended edge list
(`runs/orchestrator/topology-round4/verification.txt`). Backend:
mcp-biomodelling-servers 2.5.2 / nekomata 1.10.3. Records:
`runs/orchestrator/topology-round4/` (STAGE-SUMMARY.md, CHANGES.md, state1/).

Decision numbering for d19-d25 does not match row order in DECISIONS.md; resolve via
`runs/orchestrator/decisions-2026-11-11b/INDEX.md`.

## Completed work

- 2026-11-11: Edge curation of the 37-seed base. Isolation guard `passed: true`. 39 new
  edge reports + 4 candidate reports (PubMed, abstract-level mostly), all footers valid;
  decisions 15 (delegated routine curation), 16 (removal and ligand-input policy),
  17 (six core feedbacks applied; NEK7 edges removed), 18 (HSP90AA1→EML4 + EML4→ALK;
  MYC→EML4 deferred). Applied in candidate session a04af94a-… (see Active stage).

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
| network-curator | a04af94a-5f64-4857-913d-6d4ca69d2626 | topology | superseded | — | pending | Fresh build reproducing exploratory base 025c0396-58db-4c89-9821-144a5b7d5880 (37 seeds, max_len=1, decision-11 policies). CANDIDATE curated topology, not accepted. NeKo network 83ebb101-d410-4c48-b70c-2440f800a23f state 11 (37 nodes / 252 edges, 191 stimulation / 61 inhibition, 0 ambiguous, 1 component); edits per decisions 15-18 (2 manual-literature adds, 24 literature-derived set_effect, 76 removals). SIF sha256 df9222cab994b1e877ca9608365e9f3acbd91705503d75b4bb2e84228ac01afc, verified equal to the expected edge set; hashes runs/orchestrator/edge-curation/candidate-a04af94a/server-artifacts.sha256; invocation runs/network-curator/a04af94a-5f64-4857-913d-6d4ca69d2626/invocation/ad84b7e68eaa4f518; manual nodes not yet added; no BNET/handoff |
| network-curator | 81cb64aa-9188-4aa3-b5ce-8257ac6c2209 | topology | superseded | a04af94a-5f64-4857-913d-6d4ca69d2626 | pending | Edited-derivative SIF import (parent_manifest Network.sif.lineage.json, derived_from Network.sif of a04af94a). ROUND-4 CANDIDATE topology, not accepted and not reviewed. NeKo network 2874b546-5701-494c-b398-1213866608fd state 1; 38 nodes / 117 edges (82 stimulation / 35 inhibition, 0 bimodal, 0 undefined, 1 weak component). Built by importing runs/orchestrator/topology-round4/eml4alk-v1-round4.sif (sha256 94b78e0d424dbeeae7a6a8ab01ddbd5107d62a47922db997b4def8c77d35edb4, CHANGES.md alongside) carrying 138 removals and the 2 manual non-gene nodes EML4_V3_MT_association and MT_stabilization, then one atomic edit_interactions batch of 4 (3 literature-derived sign flips MAPK3->MAP2K1, RPS6KB1->PIK3CA, MAPK1->CDKN1B to inhibition; 1 manual-literature add EML4->NEK9). Decisions 19-25. Exported SIF /home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/81cb64aa-9188-4aa3-b5ce-8257ac6c2209/Network.sif sha256 dc221133910444cd03046fc51478d64089fe766b2f0f2fae3e6ce5f4c46148c0, verified RESULT MATCH against runs/orchestrator/rule-design/target-edges-v3.json by runs/orchestrator/topology-round4/verify_topology.py (orchestrator-run, exit 0). Provenance preserved through import: 117/117 edges carry provenance, 112 resource / 3 manual / 2 import, 32 edges retain recorded edit records; only the 2 new non-gene edges read references SIF file. No BNET export, no handoff. |
| network-curator | 504c7cc8-21d3-471f-898e-28a6c96b4394 | topology | active | 81cb64aa-9188-4aa3-b5ce-8257ac6c2209 | pending | ROUND-5 CANDIDATE topology, not accepted and not reviewed. NeKo network 39bf5327-2e4c-4088-908a-b7a3a62674ec state 5; 38 nodes / 112 edges (80 stimulation / 32 inhibition, 0 bimodal, 0 undefined, 1 weak component). Byte-identical re-import of 81cb64aa state 1 (server-recorded relationship byte-identical, source and derived_from sha256 both dc221133910444cd03046fc51478d64089fe766b2f0f2fae3e6ce5f4c46148c0, parent_manifest 81cb64aa Network.sif.lineage.json), then five remove_interaction calls under decision 26, one history state each: MYC->HSP90AA1, RPS6KB1->PIK3CA, AKT1->RAF1, AKT1->BRAF, MYC->BCL2L11. Exported SIF sha256 87784041b15e1c886e377366c7509eaa4ef74d8bc77ccc6ef0124a874f6233cb, verified RESULT MATCH against runs/orchestrator/rule-design/target-edges-v6.json (orchestrator-run, exit 0). Repository copies with hashes runs/orchestrator/topology-round5/state5/. A standalone BNET was exported FOR VERIFICATION ONLY (sha256 914819af72af59438bc8639c03193b19baafd98c9ff82735c0f89ec9f331bde1); it is not a handoff and grants no approval. BLOCKING: the BNET exporter OR-combines same-sign activators, so 5 nodes (NEK9, AKT1, EGFR, ERBB2, RAF1) emit disjunctions where the intended rules are conjunctions; as exported the BNET fails VC1 and falsifies H3. No handoff exported. |

## Current artifacts and handoffs

**Active topology artifacts** (NeKo session `81cb64aa-9188-4aa3-b5ce-8257ac6c2209`,
state 1). Server originals live in the volatile MCP cache at
`/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/81cb64aa-9188-4aa3-b5ce-8257ac6c2209/`;
immutable repository copies with hashes are at
`runs/orchestrator/topology-round4/state1/` (`server-artifacts.sha256`):

| Artifact | SHA256 |
|---|---|
| `Network.sif` (the topology) | `dc221133910444cd03046fc51478d64089fe766b2f0f2fae3e6ce5f4c46148c0` |
| `Network.096b22be83d1430db3187b1a14974012.history.json` (curation companion) | `c0a49e63cc156e699dafb028aa0d92ee7362e0b4b33c0ccaa2332e00311bcaf7` |
| `Network.sif.lineage.json` | `91ee506247060337fa87effa6330608f71a481ed8927d7a8e1ea9f3c8565f3e9` |
| `source-import.67236d1a42ff44d1a95f25a3f2e70614.json` | `3ed9f38ae8981002fc6326825282f72e28895587c20c6d5b470047e6c5081277` |
| `Network.sif.neko.json` | `148ce012e06b88d4145edd302399fd0e0a1af90a22226541698a7f3960e7d5bc` |
| `session_meta.json` | `7c8b828a19917675177aaf785f9d67017c09e7bd35c7cb86da15c1df0a941ca0` |

The server's own `source-import` record confirms `relationship: edited-derivative`,
source `94b78e0d…` (the built SIF) and `derived_from` `df9222ca…` (the parent SIF).
These repository copies are an orchestrator capture following the precedent set for
`a04af94a`; **they are not a `scripts/capture` handoff capture**, because no handoff
has been exported. There is no `runs/index.json` entry for the topology artifact, and
the index must not be hand-edited.

**No handoff exists.** No BNET export, no `export_neko_handoff`, no MaBoSS or
PhysiCell session. Specialist invocation record for the application round:
`runs/network-curator/81cb64aa-9188-4aa3-b5ce-8257ac6c2209/invocation/a67264789759656e5/`.

*(Historical, superseded.)* Orchestrator specification inputs:
`runs/orchestrator/specification/`. The earlier blocked network-curator attempt created
no session and has no registry row; its record is under
`runs/orchestrator/unbound-invocations/network-curator/a5919e136dcbe0b0d/` with a null
session, is not a scientific capture and authorizes nothing.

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
- **`VC1-baseline-tki-response` (the original row) is SUPERSEDED and must not be
  evaluated.** `VC1-baseline-tki-response-r2` replaces it (decision 26), declared
  2026-11-13 against the current node set. The original row remains `pending` in
  VALIDATION_PLAN only because `state.py` has no supersede operation for validation
  rows; it is not an open criterion. For the record, the original named a single `EML4_ALK_V1` input, to be read as `EML4=ON` and `ALK=ON` (decision 6),
  and an `ALK_TKI` input that decision 21 replaced with a MaBoSS `ALK` OFF mutation. It
  is therefore to be read as: untreated = `EML4` ON and `ALK` ON; treated = identical
  except `ALK` clamped OFF. Recorded in DECISIONS (d21) rather than applied silently;
  the criterion text itself is rewritten at the Boolean-dynamics stage, together with
  the readout definitions and thresholds it defers, before the criterion is evaluated.
- `VALIDATION_CRITERIA.yaml` is still the empty template, so no executable criterion
  exists. The `scripts/validate` structural analyses cannot run on this topology in any
  case: they accept 1-25 nodes and require a BNET artifact, while the model has 38 nodes
  and no authorized BNET export. Validation at this stage means validate-stage reviews,
  not validator output.

## Unresolved questions

Open:

- How the one-polypeptide constraint (A10) and the wild-type-ALK exclusion (A9) are
  enforced in the Boolean rules. Partly addressed by `EML4 -> ALK` plus
  `HSP90AA1 -> EML4`, but the rules are not written or approved yet. Note that the
  ALK-TKI state deliberately holds `EML4` ON with `ALK` OFF, which is physically valid
  for a drug-bound polypeptide (decision 21).
- The four readouts (Proliferation, Apoptosis, survival signalling, EMT/migration) are
  not defined. Each needs an explicit rule, rates, initial probability and an
  exclusivity argument at the Boolean-dynamics stage, with `readout` provenance.
- `VC1-baseline-tki-response` must be rewritten against the current node set before it
  can be evaluated (see Warnings), and no executable criterion exists yet in
  `VALIDATION_CRITERIA.yaml`.
- Whether the deferred candidates are ever needed: nodes PTPN11, SHC1, GSK3B, FOXO3
  (d14), PDPK1 (d23), and the edge MYC -> EML4 (d18).

Resolved during 2026-11-11 and 2026-11-12 (kept for provenance):

- Node coverage of the NEK9/NEK7/Eg5 and condensate layers, and the important-reactions
  review subset: settled by the edge-curation and audit rounds (d15-d18, d22, d24).
- `ALK_TKI` as an input node: resolved, there is none; the TKI condition is an `ALK`
  OFF mutation (d21). `EGF` and `NRG1` exist as input nodes.
- Whether NeKo `add_nodes` accepts non-gene identifiers: it does not, but SIF import
  does, and imported non-gene nodes survive BNET export (probe session 13a92616; d12,
  extended by d20 and d25).
- Candidate evidence reports for the manual nodes and their edges: written and
  contract-valid. `Condensate_assembly` was withdrawn entirely (d19); the surviving
  manual nodes are `EML4_V3_MT_association` and `MT_stabilization` (d20).

## Next action

**2026-11-11, third round: researcher decisions 19-23 recorded; topology NOT yet
applied.** Decisions 19 (no condensate node; A1 rejected, H1 withdrawn), 20 (NEK9 =
EML4 & EML4_V3_MT_association; MT_stabilization redefined downstream of NEK7), 21 (ALK
TKI = ALK OFF, no drug node), 22 (apply 119 removals + 3 flips; drop BCL2→MYC; standing
mechanistic shortcut policy), 23 (no PDPK1; PTEN input; KIF11 leaf) are in DECISIONS.md.
MODEL_SPEC and ASSUMPTIONS updated. Candidate evidence report for
EML4_V3_MT_association→NEK9 written (supported, high). Edit list prepared at
`runs/orchestrator/db-edge-audit/curation-edits-round2.json` (1 add, 3 set_effect,
120 remove). **Nothing applied to any NeKo session.**

**2026-11-12, round 4 complete: decisions 24-25 recorded; rule design settled; topology
still NOT applied.** The two blockers below are RESOLVED. PTEN removed as a node, five
caspase-3 back-edges and MYC⊣BCL2 removed as execution-phase or contradicted,
MAP2K1⊣SOS1 and nine rule-inert edges removed, MYC→HSP90AA1 retained with a basal term.
Final target: **38 nodes, 117 edges** (`runs/orchestrator/rule-design/target-edges-v3.json`,
rules in `proposed-rules-v3.txt`). Screening (`screen-v3-output.txt`, proposal screening
only) gives a surviving proliferating untreated baseline; growth arrest plus apoptosis
under ALK TKI with the EML4 moiety persisting; EGF and heregulin rescue under TKI;
everything off under HSP90 inhibition; and a V3 sibling whose NEK axis stays active
under TKI. 24 further evidence reports this round, all contract-valid; the retracted
publication 25220053 appears only in excluded references, never as support.
Application route C authorized (d25). **Applied and verified 2026-11-12** — see the
Active stage section. **Next: close the reproducibility-audit findings, obtain
researcher stage approval of session 81cb64aa-9188-4aa3-b5ce-8257ac6c2209 state 1 and
its declared outputs, then (and only then) BNET/handoff export and the MaBoSS stage.**

*(Resolved 2026-11-12 — retained for history.)* Two blockers before application:
1. **Rule screening found the PI3K/AKT arm never activates** in any condition
   (`PTEN ⊣ PIK3CA` as a hard negation, compounded by `CASP3 ⊣ AKT1`), and apoptosis is
   engaged in the untreated baseline. See `runs/orchestrator/rule-design/SUMMARY.md`.
   The earlier AND-gating prescription in `db-edge-audit/RULE-DESIGN-NOTE.md` is
   **withdrawn as wrong** (it deadlocks positive loops permanently OFF).
2. **Application route.** No live NeKo session exists; `remove_interaction` has no batch
   form, so 120 removals need 120 calls in a single dispatch with no rollback. Options
   and the recommended hybrid are in `runs/orchestrator/db-edge-audit/APPLICATION-ROUTE.md`.
   Route C needs explicit authorization because decision 12 covered the edited-SIF route
   only for manual non-gene nodes.


**Topology stage, continuing on candidate `a04af94a-5f64-4857-913d-6d4ca69d2626`
(unchanged, state 11):**
1. 2026-11-11 re-derivation done at the researcher's request; **awaiting researcher
   decisions**, nothing applied. Manual nodes and ALK TKI representation:
   `runs/orchestrator/manual-nodes-review/SUMMARY.md` (14 reports). Previously proposed
   MT_stabilization→NEK9 is contradicted, so MT_stabilization is downstream of NEK7.
   ALK TKI is a MaBoSS ALK OFF mutation, with no drug node. Database-signed edge audit
   (226 remaining of 231): `runs/orchestrator/db-edge-audit/SUMMARY.md` (26 reports):
   16 removals and 3 sign flips proposed. The current candidate latches ON with all
   inputs OFF (32/37 nodes, indicative check).
2. **Second researcher round, 2026-11-11 (supersedes parts of the above).** A
   researcher-supplied preprint (no PMID; `runs/orchestrator/condensate-revision/`)
   reports that mesoscale condensation does not drive EML4-ALK signalling and that
   GRB2/SOS1 sequestration tracks active fusion, not condensation.
   `Condensate_assembly → SOS1` is withdrawn by the researcher. An adaptor-sequestration
   gate equal to active fusion is **Boolean-inert** (absorption; `gate_identity.py`), so
   the node is only worth keeping as a perturbation handle. MODEL_SPEC H1 and
   ASSUMPTIONS A1 are contradicted in their granule-concentration clause and need
   revision. MT axis: recommend `NEK9 = EML4 & EML4_V3_MT_association` with a
   variant-indicator input, which is both the variant-specific rule and the V3 input
   node, and avoids the latching hazard of a bare source node
   (`runs/orchestrator/mt-axis-revision/`). Flagged edges: 18 unreferenced authorized
   for removal, 15 referenced reviewed (batches G1, G2). Shortcuts: all 74 duplicate a
   modelled same-sign path and all 4 exception candidates (batch H) failed the
   independence test — `runs/orchestrator/db-edge-audit/SHORTCUT-POLICY.md`.
3. **Consolidated disposition complete**:
   `runs/orchestrator/db-edge-audit/FINAL-DISPOSITION.md` and `disposition2.tsv` —
   129 keep, 119 remove, 3 sign flips, 1 pending (BCL2→MYC); 252 → about 133 edges, all
   26 previously curated edges preserved. 59 reports this round, all contract-valid.
   Two constraints recorded: the latch is fixed by AND-gating permissive edges at the
   rule stage, not by topology (`RULE-DESIGN-NOTE.md`); and edge removals must be
   applied in the same curation round as the manual nodes, since removing PTEN→KIF11
   temporarily disconnects the NEK axis. Known limitation: after removal, PI3K-to-S6K1
   is forced through AKT1 although the evidence says PDK1/Thr229 does not require it.
2. After the decisions: edited SIF + CHANGES.md for the manual nodes (decision 12), NeKo
   edits for removals/flips.
3. Then validate-stage (scientific review + reproducibility audit), researcher approval
   of the exact session/state, and only then BNET/handoff export.
Deferred candidates: nodes PTPN11, SHC1, GSK3B, FOXO3 (d14); edge MYC→EML4 (d18).

### Earlier next-action notes (historical, superseded)

**2026-11-11 (before edge curation):** re-run isolation guard; build the 37-seed max_len=1 candidate in a fresh NeKo session; manual-node reports and edited SIF; confirm curation scope (important-reactions subset, incoming ALK edges W1-W4, application of reviewed signs). Executed or superseded by decisions 15-18.

**2026-11-11:** upstream release 1.0.3 merged (`e7aa1db`, after checkpoint `bf9e59d`); managed environment `.setup/environment-mcp-2.5.2-neko-1.10.3` (mcp-biomodelling-servers 2.5.2, nekomata 1.10.3) installed by setup and wired into the five agent definitions; old 2.5.1 environment kept. Isolation guard and `setup --check` pass. 2.5.2 re-check of the shortlist: base topology identical, candidate counts unchanged, no report regenerated (`runs/orchestrator/intermediate-shortlist/SUMMARY.md`). Still awaiting researcher node selection.

**2026-11-10:** isolation restored (guard `passed: true`), NeKo transport re-probed ATTACHED, approved BNET output deleted (decision 13). Intermediate-node shortlist reviewed (19 candidate reports under `evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/candidates/`); synthesis `runs/orchestrator/intermediate-shortlist/SUMMARY.md`. **Awaiting researcher choice of extra seeds** before building the max_len=1 candidate (decision 11) with manual nodes via edited SIF (decision 12).

**Exploration under decision 10 done (2026-10-28):** see `runs/orchestrator/exploration/SUMMARY.md`. max_len=1 (37 nodes/326 edges) is the minimum construction settings reach; SIF edited-derivative import with lineage can carry the manual nodes; NeKo sessions do not survive a dispatch; BNET export enumerates bimodal edges and drops undefined ones. Awaiting researcher: construction strategy, governance of manual-node SIF route, approval to delete the 28 GB exploratory BNET temp directory.

Researcher reviews candidate session `21c26abe-b315-45e0-b6ad-7c1c1018bfe6` (connectivity audit, layer coverage, wild-type-ALK edges, ordered important-edge list; `runs/network-curator/21c26abe-b315-45e0-b6ad-7c1c1018bfe6/invocation/ab9647da7e7cc01bb/final_report.md`) and decides: (1) how to represent `Condensate_assembly` / `MT_stabilization` now that `add_nodes` refuses them; (2) whether to keep the dense 2193-edge build or first run a reduced-density comparison session; (3) the important-reactions subset; (4) handling of incoming ALK edges W1-W4. No literature review, curation or export before those decisions.

Prior trust/transport remediation is complete; see `runs/orchestrator/topology-dispatch-02/transport-probe.md`.

- Checkpoint 2026-10-28T04:28:36.488379+00:00: `e86b42ced24ba8b085c69e6872af14fe55dfb3b9` — Specification complete (7 decisions, A1-A10 proposed, VC1 pending); topology blocked because the inline neko-agent transport did not attach. Taken before a full client restart. No MCP sessions exist.

- Checkpoint 2026-11-11T01:25:59.599399+00:00: `bf9e59df49f089a33f8e220ec627687834b1b378` — Exploration under decision 10 done; max_len=1 base (d11); SIF manual-node route (d12); BNET temp deleted (d13); 19 candidate reports for intermediate-node shortlist; isolation restored. Taken before merging upstream release 1.0.3. No active MCP sessions in memory; candidate 21c26abe registered pending.

- Checkpoint 2026-11-11T02:26:59.603888+00:00: `718f1e8d7c9d1cd38fb13d8fa4718344ac21f342` — Backend 2.5.2 (release 1.0.3) merged and verified; critical ambiguous edges reviewed (ALK->GRB2 stimulation, PIK3CA->AKT1 activation); decision 14: no intermediate nodes, PTPN11/SHC1/GSK3B/FOXO3 deferred; candidate 21c26abe superseded. Edge curation not started; no active MCP session.

- Checkpoint 2026-11-11T05:00:43.082477+00:00: `ebd3fa84ac5efadf81390fcd691087e57be7cc23` — Edge curation of the 37-seed base applied to candidate NeKo session a04af94a-5f64-4857-913d-6d4ca69d2626 (state 11; 37 nodes/252 edges, 0 ambiguous) under decisions 15-18; 43 new evidence reports. Manual nodes, ALK_TKI representation and signed-edge audit pending; no review/approval/export.

- Checkpoint 2026-11-12T09:46:35.060459+00:00: `937866a14d264b7e07b32928ea81061414da9a4c` — Round-4 topology applied and verified in NeKo session 81cb64aa-9188-4aa3-b5ce-8257ac6c2209 (network 2874b546-5701-494c-b398-1213866608fd, state 1; 38 nodes / 117 edges; RESULT MATCH, exit 0). Parent a04af94a superseded. Decisions 19-25 recorded. BOTH independent reviews returned revision_required; stage NOT approved, no BNET or handoff export. Open: F1 three unresolved node meanings, F5 Eg5 bypass, L1 PLCG1 dead end, L2 HSP90AA1 self-term, L4 RPS6KB1 inhibiting PIK3CA, L5 MYC to BCL2L11 encoded as necessary, B5 specialist report blocked by a harness permission.

- Checkpoint 2026-12-09T02:48:39.421194+00:00: `563ec63488009bee33f233d71d3509004f99b7a3` — Round-5 records checkpointed before moving to another PC: active NeKo candidate 504c7cc8-21d3-471f-898e-28a6c96b4394 (network 39bf5327-2e4c-4088-908a-b7a3a62674ec state 5; 38 nodes/112 edges; d26 removals; SIF RESULT MATCH v6); BNET semantics blocker open (5 conjunctions exported as disjunctions); VC1-r2 declared; not reviewed/approved/exported. Handoff note runs/orchestrator/handoff-2026-12-09/HANDOFF.md lists record gaps (stale Active-stage prose, no round-5 runs/index.json entries).
