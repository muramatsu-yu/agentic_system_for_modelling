"""Exclusivity analysis for the proposed readout definitions.

Logic check only: enumerates the readouts' direct regulators as free variables and
asks whether two readouts can be simultaneously true. NOT a scripts/validate result
(that tool caps at 25 nodes; this model has 38) and NOT a simulation.
A satisfying assignment is a counterexample disproving exclusivity.
"""
import itertools

# Readout definitions under consideration, over core model nodes only.
READOUTS = {
    "Proliferation": lambda v: v["CCND1"],
    "Apoptosis":     lambda v: v["CASP3"],
    "EMT_migration": lambda v: v["MT_stabilization"],
}
# Core rules for those nodes, in terms of their own regulators.
CORE = {
    "CCND1":            lambda v: (v["MAPK1"] or v["MAPK3"] or v["MYC"] or v["STAT3"]) and not v["CDKN1B"],
    "CASP3":            lambda v: (v["BAD"] or v["BCL2L11"]) and not v["BCL2"],
    "MT_stabilization": lambda v: v["NEK7"],
}
FREE = ["MAPK1", "MAPK3", "MYC", "STAT3", "CDKN1B", "BAD", "BCL2L11", "BCL2", "NEK7"]

def satisfiable(pair):
    for bits in itertools.product([False, True], repeat=len(FREE)):
        v = dict(zip(FREE, bits))
        v.update({k: f(v) for k, f in CORE.items()})
        if all(READOUTS[r](v) for r in pair):
            return {k: int(v[k]) for k in FREE}
    return None

print("Pairwise exclusivity over the readouts' direct regulators:\n")
names = list(READOUTS)
for a, b in itertools.combinations(names, 2):
    w = satisfiable((a, b))
    if w is None:
        print(f"  {a} + {b}: EXCLUSIVE (no satisfying assignment)")
    else:
        print(f"  {a} + {b}: NOT exclusive. Counterexample: " +
              ", ".join(f"{k}={x}" for k, x in w.items() if x))
w = satisfiable(tuple(names))
print("\n  all three simultaneously:", "impossible" if w is None else
      "possible — " + ", ".join(f"{k}={x}" for k, x in w.items() if x))
