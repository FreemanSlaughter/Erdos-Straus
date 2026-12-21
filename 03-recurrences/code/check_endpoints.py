"""Illustrate the four different first-hit tests of endpoints.md."""
from math import isqrt

def divisors(n):
    for a in range(1, isqrt(n) + 1):
        if n % a == 0:
            yield a
            if a*a != n:
                yield n//a

def first(p):
    for q in range(4, 2*p, 4):
        m = q//4
        direct, inverse = (-p) % q, (-pow(p, -1, q)) % q
        sums, products = set(), set()
        for a in divisors(m):
            sums.update(s for s in divisors(a + m//a) if s % 4 == 3 and s < q//2)
            products.update(s for s in divisors(q*a + 1) if s % 4 == 3 and s < q//2)
        tests = [direct in sums, inverse in sums, direct in products, inverse in products]
        if any(tests):
            return q, direct, inverse, tests

if __name__ == '__main__':
    for idx,p in enumerate([409,2521,112921,384001]):
        assert all(p % d for d in range(2,isqrt(p)+1))
        q,d,i,tests=first(p)
        assert tests == [j == idx for j in range(4)]
        print(p,q,d,i,tests)
