"""Check the Pell example and two polynomial identities in curves.md."""
from math import isqrt


def verify(n, x, y, z):
    assert min(n, x, y, z) > 0
    assert 4 * x * y * z == n * (x * y + x * z + y * z)


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


for t in range(4, 40001, 4):
    n = t * t - 3 * t + 1
    x = t * (t - 2) // 4
    verify(n, x, n * t // 4, n * x)

S, T = [1], [0]
for j in range(1, 1001):
    s, t = S[-1], T[-1]
    S.append(3 * s + 4 * t)
    T.append(2 * s + 3 * t)
    assert S[j] ** 2 - 2 * T[j] ** 2 == 1
    n = 3 * S[j] - 4 * T[j] - 2
    assert n == S[j - 1] - 2
    if j in (6, 14):
        assert n % 840 == 1 and prime(n)
        print(f"n_{j} = {n} is prime and 1 modulo 840")
    if j % 2:
        if j >= 3:
            assert n % 4 == 3
            x = (n + 1) // 4
            verify(n, x, 2 * n * x, 2 * n * x)
    else:
        k = j // 2
        a = 2 * T[k] - S[k]
        assert n == 2 * a ** 2 - 1
        if k % 2 == 0:
            assert a % 4 == 3
            x = a * (a + 1) // 2
            verify(n, x, n * (a + 1) // 4, n * x)
print("Checked 10,000 polynomial examples and the identities at Pell indices through 1,000.")

s, t = 1, 0
for j in range(1, 1001):
    s, t = 2 * s + 3 * t, s + 2 * t
    assert s * s - 3 * t * t == 1
    if j % 4:
        continue
    f = 4 * s - 5 * t - 3
    u = (s + 1 - 3 * t) // 2
    v = (47 * s - 99 * t - 23) // 24
    x = (f + 7) // 4
    assert f * x == 2 * u * v
    y, z = 2 * u * (v - 1) // 7, f * x * (1 - v) // 7
    verify(f, x, y, z)
    if j == 4:
        assert (f, x, y, z) == (105, 28, 430, 18060)
print("Checked the rational-zero example on 250 multiples of four.")
for s, t, h in [(2, 1, 1), (26, 7, 23)]:
    assert s*s - 3*t*t == h*h and 4*s - 5*t == 3*h
