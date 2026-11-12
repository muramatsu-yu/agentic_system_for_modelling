"""Verify an exported SIF against the intended edge list, exactly.

Usage: python3 -I verify_topology.py INTENDED_JSON ACTUAL_SIF
INTENDED_JSON: [[source, target, effect], ...]
Exit status 0 only if the edge sets match exactly (same pairs, same effects).
Prints missing, unexpected and sign-mismatched edges. Comment lines in the SIF
(provenance/reference) are ignored; only the tab-separated triples are compared.
"""
import json, sys

intended = {(s, t): e for s, t, e in json.load(open(sys.argv[1]))}
actual = {}
for line in open(sys.argv[2]):
    line = line.rstrip("\n")
    if not line.strip() or line.startswith("#"): continue
    parts = line.split("\t") if "\t" in line else line.split()
    if len(parts) != 3:
        print(f"MALFORMED: {line!r}"); sys.exit(2)
    s, e, t = parts
    if (s, t) in actual:
        print(f"DUPLICATE in SIF: {s} {t}"); sys.exit(2)
    actual[(s, t)] = e

missing = sorted(k for k in intended if k not in actual)
extra = sorted(k for k in actual if k not in intended)
mismatch = sorted(k for k in intended if k in actual and intended[k] != actual[k])
print(f"intended {len(intended)} edges; actual {len(actual)} edges")
print(f"missing {len(missing)}; unexpected {len(extra)}; sign-mismatched {len(mismatch)}")
for k in missing:  print(f"  MISSING   {k[0]} {intended[k]} {k[1]}")
for k in extra:    print(f"  UNEXPECTED {k[0]} {actual[k]} {k[1]}")
for k in mismatch: print(f"  SIGN      {k[0]} intended={intended[k]} actual={actual[k]} {k[1]}")
nodes_i = {n for k in intended for n in k}
nodes_a = {n for k in actual for n in k}
if nodes_i != nodes_a:
    print(f"  NODE DIFF missing={sorted(nodes_i-nodes_a)} unexpected={sorted(nodes_a-nodes_i)}")
ok = not (missing or extra or mismatch) and nodes_i == nodes_a
print("RESULT:", "MATCH" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
