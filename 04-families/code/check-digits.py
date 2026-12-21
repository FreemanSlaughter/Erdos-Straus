"""Enumerate small columns and check the variable-numerator identities."""
from collections import Counter
from itertools import combinations, product
from math import comb


def verify(n, q, h, d, scale=1):
    assert (n+2**h) % q == 0
    b, c = (2**h, 1) if 2*h <= d else (1, 2**(d-h))
    D, rem = divmod(c*n+b, q)
    assert not rem
    for j in range(1, max(h, d-h)+1):
        M, rem = divmod(q+1, 2**j*b*c)
        assert not rem and M > 0
        x, y, z = scale*M*b*D, scale*M*n*b*c, scale*M*n*D*c
        assert (2**j)*x*y*z == scale*n*(x*y+y*z+x*z)


cases = 0
for t in range(1, 6):
    for d in range(3, 7):
        k = t+1
        q = 2**d-1
        for h in range(d):
            choices = [list(combinations(range(i, k*d, d), t-int(i == h)))
                       for i in range(d)]
            for selected in product(*choices):
                n = sum(2**e for pos in selected for e in pos)
                assert n.bit_count() == t*d-1
                verify(n, q, h, d)
                cases += 1
print("Digit patterns passing:", cases)

counts = Counter()
for n in range(1, 2**14):
    for d in range(3, 16):
        t, rem = divmod(n.bit_count()+1, d)
        if rem:
            continue
        cols = [sum(n >> j & 1 for j in range(i, 14, d)) for i in range(d)]
        if sorted(cols) == [t-1] + [t]*(d-1):
            counts[t, d] += 1
for t in range(1, 6):
    for d in range(3, 16):
        sizes = [len(range(i, 14, d)) for i in range(d)]
        expected = 0
        for h in range(d):
            value = 1
            for i, size in enumerate(sizes):
                value *= comb(size, t-int(i == h))
            expected += value
        assert expected == counts[t, d]
print("All counts below 2^14 passed.")
