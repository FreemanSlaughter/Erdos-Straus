"""Two shifts for the same prime. Checks using only Python integers."""
from math import isqrt

def divisors(n):
    return {v for i in range(1, isqrt(n)+1) if n % i == 0 for v in (i, n//i)}

def ratios(n, q):
    ds = divisors(n)
    return {d*pow(e, -1, q) % q for d in ds for e in ds}

def generated(S, q):
    # Repeated multiplication by the generators and breadth-first closure.
    seen, pending = {1}, [1]
    while pending:
        a = pending.pop()
        for b in S:
            c = a*b % q
            if c not in seen:
                seen.add(c)
                pending.append(c)
    return seen

p, q = 132721, 4159
assert p % 840 == 1 and q % 4 == 3
assert divisors(p) == {1,p} and divisors(q) == {1,q}
assert p**7 < q**10 < 2**10*p**7
A, B = (p+q)//4, (p*q+1)//4
assert (A,B) == (34220,137996660)
for n, counts in [(A,(75,60)), (B,(71,56))]:
    S = ratios(n,q)
    assert generated(S,q) == set(range(1,q))
    assert q-1 not in S
    if n == A:
        assert -p % q not in S
    signs = tuple(sum(pow(d,(q-1)//2,q) == k for d in S) for k in (1,q-1))
    assert signs == counts
    print(f"p={p}, q={q}, N={n}: {signs} by sign. Generates full group, misses required targets.")
q = 11
x = (p+q)//4
assert 27 in divisors(x) and (27+p)%q == 0 and -p % q in ratios(x,q)
U = 27*x
y,z = (p*x+U)//q, (p*x+(p*x)**2//U)//q
assert 4*x*y*z == p*(x*y+x*z+y*z)
print(f"p={p}, q={q}: solution {x}, {y}, {z}")
