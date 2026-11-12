"""Structural facts about an exported SIF: sign distribution, degree-zero nodes and
weak components. Read-only; an orchestrator check, not a scripts/validate result.
Usage: python3 -I structure_check.py SIF
"""
import collections, sys
rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if not l.startswith("#") and l.strip()]
assert all(len(r) == 3 for r in rows), "malformed SIF line"
nodes = sorted({r[0] for r in rows} | {r[2] for r in rows})
print(f"edges {len(rows)}; nodes {len(nodes)}")
print("effects:", dict(collections.Counter(r[1] for r in rows)))
ind, outd = collections.Counter(r[2] for r in rows), collections.Counter(r[0] for r in rows)
print("no incoming:", [n for n in nodes if not ind[n]])
print("no outgoing:", [n for n in nodes if not outd[n]])
adj = collections.defaultdict(set)
for s, _, t in rows: adj[s].add(t); adj[t].add(s)
seen, comps = set(), []
for n in nodes:
    if n in seen: continue
    stack, comp = [n], {n}; seen.add(n)
    while stack:
        for m in adj[stack.pop()]:
            if m not in seen: seen.add(m); comp.add(m); stack.append(m)
    comps.append(sorted(comp))
print("weak components:", len(comps))
for c in comps: print(f"  component ({len(c)}):", " ".join(c))
