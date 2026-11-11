# Edited-derivative SIF import fixture — technical, NOT a model input

Purpose: test whether NeKo can import an **edited derivative** of a NeKo-exported SIF
(database edges plus label-only manual nodes) with lineage (`parent_manifest`,
`derived_from`), i.e. the route a real model with `Condensate_assembly` /
`MT_stabilization` would need, given that `add_nodes` refuses them and in-memory NeKo
sessions do not survive a dispatch. Authorized by decision 10 (exploratory only).

- **Base path + SHA256:**
  `/home/cyoko/.cache/mcp-biomodelling/artifacts/NeKo/025c0396-58db-4c89-9821-144a5b7d5880/Network.sif`,
  `8b84b3330a1051fbcf6c718290af0a08490e9df69b048b76e68ad026efca9783`
  (exploratory max_len=1 build; lineage sidecar `Network.sif.lineage.json` alongside).
- **Ordered exact edits:** append four lines after the final line (base ends in a
  newline; no base line changed):
  1. `EML4	stimulation	Condensate_assembly`
  2. `Condensate_assembly	stimulation	GRB2`
  3. `EML4	stimulation	MT_stabilization`
  4. `MT_stabilization	stimulation	NEK9`
- **Evidence + supporting PMIDs:** none. Placeholder edges with **no biological
  claim**; never to be used in a candidate or accepted model. Decision 8 still requires
  a dedicated evidence report per manual node and edge.
- **Authorization:** decision 10.
- **Output path + SHA256:**
  `runs/orchestrator/exploration/sif-derivative-probe/derivative.sif`,
  `1e7c9d60c83ffb46dea7a65513d4fc7b918d6efade5c17e0e21e9e96b7b88c77`.
- **Reproduction:** `cp <base> derivative.sif` then append the four tab-separated
  lines above; patch in `derivative.patch` (`diff` output: lines 979-982 added).
