"""Verify both constructions with integer arithmetic and a linear recurrence."""

from itertools import chain
from math import gcd, isqrt


def ternary_part(m):
    d = 1
    while m % (3 * d) == 0:
        d *= 3
    return d


def chebyshev(u, m):
    prev, curr = 1, u
    for _ in range(m):
        prev, curr = curr, 2 * u * curr - prev
    return prev


def verify(n, x, y, z):
    assert min(x, y, z) >= 1
    assert 4*x*y*z == n*(x*y + y*z + z*x)


def divisor_triple(n, a, c, q):
    assert (q + 1) % (4*a*c) == 0 and (c*n + a) % q == 0
    b, M = (c*n + a) // q, (q + 1) // (4*a*c)
    return a*b*M, a*c*M*n, b*c*M*n


def exponential(A, m, sign):
    x = A**m
    n = (x*(x - 1))**2 + 1
    v = (sign*A)**ternary_part(m)
    q = v*v + v + 1
    assert (n + 2) % q == 0 and q % 8 in (5, 7)
    if q % 8 == 7:
        triple = divisor_triple(n, 2, 1, q)
    else:
        b = (n + 2) // q
        assert (n + b) % 8 == 0
        H = (n + b) // 8
        triple = 2*H, 2*q*H, n*q*H
    verify(n, *triple)
    return triple


if __name__ == "__main__":
    x = 29**2
    n = (x*(x-1))**2 + 1
    assert n == 499057473601 and n % 840 == 1
    assert all(n % d for d in range(2, isqrt(n)+1))
    count_poly = count_exp = 0
    for h in range(1, 13):
        # P(X) = h X + 1 - h
        g = gcd(3*h - 2, 2)
        a, c = (3*h - 2) // g, 2 // g
        for j in range(1, 8):
            u = 2*a*c*j - 1
            for m in range(1, 81):
                n = h*chebyshev(u, m) + 1 - h
                q = 2*chebyshev(u, ternary_part(m)) + 1
                verify(n, *divisor_triple(n, a, c, q))
                count_poly += 1
    for A in chain(range(3, 200, 8), range(5, 200, 8)):
        for m in range(1, 121):
            triple = exponential(A, m, 1)
            count_exp += 1
            if m % 2 == 0:
                other = exponential(A, m, -1)
                assert sorted(other) != sorted(triple)
                count_exp += 1
    print(count_poly, 'polynomial triples and', count_exp, 'exponential triples verified.')
