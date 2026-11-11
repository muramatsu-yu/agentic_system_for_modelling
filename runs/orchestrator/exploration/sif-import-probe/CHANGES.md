# SIF import feasibility fixture — technical, NOT a model input

Purpose: test whether NeKo's SIF import (`create_network(sif_file=...)`) accepts the
non-gene node labels `Condensate_assembly` and `MT_stabilization`. Authorized by
decision 10 (exploratory technical comparisons, researcher, 2026-10-28).

- **Base path + SHA256:** none. New hand-written fixture, not derived from any
  database export or model file.
- **Ordered exact content** (tab-separated `source effect target`):
  1. `EML4 stimulation Condensate_assembly`
  2. `Condensate_assembly stimulation GRB2`
  3. `GRB2 stimulation SOS1`
  4. `EML4 stimulation MT_stabilization`
  5. `MT_stabilization stimulation NEK9`
  6. `NEK9 stimulation NEK7`
- **Evidence + supporting PMIDs:** none. The edges and signs are placeholders chosen
  only to give each manual node one input and one output. They make **no biological
  claim**, carry no provenance tag, and must never be imported into a candidate or
  accepted model. Decision 8 still requires a dedicated evidence report per node/edge.
- **Authorization:** decision 10 (exploratory only; never promoted).
- **Output path + SHA256:** `runs/orchestrator/exploration/sif-import-probe/fixture.sif`,
  `e2061f1c5344ee26e7368980843e487215dc4716d0e2b4e24730b5ddfd77b87f`.
- **Reproduction:** the six lines above, tab-separated, newline-terminated, no header.
