"""Exact tests and a command-line constructor for powers.md."""
from math import gcd
import argparse


def geometric(u, m):
    return (u**m - 1) // (u - 1)


def build(n, q, b, c):
    M, rem = divmod(q + 1, 4*b*c)
    assert not rem and M >= 1
    D, rem = divmod(c*n + b, q)
    assert not rem and D >= 1
    return M*b*D, M*n*b*c, M*n*D*c


def geometric_triple(a, m):
    if a < 1 or m < 2:
        raise ValueError("Require a >= 1 and m >= 2.")
    c = a
    while (g := gcd(c, m)) > 1:
        c //= g
    A = a // c
    assert gcd(A, m+1) == 1
    n, N = geometric(2**a, m), geometric(2**A, m)
    L, rem = divmod(n, N)
    assert not rem
    q, y = 2**(m+1)-1, A % (m+1)
    b, c0 = (2, 1) if y == m else (1, 2**y)
    t = build(N, q, b, c0)
    return n, tuple(L*x for x in t)


def both_patterns(a, m):
    g = gcd(a, m)
    h = m if g == 1 else g
    c = a
    while (g := gcd(c, h)) > 1:
        c //= g
    A = a // c
    n, N = geometric(2**a, m), geometric(2**A, h)
    L, rem = divmod(n, N)
    assert not rem
    if A == 1:
        x = (N+1)//4
        one = (x, N*x+1, N*x*(N*x+1))
        two = (x, 2*N*x, 2*N*x)
    elif A == 2:
        assert N == 5
        one, two = (2, 4, 20), (2, 5, 10)
    else:
        q, y = 2**(h+1)-1, A % (h+1)
        b, c = (2, 1) if y == h else (1, 2**y)
        assert (q+N) % (4*b*c) == 0
        M = (q+N)//(4*b*c)
        D = (c*N+b)//q
        one = (M*b*c, M*b*D, M*c*D*N)
        two = build(N, q, b, c)
    return tuple(L*x for x in one), tuple(L*x for x in two)


def verify(n, triple):
    x, y, z = triple
    assert min(x, y, z) > 0
    assert 4*x*y*z == n*(x*y + x*z + y*z)


def checks():
    total = 0
    for a in range(1, 65):
        for m in range(2, 81):
            n, t = geometric_triple(a, m)
            assert n == sum(1 << (a*j) for j in range(m))
            verify(n, t)
            for pattern, triple in enumerate(both_patterns(a, m), 1):
                verify(n, triple)
                assert sum(x % n == 0 for x in triple) == pattern
            total += 1
    assert geometric_triple(6, 3) == (4161, (1140, 16644, 41610))
    assert geometric_triple(8, 2) == (257, (74, 514, 9509))
    print("Binary geometric sums:", total)
    total = 0
    for d in range(3, 81):
        for M in range(2, 241):
            for R in range(1, M):
                pair = {(0, 2): (2, 1), (1, 2): (1, 1),
                        (d-1, 1): (1, 2)}.get((M % d, R % d))
                if pair is not None:
                    n = 2**M - 2**R + 1
                    verify(n, build(n, 2**d-1, *pair))
                    total += 1
    print("Admissible index and modulus triples:", total)
    for r in range(2, 301):
        n = 8**(2*r-1) - 8**r + 1
        verify(n, build(n, 2**(3*r-1)-1, 1, 2))
    print("Base-eight sequence:", 299)
    total = 0
    for u in range(2, 101, 4):
        for r in range(2, 40, 2):
            for m in range(r+1, 40, 2):
                n = u**m - u**r + 1
                verify(n, build(n, u+1, 1, 1))
                total += 1
    print("Varying-base triples:", total)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parameters", nargs="*", type=int, metavar="INTEGER")
    args = parser.parse_args()
    if not args.parameters:
        checks()
    elif len(args.parameters) == 2:
        n, t = geometric_triple(*args.parameters)
        verify(n, t)
        print("n =", n)
        print("x, y, z =", *t)
        for pattern, triple in enumerate(both_patterns(*args.parameters), 1):
            verify(n, triple)
            assert sum(x % n == 0 for x in triple) == pattern
            print(f"Type {pattern}:", *triple)
    else:
        parser.error("Supply a and m or run without arguments for tests.")
