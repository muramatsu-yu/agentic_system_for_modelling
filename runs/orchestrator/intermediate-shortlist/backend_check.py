#!/usr/bin/env python3
"""Read-only: compare a 2.5.2 seeds+candidates SIF with the 2.5.1 max_len=1 base.

Usage: python3 -I backend_check.py NEW_SIF BASE_SIF
"""
import collections
import json
import sys

SEEDS = set(("EML4 ALK HSP90AA1 GRB2 SOS1 KRAS HRAS NRAS RAF1 BRAF MAP2K1 MAPK1 MAPK3 "
             "PIK3CA PTEN AKT1 MTOR RPS6KB1 JAK2 STAT3 PLCG1 NEK9 NEK7 KIF11 EGFR ERBB2 "
             "ERBB3 EGF NRG1 BCL2L11 BAD BCL2 MCL1 CASP3 CCND1 MYC CDKN1B").split())
CANDIDATES = ["PTPN11", "SHC1", "GAB1", "PIK3R1", "FOXO3", "GSK3B", "NEK6"]


def load(path):
    edges = {}
    for line in open(path, encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            s, e, t = line.rstrip("\n").split("\t")[:3]
            edges[(s, t)] = e
    return edges


new, base = load(sys.argv[1]), load(sys.argv[2])
induced = {k: v for k, v in new.items() if k[0] in SEEDS and k[1] in SEEDS}
out = {
    "new_nodes": len({x for k in new for x in k}),
    "new_edges": len(new),
    "seed_subgraph_identical_to_2.5.1_base": induced == base,
    "only_in_2.5.2": sorted(f"{s}-{e}->{t}" for (s, t), e in induced.items() if base.get((s, t)) != e),
    "only_in_2.5.1": sorted(f"{s}-{e}->{t}" for (s, t), e in base.items() if induced.get((s, t)) != e),
    "candidate_candidate_edges": sorted(f"{s}-{e}->{t}" for (s, t), e in new.items()
                                        if s in CANDIDATES and t in CANDIDATES),
    "candidates": {},
}
for c in CANDIDATES:
    ed = [(s, e, t) for (s, t), e in new.items()
          if (s == c and t in SEEDS) or (t == c and s in SEEDS)]
    out["candidates"][c] = {
        "present": any(c in k for k in new),
        "edges_to_base_seeds": len(ed),
        "effects": dict(collections.Counter(e for _, e, _ in ed)),
        "alk_edges": sorted(f"{s}-{e}->{t}" for s, e, t in ed if "ALK" in (s, t)),
    }
print(json.dumps(out, indent=1))
