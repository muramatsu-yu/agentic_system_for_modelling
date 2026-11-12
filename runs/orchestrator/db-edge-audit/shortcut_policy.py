"""Mechanistic shortcut policy (researcher direction 2026-11-11): a shortcut is removable
only if an explicitly modelled same-sign path between the same endpoints already exists in
the retained network. Retention requires evidence of an independent direct mechanism.
This script decides only the structural half (duplication); it flags the rest for review.
Usage: python3 -I shortcut_policy.py SIF TRIAGE_TSV
"""
import collections, csv, itertools, sys

REMOVE_REVIEW = {("SOS1","GRB2"),("GRB2","EGFR"),("MAP2K1","RAF1"),("PLCG1","EGFR"),("MAPK1","GRB2"),
    ("MAPK3","GRB2"),("PIK3CA","HRAS"),("AKT1","CASP3"),("AKT1","HSP90AA1"),("STAT3","HSP90AA1"),
    ("CDKN1B","HSP90AA1"),("AKT1","PTEN"),("AKT1","MAPK1"),("RPS6KB1","MTOR"),("PTEN","KIF11"),("ERBB2","AKT1")}
FLIP = {("MAPK3","MAP2K1"),("RPS6KB1","PIK3CA"),("MAPK1","CDKN1B")}
rows, tri = [], {}
for line in open(sys.argv[1]):
    if line.strip() and not line.startswith("#"):
        s, e, t = line.split(); rows.append((s, e, t))
for r in csv.DictReader(open(sys.argv[2]), delimiter="\t"):
    tri[(r["source"], r["target"])] = r["category"]
UNREF_FLAG = {k for k, c in tri.items() if c == "flag-reverse-or-implausible"}

def sign(s, e, t):
    v = 1 if e == "stimulation" else -1
    return -v if (s, t) in FLIP else v

# Retained network = candidate minus review-based removals, minus flagged edges, minus all shortcuts.
short = {k for k, c in tri.items() if c == "shortcut"}
kept = {}
for s, e, t in rows:
    if (s, t) in REMOVE_REVIEW or (s, t) in UNREF_FLAG or (s, t) in short: continue
    kept[(s, t)] = sign(s, e, t)
succ = collections.defaultdict(list)
for (s, t), v in kept.items(): succ[s].append((t, v))

def paths(src, dst, maxlen=6):
    """All simple paths src->dst of length 2..maxlen in the retained network, with net sign."""
    out = []
    def go(cur, path, v):
        if len(path) > maxlen: return
        for n, w in succ[cur]:
            if n == dst and len(path) >= 2:
                out.append((path + [n], v * w))
            elif n not in path and len(path) < maxlen:
                go(n, path + [n], v * w)
    go(src, [src], 1)
    return out

print("source\teffect\ttarget\tn_refs\tsame_sign_path\tshortest\tverdict")
nrefs = {}
for r in csv.DictReader(open(sys.argv[2]), delimiter="\t"):
    nrefs[(r["source"], r["target"])] = r["n_refs"]
for s, e, t in rows:
    if (s, t) not in short: continue
    v = sign(s, e, t)
    ps = [p for p in paths(s, t) if p[1] == v]
    ps.sort(key=lambda p: len(p[0]))
    if ps:
        verdict = "remove-duplicate"
        best = " -> ".join(ps[0][0])
    else:
        opp = [p for p in paths(s, t) if p[1] != v]
        verdict = "no-same-sign-path-REVIEW"
        best = (" -> ".join(sorted(opp, key=lambda p: len(p[0]))[0][0]) + " (opposite sign)") if opp else "none"
    print(f"{s}\t{e}\t{t}\t{nrefs[(s,t)]}\t{'yes' if ps else 'no'}\t{best}\t{verdict}")
