# Rule-design consequence of the audit (for the Boolean stage, not a topology change)

Date: 2026-11-11. Orchestrator-authored. Proposal only.

The topology edits alone do **not** restore input dependence. Indicative structural
check on the full proposed edit set (`latch3.py`, output `latch3-output.txt`; greatest
fixed point of the activator-only OR network with EGF, NRG1 and ALK clamped OFF — not a
simulation, not a validator result):

| Rule treatment | Self-sustaining nodes with all inputs OFF |
|---|---|
| Naive OR: every activator sufficient | 29 of 37 |
| Permissive and HSP90-client edges AND-gated | 3 (BAD, BCL2L11, CASP3) |

So the remaining latch is a **rule-design** problem, not a topology problem, and the
fix is already specified by the reviews rather than invented here. The positive cycles
that survive under naive OR are exactly:

| Surviving cycle | Edge the reviewers marked permissive |
|---|---|
| AKT1 ↔ MTOR | MTOR → AKT1 (mTORC2; also needs PI3K/PDK1) |
| EGFR ↔ ERBB2 | ERBB2 → EGFR (needs a ligand-bound partner) |
| EGFR ↔ JAK2, via ERBB2/ERBB3 | JAK2 → EGFR (JAK2 has no independent cytokine input here) |
| HRAS ↔ SOS1 | HRAS → SOS1 (allosteric; needs GRB2 recruitment) |
| AKT1/EGFR/ERBB2/STAT3 → MYC → HSP90AA1 → … | MYC → HSP90AA1, plus the HSP90 client edges |
| BAD ↔ CASP3, BCL2L11 ↔ CASP3 | apoptosis-commitment feedback; plausible, keep |

Prescription for the rule stage, each traceable to a dedicated report:

1. Write every edge listed as "amplifying/permissive, never sufficient" as an **AND
   conjunct**, never as an OR term: `HRAS → SOS1`, `MTOR → AKT1`, `ERBB2 → EGFR`,
   `JAK2 → EGFR`, `PLCG1 → SOS1`, `MYC → HSP90AA1`, `GRB2 ⊣ STAT3`, `MAPK1/3 ⊣ JAK2`,
   `CCND1 ⊣ STAT3`.
2. Treat the HSP90AA1 client edges (→ EML4, AKT1, EGFR, ERBB2, RAF1) as permissive
   conjuncts. HSP90AA1 is close to a constant input once its spurious activators are
   removed, which keeps HSP90-inhibitor perturbation simulable as HSP90AA1 OFF.
3. `EGFR → ERBB2` is the one reviewed edge usable as a sufficient term, and only once
   EGFR is ligand-activated.
4. The BAD/BCL2L11/CASP3 latch is an apoptosis-commitment loop and is plausible; it
   should be examined at the MaBoSS stage rather than removed from the topology.

This note records a design constraint. It is not an approval to write rules, and no
rule exists until the MaBoSS stage with researcher sign-off.
