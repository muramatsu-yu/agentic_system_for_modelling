# Proposed rule set and screening findings — proposal only, nothing applied

Date: 2026-11-11. Orchestrator-authored. No MaBoSS session exists; no rule has been
written to any model. Rules are authored at the Boolean-dynamics stage by the
specialist after researcher approval. Everything here is a design proposal.

Files: `target-edges.json` (135 edges, 39 nodes, from the approved disposition plus the
decision-20 NEK edges), `make_rules.py` → `proposed-rules.txt`, `screen.py` →
`screen-output.txt`, `akt-diagnosis.txt`.

## Correction to the earlier rule-design note

`RULE-DESIGN-NOTE.md` prescribed AND-gating every edge a reviewer called
"amplifying/permissive, never sufficient alone". **That prescription was wrong and is
withdrawn.** "Not sufficient alone" does not mean "necessary"; an AND conjunct asserts
necessity. Mechanically AND-gating these edges deadlocks every positive loop they sit
in, permanently OFF:

- `SOS1 = GRB2 & HRAS & PLCG1 & ...` with `HRAS = SOS1` makes SOS1 and HRAS mutually
  required, so neither can ever switch on and the whole RAS/MAPK cascade is dead.
- `EGFR = EGF & ERBB2 & ...` with `ERBB2 = (EGFR | NRG1) & ...` makes EGF stimulation
  unable to switch EGFR on.

Verified by enumeration. The corrected treatment distinguishes three classes:

| Class | Treatment | Edges |
|---|---|---|
| **Necessary cofactor** | AND conjunct | `HSP90AA1 ->` EML4, AKT1, EGFR, ERBB2, RAF1 (chaperone loss degrades the client) |
| **Amplifying, not necessary** | contributes nothing representable in Boolean; dropped from the rule | `HRAS -> SOS1`, `PLCG1 -> SOS1`, `MTOR -> AKT1`, `ERBB2 -> EGFR`, `JAK2 -> EGFR`, `MYC -> HSP90AA1` |
| **Attenuating inhibitor** | dampens but cannot switch off; dropped from the rule | `GRB2 -| STAT3`, `CCND1 -| STAT3`, `MAPK1 -| JAK2`, `MAPK3 -| JAK2` |

Dropping the amplifying edges breaks the latch more cleanly than AND-gating did, since
it removes their influence entirely rather than inverting it.

**Consequence needing a decision:** those 10 edges are then present in the topology but
have no effect on any rule. Either they should also be removed from the topology (10
further removals), or the model should carry them with an explicit note that Boolean
logic cannot represent amplification or attenuation. Leaving them in the SIF while
absent from the rules would be incoherent.

## Screening results

`screen.py` iterates the proposed rules synchronously from an all-OFF start with inputs
clamped. This is **proposal screening, not a MaBoSS simulation and not a validator
result**; no output of it may enter VALIDATION_PLAN.

What behaves correctly:

- **ALK TKI** (ALK clamped OFF) reaches a clean fixed point: the whole cascade OFF,
  `EML4` still ON (the fusion protein persists, only the kinase is inhibited — exactly
  what decision 21 intends) and `CDKN1B`/p27 ON, i.e. arrest.
- **HSP90 inhibition** switches everything off including EML4, as H2 predicts.
- **V3 sibling** (`EML4_V3_MT_association` ON) activates NEK9, NEK7, KIF11 and
  `MT_stabilization` while V1 leaves them OFF — H3 behaves as designed, and the axis is
  unaffected by ALK TKI, as the evidence requires.
- **ALK TKI + EGF** partially restores ERK, STAT3, MYC and CCND1, consistent with A4.
- ERK oscillates, as decision 17 anticipated from the nested ERK feedbacks.

## Blocking defects found

These must be resolved before the topology is applied or approved.

**1. The PI3K/AKT/mTOR arm never activates, in any condition.** `AKT1` is stable OFF at
baseline, under TKI, and under EGF, whether PTEN is ON or OFF. Two causes compound:

- `PTEN -| PIK3CA` as a hard negation means that with PTEN intact (`PTEN = 1`) PIK3CA
  can never switch on, so AKT and mTOR are dead. But EML4-ALK demonstrably activates
  AKT in PTEN-intact cells, so this encoding is wrong as biology.
- `CASP3 -| AKT1` (database-default, 9 references) compounds it: CASP3 oscillates ON at
  baseline and holds AKT1 down even when PTEN is OFF.

Diagnosis table in `akt-diagnosis.txt`. Dropping `CASP3 -| AKT1` alone is not enough
with PTEN ON; dropping both `CASP3 -| AKT1` and `PTEN -| AKT1` is still not enough,
because `PTEN -| PIK3CA` alone suffices to kill the arm.

Options for the researcher:
 (a) Model the baseline with `PTEN = OFF`, documenting that the model represents a
     PI3K-signalling-competent cell; PTEN-intact then becomes the perturbation.
 (b) Keep PTEN ON and drop `PTEN -| PIK3CA` and `PTEN -| AKT1` from the rules,
     reducing PTEN to a perturbation-only node (and then also removing those edges).
 (c) Introduce a `PIP3` node so that PTEN acts on the lipid rather than on the kinase.
     This is a new node and therefore a topology change with its own evidence.
 (d) Treat PTEN's inhibition as dose-like and therefore outside Boolean scope, as with
     the amplifying edges above.
Note that PTEN dephosphorylates PIP3, not PI3K itself, so `PTEN -| PIK3CA` is arguably
mis-specified regardless of the dynamics; option (c) is the mechanistically faithful fix.

**2. Apoptosis is engaged in the untreated baseline.** `BCL2L11` (BIM) and `CASP3`
oscillate ON in the untreated oncogene-driven condition, and `BCL2`/`MCL1` are OFF.
This follows partly from defect 1 — with AKT1 dead there is no survival input to MCL1 or
to BIM repression — and partly from `MYC -> BCL2L11` plus `MYC -| BCL2` driving BIM up
whenever MYC is on. An untreated ALK-driven cell should not be apoptotic. This is likely
to resolve once defect 1 is fixed, but must be re-screened rather than assumed.

**3. Seven retained edges still have no linked reference**: `MAP2K1 -| SOS1`,
`MAPK1 -> CCND1`, `MAPK3 -> CCND1`, `AKT1 -> MCL1`, `RPS6KB1 -> MYC`,
`CASP3 -> BCL2L11`, `BCL2L11 -> CASP3`. They were never flagged, so the researcher's
"remove the unreferenced ones" instruction did not reach them. Most are canonical and
should stay. **`MAP2K1 -| SOS1` is the exception worth removing**: it has no reference
and duplicates the short, documented path `MAP2K1 -> MAPK1 -| SOS1`, which decision 17
already applied, so it is a duplicate under the standing shortcut policy.

## Caveat on the shortcut test itself

Re-running the structural duplicate test over **all** retained edges reports that 106 of
135 "duplicate" some same-sign path, including obviously direct, heavily referenced
edges such as `GRB2 -> SOS1` (189 references) via a six-step detour. In a dense cyclic
network almost any edge has some same-sign path, so **the structural test is necessary
but nowhere near sufficient**. The 75 shortcut removals remain sound because they were
*first* triaged semantically as pathway-summary edges (receptor or upstream kinase wired
straight to a distal effector) and the duplicated path found in each case was the short,
canonical mechanism. The policy must not be applied mechanically to other edges on the
structural test alone. `MAP2K1 -| SOS1` above is proposed on the semantic criterion plus
zero references, not on the structural test alone.

## Proposed rules (current draft)

See `proposed-rules.txt`. Inputs are `EGF`, `NRG1`, `PTEN`, `EML4_V3_MT_association` and
`HSP90AA1`. `HSP90AA1` is proposed as a **constant input**: keeping `MYC -> HSP90AA1`
would let ALK TKI switch HSP90 off through MYC and so degrade EML4, making the
"EML4 ON, ALK OFF" TKI state unreachable and contradicting decision 21. That is one
further removal to confirm.

Readouts (Proliferation, Apoptosis, Survival signalling, EMT/migration) are **not**
defined here; they are `readout` summary nodes for the MaBoSS stage, each needing an
explicit rule, rates, initial probability and an exclusivity argument.
