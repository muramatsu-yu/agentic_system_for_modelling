"""Boolean-logic comparison of three ways to keep the NEK axis inactive in V1.
Not a model simulation and not a validator result: it enumerates the NEK9 sub-rule only.

(a) NEK9 is a source node, rule NEK9 = NEK9, declared initial state OFF.
(b) variant-indicator input V3bp; rule NEK9 = EML4 & V3bp  (edge EML4->NEK9 kept, gated).
(d) variant-specific constant rule NEK9 = 0 in the V1 model.
"""
def settle(rule, nek9_init, EML4, V3bp, steps=5):
    """Iterate the NEK9 rule from a given initial value; returns the settled value."""
    v = nek9_init
    for _ in range(steps):
        v = rule(v, EML4, V3bp)
    return v

a = lambda v, EML4, V3bp: v                      # source node: retains its initial value
b = lambda v, EML4, V3bp: int(bool(EML4) and bool(V3bp))
d = lambda v, EML4, V3bp: 0

print("V1 (V3bp=0), EML4=1 — settled NEK9 by initial value:")
for init in (0, 1):
    print(f"  init={init}:  (a) source={settle(a,init,1,0)}   (b) EML4&V3bp={settle(b,init,1,0)}   (d) const0={settle(d,init,1,0)}")
print("V3 sibling (V3bp=1), EML4=1:")
for init in (0, 1):
    print(f"  init={init}:  (b) EML4&V3bp={settle(b,init,1,1)}")
print("V3 sibling under HSP90 inhibition (EML4=0, V3bp=1):")
print(f"  (b) EML4&V3bp={settle(b,1,0,1)}  <- axis correctly switches off with the fusion")
