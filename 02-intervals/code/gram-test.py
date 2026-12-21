"""Test squarefree weights for the determinant formulation of Type II."""

from math import isqrt


def pairs(p, e):
    # f <= a+b <= ab+1 = (p+f)/(4e) + 1
    for f in range(1, (p + 4 * e) // (4 * e - 1) + 1):
        n, rem = divmod(p + f, 4 * e)
        if rem:
            continue
        for a in range(1, isqrt(n) + 1):
            b, rem = divmod(n, a)
            if rem == 0 and (a + b) % f == 0:
                yield a, b, f


p = 3361
assert all(p % i for i in range(2, isqrt(p) + 1))
for e in range(1, 6):
    answers = list(pairs(p, e))
    print(f"{e=} {answers=}")
    assert answers == ([(5, 34, 39)] if e == 5 else [])
