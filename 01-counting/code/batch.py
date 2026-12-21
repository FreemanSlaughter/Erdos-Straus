"""Finite Erdős–Straus verifier. See batch.md. Python 3.9+, standard library."""
import argparse
from itertools import groupby
from math import gcd, isqrt


def bezout(x, y):
    """For a primitive vector return z,w with x*w-y*z=1."""
    a, b = abs(x), abs(y)
    s, t, u, v = 1, 0, 0, 1
    while b:
        q, r = divmod(a, b)
        a, b = b, r
        s, u = u, s - q * u
        t, v = v, t - q * v
    assert a == 1
    return (-t if y >= 0 else t), (s if x >= 0 else -s)


def reduced_roots(d, limit):
    """Return all e,r with 1<=e<=limit, gcd(e,2d)=1, r^2=-d mod e."""
    # Sort and deduplicate instead of using a balanced set.
    roots = []
    for A in range(1, isqrt(4 * d // 3) + 1):
        for B in range(-(A // 2), A // 2 + 1):
            C, rem = divmod(d + B * B, A)
            if rem or C < A:
                continue
            xmax = isqrt(2 * limit // A)
            ymax = isqrt(2 * limit // C)
            for x in range(-xmax, xmax + 1):
                for y in range(-ymax, ymax + 1):
                    e = A * x * x + 2 * B * x * y + C * y * y
                    if e > limit or gcd(x, y) != 1 or gcd(e, 2 * d) != 1:
                        continue
                    z, w = bezout(x, y)
                    r = ((A * x + B * y) * z + (B * x + C * y) * w) % e
                    assert (r * r + d) % e == 0
                    roots.append((e, r))
    roots.sort()
    for root, _ in groupby(roots):
        yield root


def type_i(limit):
    """All triples (a,d,f) with ad<=limit and f a positive divisor of 4da^2+1."""
    split = isqrt(limit)
    for a in range(1, split + 1):
        for e in range(1, isqrt(4 * a * limit + 1) + 1):
            if gcd(e, 2 * a) != 1:
                continue
            start = split + 1
            start += (-pow(4 * a * a, -1, e) - start) % e
            for d in range(start, limit // a + 1, e):
                M = 4 * d * a * a + 1
                if e * e <= M:
                    yield a, d, e
                    if e * e != M:
                        yield a, d, M // e
    for d in range(1, split + 1):
        bound = isqrt(4 * limit * limit // d + 1)
        for e, r in reduced_roots(d, bound):
            start = (r * pow(2 * d, -1, e) - 1) % e + 1
            for a in range(start, limit // d + 1, e):
                M = 4 * d * a * a + 1
                if e * e <= M:
                    yield a, d, e
                    if e * e != M:
                        yield a, d, M // e


def type_ii(limit):
    """All triples (u,v,e) with u<=v, uv<=limit and e dividing u+v."""
    for u in range(1, isqrt(limit) + 1):
        top = u + limit // u
        for e in range(1, top + 1):
            for q in range((2 * u + e - 1) // e, top // e + 1):
                yield u, e * q - u, e


def verify(limit):
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[:2] = bytes(2)
    for i in range(2, isqrt(limit) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = 0
    witnesses = [None] * (limit + 1)
    counts = [0, 0]
    for mode, triples in enumerate([type_i(limit), type_ii(limit)]):
        for a, b, f in triples:
            counts[mode] += 1
            step = 4 * a * b
            for n in range(2 + (-f - 2) % step, limit + 1, step):
                if not is_prime[n]:
                    continue
                t = (n + f) // step
                if mode == 0:
                    h = (4 * b * a * a + 1) // f
                    v = h * t - a
                    x, y, z = b * t * a, b * t * v, n * b * a * v
                else:
                    q = (a + b) // f
                    x, y, z = t * a * b, n * t * q * a, n * t * q * b
                assert min(x, y, z) > 0
                assert 4 * x * y * z == n * (x * y + y * z + z * x)
                if witnesses[n] is None:
                    witnesses[n] = x, y, z
    missing = [n for n in range(2, limit + 1) if is_prime[n] and not witnesses[n]]
    print(f"X={limit}, primes={sum(is_prime)}, I triples={counts[0]}, II triples={counts[1]}")
    print(f"Unrepresented primes: {missing}")
    return witnesses, missing


def check_small():
    """Independent all-divisor enumeration over several complete tables."""
    for limit in (2, 3, 8, 15, 16, 17, 63, 64, 65, 127, 256, 511, 1024):
        expected_i = []
        expected_ii = []
        for a in range(1, limit + 1):
            for b in range(1, limit // a + 1):
                M = 4 * b * a * a + 1
                for f in range(1, isqrt(M) + 1):
                    if M % f == 0:
                        expected_i.append((a, b, f))
                        if f * f != M:
                            expected_i.append((a, b, M // f))
                if a <= b:
                    for e in range(1, a + b + 1):
                        if (a + b) % e == 0:
                            expected_ii.append((a, b, e))
        assert sorted(type_i(limit)) == sorted(expected_i)
        assert sorted(type_ii(limit)) == sorted(expected_ii)
    print("Both triple generators matched direct enumeration in 13 tables through X=1024.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact checks")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int, nargs="?", default=10000)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.limit < 2:
        parser.error("limit must be at least 2")
    if args.check:
        check_small()
    verify(args.limit)
