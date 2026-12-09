# Readout definitions — proposal for the Boolean-dynamics stage

Date: 2026-11-13. Orchestrator-authored. **Proposal only.** No MaBoSS session exists.
Readouts are created at the Boolean-dynamics stage with
`edit_maboss_readouts(add / set_rule)`, each with an explicit rule, rate_up, rate_down
and initial_probability_on, and each carries the `readout` provenance tag. Rates and
initial probabilities are **hypotheses requiring researcher approval** before use.

MODEL_SPEC declares four readouts. One of them is not a summary node.

## 1. Survival signalling — NOT a summary node

MODEL_SPEC lists it as "pathway-activity nodes: activity of ERK, AKT and STAT3
themselves". No readout node is created. It is read directly off the core nodes
`MAPK1`, `MAPK3`, `AKT1` and `STAT3`. Nothing to define.

## 2. Proliferation

```
Proliferation = CCND1 & !CASP3
```

- **Inputs:** `CCND1` (cyclin D1, the G1/S driver in this model) and `CASP3`, used only
  as a commitment gate.
- **Meaning:** cell-cycle progression, scored only in a cell not committed to apoptosis.
- **Why the `!CASP3` gate:** without it, Proliferation and Apoptosis are **not**
  mutually exclusive — a counterexample is `STAT3` ON (so `CCND1` ON) together with
  `BCL2L11` ON and `BCL2` OFF (so `CASP3` ON). The gate is an **imposed modelling
  convention** encoding the commitment semantics of the readout, not a derived property
  of the network, and it is recorded as such. Note `CCND1` already carries `& !CDKN1B`
  in its own rule, so a separate p27 term in the readout would be redundant.

## 3. Apoptosis

```
Apoptosis = CASP3
```

- **Inputs:** `CASP3` only.
- **Meaning:** commitment to cell death. The model has no execution phase: the
  caspase-3 back-edges onto AKT1, BAD, BCL2 and MCL1 were removed as execution-phase
  events (decision 24), so `CASP3` denotes commitment, not completed execution.

## 4. EMT / migration

```
EMT_migration = MT_stabilization
```

- **Inputs:** `MT_stabilization` only.
- **Meaning:** mesenchymal morphology and migratory capacity.
- **Note:** `MT_stabilization`, `KIF11` and `NEK7` are logically identical in this
  topology (`MT_stabilization = NEK7`, `KIF11 = NEK7`), so reading any of them gives the
  same value. This is the Eg5-bypass consequence recorded as scientific review finding
  F5. In V1 this readout is OFF by construction, because `NEK9 = EML4 &
  EML4_V3_MT_association` and the variant input is OFF.

## Exclusivity

Established by exhaustive enumeration over the readouts' direct regulators
(`readout_exclusivity.py`, output `readout-exclusivity-output.txt`). This is a logic
check, **not** a `scripts/validate` result — that tool accepts 1-25 nodes and this model
has 38, so the supported validator cannot be run on it.

| Pair | Result |
|---|---|
| Proliferation + Apoptosis | **exclusive**, proved by enumeration, given the `!CASP3` gate |
| Proliferation + EMT_migration | **not exclusive**, and intentionally so — a migrating cell may proliferate |
| Apoptosis + EMT_migration | **not exclusive** — counterexample `BCL2L11` ON, `BCL2` OFF, `NEK7` ON |

Each readout is independently reachable (none is vacuously false).

**Caveat required by CLAUDE.md:** this proves exclusivity of the *evaluated functions*
over all assignments of the direct regulators. It does **not** prove that asynchronous
readout-node values are exclusive during lagged updates — a readout node with its own
transition rates can briefly lag the core state. Co-occurrence probability must be
measured at the MaBoSS stage before any claim of exclusive simulated readout states.

## Assumptions introduced by these definitions

1. **Cyclin D1 activity stands for proliferation.** No S-phase, replication or
   cell-cycle-engine nodes are modelled, so `CCND1` is a proxy for G1/S commitment.
2. **The `!CASP3` gate on Proliferation is imposed, not derived.** It makes the two
   phenotypic readouts mutually exclusive by construction.
3. **Caspase-3 activity stands for apoptotic commitment**, with no execution phase.
4. **Microtubule stabilisation stands for the whole EMT/migration phenotype**, and is
   logically identical to NEK7 activity and to Eg5 in this topology.
5. Rates and initial probabilities are **not** set here. `rate_up`/`rate_down` default
   to the model's standard unless the researcher approves explicit values;
   `initial_probability_on` should be 0 for all three readouts so that activity is
   driven by the core network rather than by the initial condition.
