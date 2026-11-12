"""Pure Boolean-identity check (not a model simulation, not a validator result).

Question: if the sequestering state S is logically equivalent to active fusion (ALK),
does gating the RTK-driven adaptor term on !S change the function?
Enumerates all assignments; prints whether gated and ungated forms are identical.
"""
import itertools
def truth(f, names):
    return tuple(f(**dict(zip(names, v))) for v in itertools.product([0, 1], repeat=len(names)))

names = ["ALK", "GRB2", "EGFR", "ERBB2", "ERBB3"]
RTK = lambda EGFR, ERBB2, ERBB3: EGFR or ERBB2 or ERBB3

# S = active fusion = ALK (EML4 is ON whenever ALK is, via EML4->ALK and the A10 coupling)
gated   = lambda ALK, GRB2, EGFR, ERBB2, ERBB3: int(bool(GRB2) and (bool(ALK) or (RTK(EGFR,ERBB2,ERBB3) and not ALK)))
ungated = lambda ALK, GRB2, EGFR, ERBB2, ERBB3: int(bool(GRB2) and (bool(ALK) or RTK(EGFR,ERBB2,ERBB3)))
print("SOS1 gated == ungated :", truth(gated, names) == truth(ungated, names))

g2 = lambda ALK, GRB2, EGFR, ERBB2, ERBB3: int(bool(ALK) or (RTK(EGFR,ERBB2,ERBB3) and not ALK))
u2 = lambda ALK, GRB2, EGFR, ERBB2, ERBB3: int(bool(ALK) or RTK(EGFR,ERBB2,ERBB3))
print("GRB2 gated == ungated :", truth(g2, names) == truth(u2, names))

# Contrast: a gate that is NOT equivalent to ALK (an independent node C) does change the function.
n3 = ["ALK", "C", "EGFR"]
g3 = lambda ALK, C, EGFR: int(bool(ALK) or (bool(EGFR) and not C))
u3 = lambda ALK, C, EGFR: int(bool(ALK) or bool(EGFR))
print("independent gate C: gated == ungated :", truth(g3, n3) == truth(u3, n3))
