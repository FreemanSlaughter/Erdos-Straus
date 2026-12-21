"""Verify the fifth-shift example by exact integer arithmetic."""

from fractions import Fraction


def prime_factors(n):
    factors = []
    divisor = 2
    while divisor**2 <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


p = 132721
assert prime_factors(p) == [p]
assert p % 120 == 1
for shift in range(1, 6):
    factors = prime_factors(p + shift)
    nonresidues = [q for q in factors if pow(q, (p - 1) // 2, p) == p - 1]
    print(f"p+{shift} has factors {factors}, nonresidues {nonresidues}")
    assert nonresidues == ([] if shift < 5 else [11, 2011])
assert prime_factors((p + 5) // 6) == [11, 2011]
assert 11 % 20 == 2011 % 20 == 11
denominators = (33183, 400452444, 1968461067412)
assert sum(Fraction(1, d) for d in denominators) == Fraction(4, p)
print(f"Verified the decomposition with denominators {denominators}")
