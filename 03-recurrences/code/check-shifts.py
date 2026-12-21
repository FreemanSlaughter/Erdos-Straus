"""Verify the surviving example in shifts.md with the Python standard library."""


def prime_factors(n):
    d = 2
    while d * d <= n:
        while n % d == 0:
            yield d
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        yield n


def divisors(n):
    result = {1}
    for r in prime_factors(n):
        result |= {s * r for s in result}
    return result


p = 1351259641
assert list(prime_factors(p)) == [p] and p % 120 == 1


def is_residue(r):
    return pow(r, (p - 1) // 2, p) == 1


for j in (1, 2, 3, 4, 7, 8, 15):
    for n in (p + j, j*p + 1):
        assert all(is_residue(r) for r in prime_factors(n))
assert all(is_residue(r) for r in prime_factors(5*p + 1))
assert list(prime_factors(p + 5)) == [2, 3, 11, 71, 288361]
assert [r for r in prime_factors(p + 5) if not is_residue(r)] == [11, 71]
assert all(is_residue(i) for i in range(1, 11))
assert not {d % 20 for d in divisors(p + 5)} & {-1 % 20, -p % 20}

q = 11
A = {d % q for d in divisors((p+q)//4)}
B = {d % q for d in divisors((p*q+1)//4)}
assert not A & {(-k*d) % q for d in A for k in (1, p)}
assert not B & {(-d) % q for d in B}

a, s, u, b, q = 440195, 7, 2083, 110, 19
assert 4*a*s*u == p*q+1 and s+u == b*q
x, y, z = a*b*s, a*b*u, p*a*s*u
assert (x, y, z) == (338950150, 100861880350, 8673037432966197095)
assert 4*x*y*z == p*(x*y + y*z + x*z)
print("All checks passed for", p)
