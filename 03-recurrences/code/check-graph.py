"""Exact finite checks for graph.md, using only the Python standard library."""
from fractions import Fraction as F
from math import gcd, isqrt

# T[n] = sum_{k=1}^{n-1} (n-k) phi(k)/k.
# E[n] = sum_{k=1}^n error(k).
T = [F(0), F(0)]
E = [F(0)]
prefix = F(0)
for k in range(1, 1000):
    unit = [int(gcd(i, k) == 1) for i in range(k)]
    phi = sum(unit)
    f = F(phi, k)
    prefix += f
    T.append(T[-1] + prefix)
    partial = [0]
    for flag in unit:
        partial.append(partial[-1] + k * flag - phi)
    assert partial[-1] == 0
    E.append(E[-1] + f + F(max(partial) - min(partial), k))

pending = []
for c in range(1, 500):
    for d in range(1, c + 1):
        if gcd(c, d) != 1:
            continue
        for sign in (-1, 1):
            if sign == 1 and d == 1 and c <= 5:
                continue  # slopes already excluded or counted by hand
            if sign == 1:
                density = (T[c] - T[c-d] + T[d]) / (c*d)
                loss = E[c-1] + E[d-1] - 1
            else:
                density = (T[c+d] - T[c] - T[d]) / (c*d)
                loss = E[c+d-1]
            assert density > F(8, 15)
            limit = int((loss + F(7, 15)) / (density - F(8, 15)))
            if limit > c*c:
                pending.append((limit, c, d, sign))

bound = max(row[0] for row in pending)
print("Rows requiring direct counts:", len(pending))
print("Largest prime cutoff:", bound)
primes = [r for r in range(11, bound + 1, 2)
          if all(r % k for k in range(2, isqrt(r) + 1))]
checked = 0
for limit, c, d, sign in pending:
    for r in primes:
        if r > limit:
            break
        if r <= c*c:
            continue
        t = sign*d*pow(c, -1, r) % r
        if pow(-t, (r-1)//2, r) != r-1:
            continue
        # Both the slope and its inverse are subject to these exclusions.
        if any(t == j % r or (j*t) % r == 1 for j in (1, 2, 3, 4, 5, 7, 8, 15)):
            continue
        if r % 24 in (17, 23) and (t == 6 or 6*t % r == 1):
            continue
        count = sum(gcd(a, a*t % r) == 1 for a in range(1, r))
        assert 15*count >= 8*r + 7, (r, t, count)
        checked += 1
print("Direct counts passing:", checked)

# The fifth-shift formula extends by adding 60 to r, increasing the
# coprime count by 32. This checks its two base cases.
for r, count in [(11, 7), (31, 17)]:
    assert sum(gcd(a, 5*a % r) == 1 for a in range(1, r)) == count

# The example also used in shifts.md.
p = 1351259641
r = 11
assert all(pow(j, (p-1)//2, p) == 1 for j in range(1, r))
assert pow(r, (p-1)//2, p) == p-1
directions = []
for a in range(1, r):
    b = -a*p % r
    if gcd(a, b) == 1:
        directions.append((F(b, a), a, b, (a*p+b)//r))
directions.sort()
assert len(directions) == 7
for left, right in zip(directions, directions[1:]):
    _, a, b, n = left
    _, A, B, N = right
    assert a*B - b*A == r and a*N - A*n == 1 and B*n - b*N == p
print("Exact fifth-shift counts and example identities passed.")

# The second-step walk count also needs non-coprime sides.
boxes = 0
for c in range(1, 200):
    for d in range(1, c+1):
        if c > 1:
            assert 2*(T[c] - T[c-d] + T[d]) >= c*d
        assert 2*(T[c+d] - T[c] - T[d]) >= c*d
        boxes += 1
print("Second-step boxes passing:", boxes)
