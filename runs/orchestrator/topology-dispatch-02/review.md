# Network-curator dispatch 02 — orchestrator verification record

Date: 2026-10-28. Orchestrator-authored. Records verification of the specialist
handback; it approves nothing and accepts no topology.

## Identity

- NeKo session: `21c26abe-b315-45e0-b6ad-7c1c1018bfe6`
- network_id: `5cccb421-7d82-4f76-8cb8-1656d5b27ed9`; states 0 (root) and 1 (seed build,
  current, gene-only). Database recorded: OmniPath (no release/snapshot fingerprint).
- Task: `runs/orchestrator/topology-dispatch-02/task.txt`
  (sha256 `1ef889616e45eb6c2b348094c2855ba77f78b13f93ec76ec1fb64544b6991504`).
- Invocation capture (registered in `runs/index.json`):
  `runs/network-curator/21c26abe-b315-45e0-b6ad-7c1c1018bfe6/invocation/ab9647da7e7cc01bb/`.
  `final_report.md` there is the specialist's complete report (see "Report file" below).
- Registry: row added with Status `active`, Handoff `pending`. Not accepted.

## Verification performed (read-only)

| Claim | Check | Result |
|---|---|---|
| Build policies | `create_network` input in `tool_calls.json` | omnipath, only_signed=False, consensus=True, max_len=2, one_shortest, discovered_paths; 37 seeds — matches decisions 7 and 9 |
| 118 nodes / 2193 edges | `status` result + independent SIF parse | match |
| Effect split | independent SIF parse | stimulation 1152, inhibition 323, undefined 590, bimodal 128 — match |
| 0 seeds missing | independent SIF parse | match |
| 849 edges with no seed endpoint | independent SIF parse | match |
| ALK 4 in / 13 out, EML4 sink with 3 inputs, KIF11 sink, HSP90AA1 links | independent SIF parse | match |
| NEK9 inputs | independent SIF parse | **correction**: CDK1, PLK1 (stimulation) and also NEK6, NEK7 (undefined); handback said only CDK1/PLK1 |
| add_nodes refused | `tool_calls.json` call 32, verbatim error | `Added 0/2 genes ... Condensate_assembly: rejected by the resource database; MT_stabilization: rejected by the resource database`; state unchanged (1) |
| No other mutation | tool list | only create_session, create_network, the refused add_nodes; rest read-only + SIF review export |

`create_network` reports "Seed construction with connection completion": the build itself
runs connection completion, which is why the graph is dense (average degree ~37).

## Server artifacts (not copied into the repository; review working files, not a handoff)

Directory `~/.cache/mcp-biomodelling/artifacts/NeKo/21c26abe-b315-45e0-b6ad-7c1c1018bfe6/`:

| File | sha256 |
|---|---|
| Network.sif | a9f4df98b0fbb837ff7bfc7b0dc05061f819750beba696bc1354d31ccb7e1a83 |
| Network.c2d5b4afe2324c7fbb6da5ad8acad64a.history.json | 77a7e46c6a45a3455f0c93d6f69f16e137d05f079f093d97b7938e6360e38a31 |
| Network.sif.neko.json | a14088eeea2e5b8318c2ae90cee909b559dbbf18573240ea97a9b84bf29ccf86 |
| Network.sif.lineage.json | beca640b55320051ceb392305b472d90f7c931c3e7a75d4e2d0cb6af4e460c94 |
| session_meta.json | 5c34745e0a66603239fe81e37286727c83b2d639122bd86622a31fb29de7ee53 |

## Infrastructure findings

1. **Report file blocked by the client, not by the project guard.** The guarded Write
   to `runs/network-curator/<session>/report.md` returned
   `<tool_use_error>Subagents should return findings as text, not write report files.`
   This string exists nowhere in the project; it is a Claude Code client restriction on
   subagent report writes. The project design (specialist writes immutable report.md)
   is currently not achievable in this client. The full report is preserved verbatim in
   the invocation capture's `final_report.md`. The orchestrator did not author a
   report.md in the specialist's directory.
2. **Stop-hook recording failed for this and the probe invocation** with
   `transcript changed while recording` (hook fired while the handback was still being
   appended). Source transcripts were hashed
   (`source-transcripts.sha256`) and the supported recorder was retried explicitly with
   `recorder-payload-*.json`; both succeeded.

## Decisions returned to the researcher

1. Representation of `Condensate_assembly` / `MT_stabilization` (decision 8 cannot be
   executed via `add_nodes`).
2. Whether the dense 2193-edge candidate goes forward or a reduced-density comparison
   build is run first (curator proposal P1).
3. The important-reactions subset for literature review.
4. Handling of the four flagged incoming ALK edges W1–W4 (A9).
