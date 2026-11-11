#!/usr/bin/env python3
"""Read-only structural comparison of NeKo SIF exports (exploratory, decision 10).

Usage: python3 -I compare_sif.py LABEL=path/to/Network.sif [LABEL=...]
Prints one JSON object per SIF. Makes no biological judgement.
"""
import collections
import hashlib
import json
import sys

SEEDS = ("EML4 ALK HSP90AA1 GRB2 SOS1 KRAS HRAS NRAS RAF1 BRAF MAP2K1 MAPK1 MAPK3 "
         "PIK3CA PTEN AKT1 MTOR RPS6KB1 JAK2 STAT3 PLCG1 NEK9 NEK7 KIF11 EGFR ERBB2 "
         "ERBB3 EGF NRG1 BCL2L11 BAD BCL2 MCL1 CASP3 CCND1 MYC CDKN1B").split()
PAIRS = [("ALK", "MAPK1"), ("ALK", "AKT1"), ("ALK", "STAT3"), ("ALK", "BCL2L11"),
         ("ALK", "CCND1"), ("EML4", "KIF11"), ("HSP90AA1", "ALK")]
MAXLEN = 4
CAP = 100000


def load(path):
    edges = []
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        parts = line.rstrip("\n").split("\t")
        edges.append(tuple(parts[:3]))
    return edges


def count_paths(adj, src, dst):
    if src not in adj and src != dst:
        return 0
    total = 0
    stack = [(src, (src,))]
    while stack:
        node, path = stack.pop()
        if len(path) - 1 >= MAXLEN:
            continue
        for nxt in adj.get(node, ()):
            if nxt in path:
                continue
            if nxt == dst:
                total += 1
                if total >= CAP:
                    return f">={CAP}"
            else:
                stack.append((nxt, path + (nxt,)))
    return total


def components(nodes, edges):
    parent = {n: n for n in nodes}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for s, _, t in edges:
        parent[find(s)] = find(t)
    return len({find(n) for n in nodes})


def analyse(label, path):
    edges = load(path)
    nodes = {x for s, _, t in edges for x in (s, t)}
    adj = collections.defaultdict(set)
    for s, _, t in edges:
        adj[s].add(t)
    effects = collections.Counter(e for _, e, _ in edges)
    seedset = set(SEEDS)
    out_deg = {n: len(adj.get(n, ())) for n in nodes}
    in_deg = collections.Counter(t for _, _, t in edges)
    return {
        "label": label,
        "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(),
        "nodes": len(nodes),
        "edges": len(edges),
        "avg_degree": round(2 * len(edges) / len(nodes), 2) if nodes else 0,
        "seeds_missing": [s for s in SEEDS if s not in nodes],
        "intermediates": len(nodes - seedset),
        "edges_no_seed_endpoint": sum(1 for s, _, t in edges if s not in seedset and t not in seedset),
        "weak_components": components(nodes, edges),
        "effects": dict(effects),
        "sign_ambiguous": effects.get("undefined", 0) + effects.get("bimodal", 0),
        "seed_sinks": sorted(s for s in SEEDS if s in nodes and out_deg.get(s, 0) == 0),
        "seed_sources": sorted(s for s in SEEDS if s in nodes and in_deg.get(s, 0) == 0),
        "EML4_out": sorted((t, e) for s, e, t in edges if s == "EML4"),
        "HSP90_EML4_ALK_links": sorted(f"{s}-{e}->{t}" for s, e, t in edges
                                       if {s, t} & {"HSP90AA1"} and {s, t} & {"EML4", "ALK"}),
        f"simple_paths_len_le_{MAXLEN}": {f"{a}->{b}": count_paths(adj, a, b) for a, b in PAIRS},
    }


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        label, path = arg.split("=", 1)
        print(json.dumps(analyse(label, path)))
