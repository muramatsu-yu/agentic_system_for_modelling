"""Build the round-4 edited derivative SIF from the candidate SIF.

Deterministic and reproducible. Preserves each retained edge's original comment block
(`# Reference PMID:` and `# NeKo provenance:`) verbatim, so database references and any
recorded curation edits survive the import. Only the two genuinely new manual-node edges
get fresh comment blocks.

The three literature-derived sign flips are LEFT AT THEIR ORIGINAL SIGN here; they are
applied afterwards with NeKo `edit_interactions` so they keep their evidence records.
`EML4 -> NEK9` is likewise NOT written here; it is added with `edit_interactions`.

Usage: python3 -I build_sif.py BASE_SIF TARGET_V3_JSON OUT_SIF
"""
import json, sys, hashlib

base_sif, target_json, out_sif = sys.argv[1], sys.argv[2], sys.argv[3]
target = {(s, t): e for s, t, e in json.load(open(target_json))}

FLIPS = {("MAPK3", "MAP2K1"), ("RPS6KB1", "PIK3CA"), ("MAPK1", "CDKN1B")}   # applied later
VIA_EDIT_INTERACTIONS = {("EML4", "NEK9")}                                   # added later
NEW_MANUAL = [
    ("EML4_V3_MT_association", "stimulation", "NEK9",
     "manual-literature; researcher decision 20. V3-type EML4 microtubule association recruits NEK9. "
     "Candidate report evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/candidates/EML4_V3_MT_association__NEK9.md",
     ["39682703", "38458397", "25740311", "32184261", "34661367", "35656694"]),
    ("NEK7", "stimulation", "MT_stabilization",
     "manual-literature; researcher decision 20. NEK7 activity drives microtubule stabilisation downstream of the "
     "V3-NEK9-NEK7 complex. Candidate report evidence/reports/025c0396-58db-4c89-9821-144a5b7d5880/candidates/NEK7__MT_stabilization.md",
     ["32184261", "39682703", "29899413"]),
]

blocks, pending = [], []
for line in open(base_sif):
    line = line.rstrip("\n")
    if line.startswith("#"):
        pending.append(line); continue
    if not line.strip():
        continue
    s, e, t = line.split("\t") if "\t" in line else line.split()
    blocks.append((pending, s, e, t)); pending = []

out, kept, dropped = [], 0, 0
for comments, s, e, t in blocks:
    key = (s, t)
    if key not in target or key in VIA_EDIT_INTERACTIONS:
        dropped += 1; continue
    # flips keep their original sign here; everything else must already match the target
    if key not in FLIPS and e != target[key]:
        sys.exit(f"ERROR: effect mismatch for {s}->{t}: base={e} target={target[key]}")
    out.extend(comments); out.append(f"{s}\t{e}\t{t}"); kept += 1

for s, e, t, rationale, pmids in NEW_MANUAL:
    prov = {"origin": "import", "original": {"origin": "import", "database_name": None,
            "effect": e, "references": "SIF file"},
            "edits": [{"operation": "add", "origin": "manual",
                       "rationale": rationale, "evidence": {"pmids": pmids}}]}
    out.append("# Reference PMID: " + "; ".join(pmids))
    out.append("# NeKo provenance: " + json.dumps(prov))
    out.append(f"{s}\t{e}\t{t}")

text = "\n".join(out) + "\n"
open(out_sif, "w").write(text)
expected = len(target) - len(VIA_EDIT_INTERACTIONS)
print(f"base blocks {len(blocks)}; kept {kept}; dropped {dropped}; new manual {len(NEW_MANUAL)}")
print(f"written {kept + len(NEW_MANUAL)} edges (expected {expected})")
print("out sha256", hashlib.sha256(text.encode()).hexdigest())
assert kept + len(NEW_MANUAL) == expected, "edge count does not match the intended target"
