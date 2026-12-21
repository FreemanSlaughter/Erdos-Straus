"""Enumerate the permitted nonidentity prime residue multisets at q=11."""
from itertools import combinations_with_replacement
from math import prod


def profiles(target, multipliers, max_size, require_nonresidue=False):
    for n in range(1, max_size + 1):
        for residues in combinations_with_replacement(range(2, 11), n):
            if prod(residues) % 11 != target:
                continue
            if require_nonresidue and all(pow(r, 5, 11) == 1 for r in residues):
                continue
            divisors = {1}
            for r in residues:
                divisors |= {r * s % 11 for s in divisors}
            if all(-k * s % 11 not in divisors for s in divisors for k in multipliers):
                yield residues


for p in (2, 6):
    print(f"A, p ≡ {p} mod 11", list(profiles(3*p % 11, (1, p), 3)))
print("B with a nonresidue", list(profiles(3, (1,), 4, True)))

p = 132721
x, y, z = 33183, 400452444, 1968461067412
assert x == (p + 11) // 4 == 27 * 1229
assert p % 840 == 1 and p % 11 == 6
assert 4*x*y*z == p*(x*y + x*z + y*z)
