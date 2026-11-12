# Researcher-supplied preprint — orchestrator source note

Captured 2026-11-11T07:56:00+00:00 by the orchestrator, from the URL supplied by the
researcher in that session.

| Field | Value |
|---|---|
| URL | https://www.biorxiv.org/content/10.64898/2025.12.10.693466v1.full |
| Retrieved | 2026-11-11, HTTP 200, 315,758 bytes |
| SHA256 of retrieved HTML | `98790c74047e9b327d306c9bb0f46e35b97c3e99d6dd7a599445c28cb8f7b25d` |
| Local copy | `/tmp/preprint-dl-693466/page.html` (temporary; NOT a durable artifact) |
| Corresponding author | L. J. Bugaj, University of Pennsylvania |
| Status | **Preprint, not peer reviewed. No PMID, no PMC ID.** |

## Provenance and status caveats

- This is **not** a PubMed record. It has no PMID, so it **cannot** appear in the
  `supporting_pmids` of an evidence report, which the contract restricts to PMIDs. It
  therefore cannot by itself justify an edge under the project evidence rules.
- The literature-reviewer subagent has PubMed access only and cannot retrieve this
  source. These notes are orchestrator-authored from the researcher-supplied URL and
  carry a weaker evidential status than a reviewed edge report.
- Web retrieval of this one researcher-supplied URL was performed because the
  researcher supplied it directly. It is not general web-search authorization.
- The copy under /tmp is temporary. If this source is to be durable, it belongs in
  `inputs/` by researcher decision; the orchestrator has not placed it there.
- Same senior author as PMID 39488530 (Gonzalez-Martinez 2024, Nat Commun), which is
  cited in the existing condensate reports. The two are not independent groups.

## Findings relevant to the model (orchestrator paraphrase)

Main claim: for EML4-ALK, mesoscale condensation does not drive downstream Ras-Erk
signalling. Low-order multimerisation, and the resulting phosphorylation of the kinase
fragment, is what matters.

1. Condensation and ERK do not correlate. Across V1/V2/V3/V5 in HeLa, condensation is
   biphasic in expression (highest at low/intermediate, falling at high expression)
   while pERK rises monotonically. Cells with the strongest ERK signal were often
   diffuse.
2. Increasing condensation does not increase signalling. Two independent methods
   (GRB2-GFP co-expression; a CluMPS clustering probe) raised condensation without
   raising pERK at any expression level.
3. Activity is mostly in the diffuse phase. pALK mean intensity per pixel is higher
   inside condensates, but the integrated pALK signal is larger in the diffuse phase
   and tracks pERK as expression rises.
4. Kinetics after ALK inhibition (crizotinib 1 uM) separate the compartments: GRB2
   leaves condensates with t1/2 about 13 min, whereas diffuse cytoplasmic GRB2 falls
   with t1/2 about 3.9 min and ERK with t1/2 about 3.7 min. ERK follows the diffuse
   pool, not the condensate.
5. Synthetic fusions: a dimeric ALK (no condensates) signals as strongly as EML4-ALK
   and transforms NIH 3T3 cells (soft agar, subcutaneous tumours). A monomer does not
   signal, but a constitutively active monomer (F1147L, no condensates) does signal and
   forms tumours. Kinase-dead constructs do neither.
6. **GRB2 sequestration is driven by active fusion, not by condensation.** EML4-ALK
   binds GRB2 and holds it in the cytoplasm (raised cytoplasmic/nuclear ratio), and
   that ratio is comparable in low-condensation and high-condensation cells. The
   constitutively active, condensate-free monomer also sequesters GRB2; kinase-dead
   does not.
7. GRB2 remains important **for condensation** (it is the limiting multivalent
   adaptor), which is consistent with PMID 33848463. Its importance for condensation
   does not transfer to signalling.
8. Across 8 cancer fusions, low-order multimerisation is universal and mesoscale
   condensation is rare and uncorrelated with signalling.

Limitations stated by the authors: mostly exogenous expression in HeLa and other
non-host lines, not fusion-driven patient cancer cells. The V5 result conflicts with
PMID 33848463, which the authors attribute to single-cell versus population analysis.

## Consequences for the model

- Contradicts using condensation as a positive requirement for ALK -> RAS. An edge
  `Condensate_assembly -> SOS1` with that meaning is **not** supported; the researcher
  has withdrawn it.
- The sequestration phenomenon survives, but its correct cause is **active, GRB2-bound
  fusion**, not the mesoscale condensate. Point 6 is the direct evidence.
- The earlier reports (PMID 33848463, 34661367, 39488530) remain valid for what they
  measured: EML4 trimerisation and an active ALK conformation drive foci, GRB2 is
  needed for foci, and adapters are released on ALK inhibition. The reinterpretation
  concerns which state is causal for signalling.
