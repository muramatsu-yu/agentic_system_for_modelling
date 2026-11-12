# Model specification

## Biological question

How does the EML4-ALK variant 1 (V1) fusion oncoprotein drive proliferation,
survival and migratory phenotypes in ALK-positive non-small-cell lung cancer, and
how are those phenotypes altered by ALK tyrosine-kinase inhibition and by
growth-factor stimulation (EGF, HRG)?

The longer-term research aim is a comparison between EML4-ALK variants and other
ALK fusion partners. That comparison is explicitly **out of scope for this model**:
the researcher has decided (2026-10-27) that each fusion species is built as a
separate model, in a separate branch or session. This repository branch
(`model/EML4ALK-V1`) builds the **V1 reference arm only**.

Because a later comparison is intended, partner-derived structural properties
(microtubule association, chaperone dependence; condensate assembly withdrawn by decision 19) are kept as
**explicit named nodes** rather than being folded silently into the fusion node.
This is a structural choice to keep the V1 model commensurable with sibling models;
it does not model any other variant here.

## Scope and system boundary

**In scope**

| Layer | Content | Rationale |
|---|---|---|
| Fusion proximal | EML4-ALK V1 fusion, HSP90 chaperone dependence, GRB2/SOS1 recruitment (condensate assembly withdrawn by decision 19; see ASSUMPTIONS "Mechanisms considered but not represented") | Researcher-selected layers; V1-specific β-propeller/TAPE biology |
| ALK canonical downstream | RAS/MAPK, PI3K/AKT/mTOR, JAK/STAT3, PLCγ | Required for proliferation, apoptosis and survival readouts |
| Microtubule / NEK axis | NEK9, NEK7, Eg5 (KIF11), microtubule stabilization | Researcher-selected; ALK-kinase-independent route to migration. See the V1-engagement caveat below |
| Receptor inputs | EGFR (EGF), ERBB3/ERBB2 (HRG) | Required by the researcher-selected growth-factor perturbations |
| Perturbations | ALK TKI; EGF stimulation; HRG stimulation | Researcher-selected |

**Out of scope**

- EML4-ALK variants 2 and 3; non-EML4 ALK fusion partners (separate models).
- ALK kinase-domain resistance mutations (e.g. G1202R).
- HSP90-inhibitor and Eg5/NEK7-inhibitor perturbations (layers are represented,
  but these drug perturbations were not selected).
- HGF/MET and FGF/FGFR bypass inputs (not selected).
- Spatial, multicellular and continuous-time kinetic description.

**Cellular context.** Generic ALK-positive lung adenocarcinoma cell. Not a specific
cell line. Consequence: validation criteria must be satisfiable from mixed sources
and cannot be tied to one line's quantitative measurements.

## Entities and variables

Seed entities for network construction, grouped by layer. The final node set is
determined by the network-curator stage from curated databases and is recorded in
DATA_DICTIONARY.md; this list is the **requested seed and boundary**, not the
finished node list.

| Layer | Seed entities |
|---|---|
| Fusion | `EML4` and `ALK` as **separate nodes** (see below), `HSP90AA1` |
| Assembly | `GRB2`, `SOS1`. No condensate node: condensation is considered but not represented (decision 19) |
| MAPK | `KRAS`/`HRAS`/`NRAS`, `RAF1`/`BRAF`, `MAP2K1`, `MAPK1`/`MAPK3` |
| PI3K | `PIK3CA`, `AKT1`, `MTOR`, `RPS6KB1`. `PTEN` removed by decision 24: as a hard Boolean negation it switched the arm off permanently |
| JAK/STAT | `JAK2`, `STAT3` |
| PLCγ | `PLCG1` |
| NEK axis | `NEK9`, `NEK7`, `KIF11` (Eg5), plus the manual nodes `EML4_V3_MT_association` (input) and `MT_stabilization` (downstream cell state), see below |
| Receptors | `EGFR`, `ERBB2`, `ERBB3`, ligands `EGF`, `NRG1` |
| Apoptosis | `BCL2L11` (BIM), `BAD`, `BCL2`, `MCL1`, `CASP3` |
| Cell cycle | `CCND1`, `MYC`, `CDKN1B` |

**Manual non-gene nodes (decided 2026-10-28; revised 2026-11-11, decisions 19 and 20).**
The original pair was `Condensate_assembly` and `MT_stabilization`.
`Condensate_assembly` is **withdrawn** (decision 19): condensation is not represented.
The model instead carries two NEK-axis manual nodes:

| Node | Kind | Definition |
|---|---|---|
| `EML4_V3_MT_association` | input | The fusion retains the V3-type EML4 N-terminal microtubule-binding region (trimerisation domain plus basic region) and is associated with interphase microtubules. A structural property of the breakpoint, constant per variant. **OFF in V1**, ON in a V3 sibling |
| `MT_stabilization` | downstream cell state | Microtubule stabilisation, a cell state **downstream of NEK7** (redefined by decision 20; it previously meant "EML4 microtubule association") |

Neither is a molecule, so neither has an OmniPath identifier and neither can be a
seed. They are represented as explicit nodes so that H3 can be switched on and off,
and so a V3 sibling differs from this model by an input value rather than a rewritten
rule. The NEK9 rule is `NEK9 = EML4 & EML4_V3_MT_association` and contains no ALK
term: the axis is ALK-activity-independent.

Consequences:

- Both are added **after** the gene network is built, and both carry
  `manual-literature` provenance — never `database-default`.
- Each node and each of its edges needs its own candidate evidence report with
  supporting PMIDs and a sign/direction assessment, approved before it enters the
  accepted topology. None of those reports exists yet.
- **Feasibility is unconfirmed.** NeKo's `add_nodes` takes *gene symbols*; whether
  it accepts a non-gene identifier has not been tested, and the orchestrator cannot
  test it without creating a modelling session. The curator must confirm this and
  report back rather than inventing a workaround. If `add_nodes` rejects them, this
  decision returns to the researcher — it is not silently downgraded to the
  folded-rule option.

**Fusion representation (decided 2026-10-28).** The V1 fusion is represented by two
separate nodes rather than one fusion species:

- `EML4` carries the partner-derived functions — microtubule association,
  oligomerisation/condensate assembly, and the TAPE-domain basis of HSP90 dependence.
- `ALK` carries catalytic kinase activity and is the target of the ALK-TKI perturbation, applied as `ALK` clamped OFF at the MaBoSS stage (decision 21); there is no `ALK_TKI` node.

The fusion relationship is encoded in the Boolean rules and input clamping, not by a
third node. Two constraints follow and must be enforced explicitly in the rules:

1. **No wild-type ALK receptor biology** (A9). ALKAL1/ALKAL2 ligand activation and
   membrane receptor behaviour are annotated on the `ALK` identifier in OmniPath but
   are not fusion biology, and must be excluded.
2. **The two moieties are one polypeptide** (A10). Rules must not permit states with
   one moiety active and the other inactive.

## Mechanistic hypotheses

H1. **Withdrawn 2026-11-11 (decision 19).** It read: "V1 fusion signalling to
RAS/MAPK proceeds through GRB2/SOS1 concentrated in membraneless cytoplasmic granules
rather than exclusively at lipid membranes." Condensation was found not to correlate
with, and not to be required for, downstream signalling, and adaptor sequestration
tracks active fusion rather than condensation. Replaced by the non-hypothesis
statement that fusion signalling to RAS/MAPK requires active, phosphorylated EML4-ALK
and proceeds through GRB2/SOS1, with no condensation step represented. No condensate
node exists in the model; see ASSUMPTIONS "Mechanisms considered but not represented".

H2. V1 protein stability depends on HSP90; the partial, probably misfolded TAPE
β-propeller domain retained in V1 confers this dependence and contributes to V1's
comparatively high ALK-TKI sensitivity.

H3. The NEK9-NEK7-Eg5 microtubule axis is **not** engaged by V1, because V1 does not
associate with interphase microtubules. Represented by the variant-indicator input
`EML4_V3_MT_association` held OFF in V1, with `NEK9 = EML4 & EML4_V3_MT_association`
(decision 20). The axis is ALK-activity-independent and is therefore not silenced by
ALK TKI. This axis is included so that the model
explains V1's comparatively low migratory phenotype by the absence of its activation,
and so that the model remains commensurable with later V3 models.

H4. EGF and HRG stimulation provide ALK-independent input to the same downstream
pathways, and therefore partially sustain proliferation and survival readouts when
ALK is inhibited.

Each hypothesis requires its own literature-evidence review before any edge derived
from it is accepted into the topology. None is accepted at specification time.

## Mathematical or logical model

Asynchronous stochastic Boolean model (MaBoSS, over a NeKo-curated topology).
Each node is ON or OFF. Transition rates are to be declared at the Boolean-dynamics
stage; no rate value is assumed here.

Topology is built by the network curator with NeKo from **OmniPath**, then reviewed
edge-by-edge against PubMed. Database-derived and literature-derived edges are
tagged distinctly in DECISIONS.md.

**Unsigned edges are retained**, not filtered out (DECISIONS.md, 2026-10-27).

**Direction and sign review is bounded** (DECISIONS.md, 2026-10-28, superseding the
review-scope clause above). Only an explicitly named subset of *important reactions*
goes to literature review. That subset is proposed against the constructed topology
and confirmed by the researcher before any review is dispatched; it is not chosen
silently by the orchestrator.

Consequence: unsigned edges **outside** the named subset enter Boolean rules on
OmniPath annotation alone. Their rules carry the `database-default` provenance tag,
never `literature-derived`. No sign is inferred from node identity or pathway
context in either case.

## Inputs

No researcher-supplied input files. `inputs/` is empty by design for this model;
all evidence originates from curated databases and PubMed.

Model inputs (clamped nodes, values set per simulated condition):

| Input | Meaning | Conditions to simulate |
|---|---|---|
| `EML4`, `ALK` | Fusion oncoprotein present | Both ON in the modelled genotype. Both are regulated nodes, not permanently clamped (decision 16): `HSP90AA1 -> EML4 -> ALK` |
| `EGF` | EGF stimulation | OFF / ON |
| `NRG1` | Heregulin stimulation | OFF / ON |
| `EML4_V3_MT_association` | Fusion retains the V3-type EML4 microtubule-binding region and is microtubule-associated; a structural property of the breakpoint (decision 20) | **OFF in V1** (this model); ON in a V3 sibling |

Perturbations (not input nodes):

| Perturbation | Representation |
|---|---|
| ALK TKI | `ALK` clamped OFF at the MaBoSS stage via `simulate_mutation(["ALK"], OFF)` (decision 21). There is no `ALK_TKI` node. Inhibitor-class differences are deferred |

## Outputs and observables

Four readouts, selected by the researcher. Phenotypic readouts are summary nodes to
be defined explicitly at the Boolean-dynamics stage (provenance tag `readout`), with
their rules, rates, initial probabilities and an exclusivity argument recorded then.
They are **not** defined here.

| Readout | Kind | Intended meaning |
|---|---|---|
| Proliferation | summary readout | Cell-cycle progression |
| Apoptosis | summary readout | Commitment to cell death |
| Survival signalling | pathway-activity nodes | Activity of ERK, AKT and STAT3 themselves |
| EMT / migration | summary readout | Mesenchymal morphology and migratory capacity |

**Note on VC1 wording.** `VC1-baseline-tki-response` was declared on 2026-10-27,
before the separate-node decision, and its method text names a single
`EML4_ALK_V1=ON` input. That clause is to be read as "the fusion-present clamping",
i.e. `EML4=ON` and `ALK=ON`. The criterion's required evidence is unchanged. This
re-reading is recorded here rather than applied silently.

**Validation coverage.** Only `VC1-baseline-tki-response` is declared
(VALIDATION_PLAN.md). It covers the untreated and ALK-inhibited conditions. The
EGF- and HRG-stimulated conditions and the EMT/migration readout are therefore
**simulable but unvalidated**: predictions made in those conditions are model
outputs, not tested claims, and hypothesis H3 is left untested. Further criteria
may be declared later without invalidating VC1.

## Units

Boolean: nodes are dimensionless binary states. MaBoSS transition rates carry units
of inverse time; the time unit is to be declared explicitly at the Boolean-dynamics
stage and recorded in DATA_DICTIONARY.md. No unit is inferred.

## Candidate alternatives

- Encoding variants as a structural input layer within a single shared network
  (offered and declined 2026-10-27 in favour of one model per fusion species).
- Including HSP90-inhibitor and Eg5/NEK7-inhibitor perturbations, which the
  represented layers would support; not selected.
- Including MET/HGF and FGFR/FGF bypass inputs; not selected.

## Known limitations

- A Boolean model represents ordering and logic, not concentrations, kinetics or
  the physical properties (solid-like vs liquid-like condensates) that distinguish
  EML4-ALK variants. Variant differences that are purely biophysical cannot be
  represented as node states and must be encoded as explicit discrete nodes or left
  out.
- Generic ALK+ NSCLC context means no single experimental dataset constrains the
  model; validation rests on qualitative, cross-source behaviours.
- Cross-model comparison with later variant models is only valid insofar as those
  models share this model's core topology; nothing in this branch enforces that.
- The NEK axis is included while being predicted inactive in V1 (H3). If H3 is
  wrong, the EMT/migration readout for V1 is misspecified.
