# Round 5 — researcher decisions applied, and one new inconsistency

Date: 2026-11-13. Orchestrator-authored. **Nothing applied to the NeKo session**, which
remains at `81cb64aa-9188-4aa3-b5ce-8257ac6c2209` state 1 (38 nodes, 117 edges).

## Researcher decisions of 2026-11-13, as applied to the records and the rule set

| # | Decision | Status |
|---|---|---|
| 1 | PLCG1 terminal node accepted as-is | recorded in ASSUMPTIONS "Accepted structural features" |
| 2 | Persist the curator report | written to `runs/network-curator/81cb64aa-.../report.md` with its authorship chain stated |
| 3 | NEK nodes denote active states; check MT_stabilization redundancy | done; see below |
| 4 | HSP90AA1 as an input, no latch; `MYC → HSP90AA1` documented as omitted | rules and records updated |
| 5 | `RPS6KB1 ⊣ PIK3CA` removed as graded attenuation, documented | rules and records updated |

### Decision 3 outcome: the conjunction IS redundant

Mechanism review `evidence/reports/025c0396-…/candidates/EML4_V3_MT_association__NEK7_active.md`
(context-dependent, medium):

- Microtubule association controls **localization, not activation**. NEK9 activates via
  CDK1/PLK1 and autophosphorylation; NEK7 via NEK9-CTD binding releasing Y97
  autoinhibition. The V3 displacement experiments measured co-localization, complex
  dissociation and phenotype — never catalytic activity.
- Constitutively active NEK7 (Y97A) elongates cells **with no fusion present**, and the
  cells stay elongated when microtubule-binding-deficient V3 is co-expressed.
  Kinase-dead NEK7 (D179N) fails even with wild-type V3.
- An important correction to an earlier reading: the "microtubule-dependence" reported
  by O'Regan means dependence on an **intact microtubule cytoskeleton**, which holds in
  V1 as well, not on V3-specific microtubule association.

**Adopted rule: `MT_stabilization = NEK7`.** Adding `& EML4_V3_MT_association` would
duplicate a condition already imposed upstream (`NEK9 = EML4 & EML4_V3_MT_association`)
and would wrongly zero out any constitutively-active-NEK perturbation. No new edge.

Caveat recorded in DATA_DICTIONARY: the "active kinase" reading of NEK9/NEK7 is
**partly** supported — in V3 cells only recruitment, siRNA/kinase-dead dependence and
Eg5-S1033 rescue were measured, not catalytic activity.

## New inconsistency found by re-screening: EGF suppressed ERK

Removing `RPS6KB1 ⊣ PIK3CA` (decision 5, correct on evidence) **unmasked a pre-existing
fault**. In the v4 rule set, EGF stimulation settled to a fixed point with **AKT ON and
ERK permanently OFF** — EGF switching ERK off, which is plainly wrong.

Cause, confirmed by targeted test (`akt-erk-diagnosis.txt`): `AKT1 ⊣ RAF1` and
`AKT1 ⊣ BRAF` are encoded as hard, sufficient negations. With PTEN gone (d24) and the
S6K1 brake now removed, AKT can sit stably ON and permanently shuts down RAF→MEK→ERK.
The S6K1 feedback had been masking this by keeping AKT oscillating. Dropping just those
two edges restores ERK.

This also breaks assumption A4: the TKI+EGF rescue became PI3K-only, whereas A4 cites
bypass through **both** ERK1/2 and AKT (PMID 22553343).

### Evidence on those two edges

Re-reviewed on strength, not existence or sign (existence and the Ser259 mechanism were
already established and are not disputed):

| Edge | Report | Verdict | Boolean role | Concurrent high ERK |
|---|---|---|---|---|
| `AKT1 ⊣ RAF1` | `AKT1__RAF1.r2.md` (supersedes `AKT1__RAF1.md`) | context-dependent, medium | **graded/attenuating** | no |
| `AKT1 ⊣ BRAF` | `AKT1__BRAF.md` | context-dependent, low | **graded/attenuating** | no |

Decisive evidence for RAF1: a dose titration in MCF-7 cells where only **high-dose**
IGF-I activated AKT fast and strongly enough to suppress RAF via Ser259, while low-dose
IGF-I stayed fully mitogenic and never triggered the crosstalk — an explicit activation
threshold, which a two-state node cannot represent. Reinforced by EGF-stimulated NSCLC
and epithelial cells showing sustained **concurrent** ERK and AKT.

For BRAF: SGK inhibits B-Raf measurably more strongly than AKT does, AKT prefers FKHR,
the effect is multi-site and progressive, and the B-Raf-unique site is mainly a PKA site
in vivo — so AKT is at best a partial, shared modulator.

No ALK-fusion or lung-adenocarcinoma evidence exists for either edge.

Both reviewers recommend **remove as graded attenuation**, which is the class already
applied to `RPS6KB1 ⊣ PIK3CA`, `GRB2 ⊣ STAT3`, `CCND1 ⊣ STAT3` and `MAPK1/3 ⊣ JAK2`.

**This is a researcher decision and has NOT been applied**: `AKT1 ⊣ RAF1` is one of the
six core negative feedbacks explicitly approved under decision 17, so removing it
supersedes part of that decision.

## Candidate edge sets prepared (none applied)

| Set | Edges | Content |
|---|---|---|
| v3 | 117 | current NeKo state 1 |
| v4 | 115 | v3 minus `MYC → HSP90AA1` and `RPS6KB1 ⊣ PIK3CA` (decisions 4 and 5) |
| v5 | 113 | v4 minus `AKT1 ⊣ RAF1` and `AKT1 ⊣ BRAF` (**pending researcher decision**) |

Both v4 and v5 keep 38 nodes and one weak component. v5: 81 stimulation, 32 inhibition.
In both, `HSP90AA1` joins `EGF`, `NRG1` and `EML4_V3_MT_association` as an input with no
incoming edges.

## Behaviour under v5 (proposal screening only — not a simulation, not a validator result)

| Condition | Result |
|---|---|
| V1 untreated | surviving and proliferating: ERK and PI3K/AKT active, BCL2 on, apoptosis off, MYC/CCND1 on |
| V1 + ALK TKI | fixed point: all signalling off, p27 on, BAD and CASP3 on, EML4 persists |
| V1 + TKI + EGF or NRG1 | **both arms restored** — ERK active and AKT on, apoptosis suppressed (A4 satisfied) |
| V1 + EGF untreated | ERK and AKT concurrently active |
| V1 + HSP90 inhibition | everything off including EML4 |
| V3 untreated | as V1 plus the NEK axis and MT_stabilization on |
| V3 + ALK TKI | **NEK axis stays on** while everything else shuts down |

Under v4, by contrast, the three EGF/NRG1 rows show ERK **off**.

## Remaining inconsistencies and open items

1. **`AKT1 ⊣ RAF1` and `AKT1 ⊣ BRAF`** — researcher decision required (above).
2. **`MYC → BCL2L11` is still encoded as a necessary conjunct** (`BCL2L11 = MYC & …`),
   although decision 24(g) retained it as "sensitising, non-sufficient". It is the only
   remaining activator of BCL2L11 after the caspase back-edge removals, so the rule form
   follows from the topology rather than from a choice. Scientific review item L5.
3. **VC1 still names two inputs that no longer exist** and must be rewritten in
   VALIDATION_PLAN itself before it can be evaluated.
4. **The four readouts are undefined** — rules, rates, initial probabilities and an
   exclusivity proof are all outstanding.
5. **The NEK9 AND gate is not expressible in SIF** and must be verified in the generated
   BNET rather than assumed (scientific review L9).
6. Baseline ERK/PI3K/mTOR oscillation persists; accepted by the researcher as
   expected given the feedback structure, to be evaluated at the MaBoSS stage.
