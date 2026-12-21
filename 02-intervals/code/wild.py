"""Verify the fourteen individual cases in Cao and Xu, Section 4.
This does not certify that their list is complete to any bound.
Run with python3, with assertions enabled.
"""
from math import isqrt

WILD = (409, 577, 5569, 9601, 23929, 83449, 102001, 329617, 712321,
        1134241, 1724209, 1726201, 5212561, 8813281)

def tame(p):
    # Order the factors a <= b. Then p >= 2ab and p >= 4a^2 d - 2a.
    for a in range(1, isqrt(p // 2) + 1):
        for d in range(1, (p + 2*a) // (4*a*a) + 1):
            b, rem = divmod(p+a, 4*a*d-1)
            if not rem:
                assert a <= b and 4*a*b*d-a-b == p
                return a, b, d
    return None

def witness(p):
    # This short search only has to find a certificate on the finite list.
    for h in range(1, 1001):
        for a in range(1, h+1):
            if h % a:
                continue
            for c in range(1, h//a + 1):
                if h % (a*c):
                    continue
                d = h//(a*c)
                b, rem = divmod(p*c+a, 4*h-1)
                if not rem:
                    x, y, z = d*a*b, p*d*a*c, p*d*b*c
                    assert c > 1 and min(x,y,z) > 0 and x % p and y % p == z % p == 0
                    assert 4*x*y*z == p*(x*y + x*z + y*z)
                    return a, b, c, d, x, y, z
    raise ValueError("No short witness found")

if __name__ == "__main__":
    print("p a b c d x y z")
    for p in WILD:
        assert p % 24 == 1 and all(p % i for i in range(2, isqrt(p)+1))
        assert tame(p) is None
        print(p, *witness(p))
