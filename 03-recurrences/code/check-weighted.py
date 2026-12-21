"""Weighted box averages for weighted.md, with integer arithmetic only."""
from math import gcd, lcm

B = 300
K = lcm(*range(1, 2*B))
prefix = [0]
for k in range(1, 2*B):
    phi = sum(gcd(k, j) == 1 for j in range(k))
    prefix.append(prefix[-1] + (K//k)*phi)

checked = 0
equality = []
for c in range(1, B):
    # w[i] equals 8*c*c times the integral of min(1/2,1-y)
    # on [i/c, (i+1)/c].
    w = [4*c + max(0, 2*i-c)**2 - max(0, 2*i+2-c)**2
         for i in range(c)]
    assert sum(w) == 3*c*c
    for d in range(1, B):
        if gcd(c, d) != 1:
            continue
        # Positive slope, row entries f(|i-j|).
        excluded = min(c, d) == 1 and max(c, d) in (1, 2, 3, 4, 7, 8, 15)
        if not excluded:
            value = sum(w[i] * (prefix[i] + (prefix[d-1-i] if i < d
                                              else -prefix[i-d]))
                        for i in range(c))
            gap = 400*value - 79*8*c*c*d*K
            assert gap >= 0, (c, d, 1)
            if gap == 0:
                equality.append((c, d, 1))
            checked += 1
        # Negative slope, row entries f(i+j+1).
        value = sum(w[i]*(prefix[i+d] - prefix[i]) for i in range(c))
        gap = 400*value - 79*8*c*c*d*K
        assert gap >= 0, (c, d, -1)
        if gap == 0:
            equality.append((c, d, -1))
        checked += 1
assert equality == [(5, 1, 1)]
print("Weighted boxes passing:", checked)
print("Equality cases (c, d, sign):", equality)
