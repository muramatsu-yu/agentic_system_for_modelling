# Network-curator specialist report — EML4-ALK V1, topology application round 4

- Specialist: network-curator (NeKo)
- NeKo session ID: `81cb64aa-9188-4aa3-b5ce-8257ac6c2209`
- Invocation date: 2026-11-12
- Authorization: researcher-approved under DECISIONS.md entries 19-25 (see
  `runs/orchestrator/decisions-2026-11-11b/INDEX.md` for ID-to-row resolution)
- Backend: mcp-biomodelling-servers 2.5.2 / nekomata 1.10.3
- Status: topology applied and SIF-exported; BNET and typed handoff NOT exported

## 0. Status and authorship of this document

This file is the authoritative specialist record for the invocation.

The captured `final_report.md` for the same invocation is a one-line stub reading
"All 117 edges verified by direct comparison. Composing the report." — the capture
fired before the report was composed, so the invocation record's final output is
incomplete and must not be read as the specialist's findings. Use this file instead.

**Authorship and transcription.** The content below is the network-curator specialist's
own verbatim text. The specialist attempted to write this file itself and the Write was
refused by the harness permission system ("Subagents should return findings as text,
not write report files"). The specialist reported the refusal rather than routing
around it. The orchestrator initially declined to transcribe it, to avoid producing on
a subagent's behalf an artifact the harness had blocked, and referred the question to
the researcher. The researcher then explicitly instructed that the report be persisted
in the repository (2026-11-13). The file was therefore written to disk by the
orchestrator, under that instruction, from the specialist's verbatim returned text. No
NeKo tool was called in producing it and no server value was re-derived.

## 1. Session identity and state lineage

- Full session ID: `81cb64aa-9188-4aa3-b5ce-8257ac6c2209` (label "EML4ALK-V1 topology round 4 (decisions 19-25)")
- network_id: `2874b546-5701-494c-b398-1213866608fd`
- state_id before edits: `0` (imported SIF baseline); after edits: `1`
- database_name recorded at construction: `OmniPath`
- Parent candidate session (files on disk only, did not survive dispatch): `a04af94a-5f64-4857-913d-6d4ca69d2626`

A fresh session was created because no NeKo session survives a dispatch. Any earlier
approval attaches to the candidate session or to state 0; the current topology is
state `1` and requires its own review/approval row.

## 2. Step 1 — import of the edited derivative SIF

`create_network` was called with exactly the instructed arguments:

- `list_of_initial_genes`: `[]` (empty — no seed genes, no connection completion)
- `sif_file`: `/home/cyoko/agentic_system_for_modelling/runs/orchestrator/topology-round4/eml4alk-v1-round4.sif`
- `parent_manifest`: `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/a04af94a-5f64-4857-913d-6d4ca69d2626/Network.sif.lineage.json`
- `derived_from`: `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/a04af94a-5f64-4857-913d-6d4ca69d2626/Network.sif`
- `verbosity`: `summary`

Server result, verbatim:

> SIF imported: nodes=38 edges=116; explicit nodes added=0; connection completion not performed. Network created: session=81cb64aa-9188-4aa3-b5ce-8257ac6c2209 nodes=38 edges=116.

### Effective inference policies

None were exercised. With an empty seed list the server ran no `complete_connection`,
so the declared defaults were recorded but had no effect on topology:

| Parameter | Effective value | Exercised? |
|---|---|---|
| path_policy | `one_shortest` (tool default) | no |
| reuse_policy | `discovered_paths` (tool default) | no |
| max_len | `2` (tool default) | no |
| only_signed | `true` (tool default) | no |
| consensus | `true` (tool default) | no |
| database | `omnipath` (tool default) | no — import only |

`set_default_params` was not called. No connection strategy, seed gene or connection
completion was run at any point.

## 3. Step 2 — pre-mutation inspection (state 0)

`status`: node_count 38, interaction_count 116, network_id
`2874b546-5701-494c-b398-1213866608fd`, state_id `0`, database_name OmniPath.

### Provenance finding: per-edge provenance SURVIVED the import, it was NOT flattened

| origin | edges | what they are |
|---|---|---|
| `resource` | 112 | OmniPath-derived edges, database references retained |
| `manual` | 2 | `EML4 stimulation ALK`, `HSP90AA1 stimulation EML4` (decision-18 additions) |
| `import` | 2 | `EML4_V3_MT_association stimulation NEK9`, `NEK7 stimulation MT_stabilization` |
| **total** | **116** | |

Database `references` strings are intact and NOT collapsed to "SIF file". That string
occurs exactly twice, only on the two genuinely new `origin: import` edges that never
had a database record — the correct value for them.

Verified examples, live from the server:

- `ALK -> STAT3`: `original.database_name = "OmniPath"`, `references = "KEA:11294897;KEA:12244095;...;KEA:15592455"` (26 source:PMID tokens).
- `ALK -> GRB2`: `origin resource`, original effect `undefined`, references `ProtMapper:20554525;SPIKE_LC:17145710;SIGNOR:20554525`, and its prior round-3 manual `set_effect` edit (state_id 4, undefined -> stimulation) preserved in full with rationale, summary, pmids `["20554525","33848463","39488530"]` and the `ALK__GRB2.md` citation.
- `EML4 -> ALK`: `origin manual`, references `17625570;18593892;25740311;32300555;40875402;33976114;41556582`, full prior edit record retained.
- `EML4_V3_MT_association -> NEK9` and `NEK7 -> MT_stabilization`: `origin import`, `database_name: null`, `references: "SIF file"`, each carrying a preserved manual `add` edit record with decision-20 rationale and PMIDs (6 and 3 respectively).

Conclusion: edge-level origin, original effect, original database references and the
complete prior edit/evidence chain all round-tripped through the derivative SIF. The
only provenance limitation is intrinsic — the two brand-new non-gene edges have no
database reference string.

## 4. Step 3 — `edit_interactions`, one atomic batch of 4 records

Called with `expected_network_id=2874b546-5701-494c-b398-1213866608fd` and
`expected_state_id=0`. Rationales, summaries, PMIDs and citations were used verbatim as
supplied; nothing was invented, strengthened or completed.

Result: `changed: true`, `previous_state_id: 0`, `state_id: 1`, `unchanged_count: 0`.

| # | operation | canonical source | canonical target | before_effect | after_effect | origin | edit_origin |
|---|---|---|---|---|---|---|---|
| 1 | set_effect | P27361 (MAPK3) | Q02750 (MAP2K1) | stimulation | inhibition | resource | manual |
| 2 | set_effect | P23443 (RPS6KB1) | P42336 (PIK3CA) | stimulation | inhibition | resource | manual |
| 3 | set_effect | P28482 (MAPK1) | P46527 (CDKN1B) | stimulation | inhibition | resource | manual |
| 4 | add | Q9HC35 (EML4) | Q8TD19 (NEK9) | null | stimulation | manual | manual |

History URI:
`neko://session/81cb64aa-9188-4aa3-b5ce-8257ac6c2209/history/2874b546-5701-494c-b398-1213866608fd/1`

All three sign flips were real corrections (each returned `before_effect: stimulation`).
The `EML4 -> NEK9` add had no pre-existing edge. Both endpoints of every record already
existed, so no node was created and no connection tool was run to make an edit fit.

Provenance tags per edit: edits 1-3 `literature-derived` (decision 22), citing their
respective reports under `evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/`;
edit 4 `manual-literature` (decision 20), PMIDs 32184261, 39682703, 38458397, 25740311,
34661367, citing `candidates/EML4__NEK9.md`.

Post-edit `status`: node_count 38, interaction_count 117, state_id 1.

## 5. Step 4 — SIF export and verification

`export_network(format='sif')` returned:

- SIF: `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/81cb64aa-9188-4aa3-b5ce-8257ac6c2209/Network.sif` (173,861 bytes)
- History companion (`curation_file`): `.../Network.096b22be83d1430db3187b1a14974012.history.json` (746,998 bytes)
- `renamed_nodes: []`, `duplicate_rules_removed: []` — no node relabelled, no rule dropped, so the two non-gene node names survived export unchanged.

### 5.1 Specialist verification was HAND-PERFORMED, not script output

The specialist could not run `verify_topology.py`: this subagent had no shell, Bash or
code-execution tool, and no hashing tool was reachable. Instead it read the script for
its exact semantics, extracted all 117 non-comment edge lines from the exported SIF with
Grep, read all 117 triples from `target-edges-v3.json`, and compared pair-by-pair
including effects, duplicates and node sets. Hand-computed outcome:

```
intended 117 edges; actual 117 edges
missing 0; unexpected 0; sign-mismatched 0
RESULT: MATCH   (hand-computed by the specialist, NOT script output)
```

Supporting detail: every data line is exactly three tab-separated fields, no duplicate
(source,target) pair exists, and the edge-derived node set is identical in both
directions at 38 nodes — equal to the server's `node_count: 38`. The only difference
between the files is ordering. The three flipped edges appear with their new signs and
`EML4 stimulation NEK9` is present.

### 5.2 Authoritative verification run — performed by the ORCHESTRATOR

The orchestrator subsequently ran the script itself. That run, not the specialist's
manual comparison, is the gate record:

```
intended 117 edges; actual 117 edges
missing 0; unexpected 0; sign-mismatched 0
RESULT: MATCH
```

exit status 0. Exported SIF sha256, orchestrator-computed:
`dc221133910444cd03046fc51478d64089fe766b2f0f2fae3e6ce5f4c46148c0`.

Attribution is deliberate: the script execution and the digest are the orchestrator's
work, performed after the specialist invocation ended. The specialist neither ran the
script nor computed any hash.

## 6. Topology changes made, and under whose authority

1. Import of the pre-built documented derivative SIF, embodying 138 edge removals and
   the 2 new manual non-gene nodes (decisions 19-21). Produces state 0.
2. The 4-record `edit_interactions` batch — 3 sign flips (decision 22) and 1
   manual-literature edge (decision 20). State 0 -> state 1.

Nothing else was mutated.

## 7. Exports performed and not performed

- Performed: SIF export only (routine working artifact).
- NOT performed: no BNET export, no `export_neko_handoff`, no `export_biomass_handoff`,
  no history export. These remain pending orchestrator sign-off.
- Also not performed, per instruction: no deletion of any session or artifact, no
  connection completion or strategy, no seed genes added, no `reset_network`, no
  history navigation, no removal of any interaction or gene.

## 8. Flagged workflow recommendations NOT acted on

- The `neko-workflow` standard sequence recommends `remove_bimodal_interactions()`,
  `remove_undefined_interactions()` and an `analyze_connectivity()` audit before export.
  None were run: not instructed, and all are mutating except the audit, which was also
  skipped because the instruction was "apply exactly the steps below and nothing else".
  Consequence: connectivity and bimodal/undefined status for state 1 were unverified by
  the specialist. (Orchestrator note: both were subsequently derived from the exported
  SIF — 0 bimodal, 0 undefined, 1 weak component — and saved as
  `runs/orchestrator/topology-round4/structure-check.txt`.)
- The two non-gene node names are authorized but are not gene symbols; `export_network`
  reported no renames, so they will reach BNET sanitization as-is. The BNET name mapping
  should be reviewed deliberately rather than discovered at export time.

## 9. Rejected alternatives

- Did not retry or split the edit batch (it succeeded first time; had it failed, the
  instruction was to report the exact error and stop).
- Did not substitute `sif_text` for `sif_file` — the workflow skill forbids the text
  route, which would make transcribed text the recorded source.
- Did not fabricate the verification script's output or a plausible-looking sha256.

## 10. Literature evidence queue

Empty from the specialist side. No new candidate edge, unresolved sign or unreviewed
interaction was created or discovered; all four edits consumed existing evidence
reports.

## 11. Uncertainties and warnings

1. The specialist's step-4 verification was hand-performed, not script output (5.1); the
   authoritative run and the sha256 are the orchestrator's (5.2).
2. The specialist did not verify the input SIF's sha256 against the stated
   `94b78e0d424dbeeae7a6a8ab01ddbd5107d62a47922db997b4def8c77d35edb4`.
3. Bimodal/undefined/connectivity status was unknown to the specialist (see 8).
4. Successful execution is not evidence of scientific validity. State 1 carries no
   approval; the three sign flips and the new manual edge change downstream dynamics.
5. The invocation's captured `final_report.md` is a one-line stub; this file supersedes
   it as the specialist record.

## 12. Important paths

| Artifact | Path |
|---|---|
| Exported SIF (state 1) | `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/81cb64aa-9188-4aa3-b5ce-8257ac6c2209/Network.sif` |
| Repository copy with hashes | `runs/orchestrator/topology-round4/state1/` |
| History companion (`curation_file`) | `.../Network.096b22be83d1430db3187b1a14974012.history.json` |
| Source derivative SIF (input) | `runs/orchestrator/topology-round4/eml4alk-v1-round4.sif` |
| Parent lineage sidecar | `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/a04af94a-5f64-4857-913d-6d4ca69d2626/Network.sif.lineage.json` |
| Intended edge list | `runs/orchestrator/rule-design/target-edges-v3.json` |

## 13. Recommended next decision

Register state 1 as the active topology (done), then decide whether to dispatch a
read-only bimodal/undefined/connectivity audit before opening the BNET and
typed-handoff approval. BNET export and `export_neko_handoff` stay blocked until an
explicit instruction names this session and state as reviewed and approved.
