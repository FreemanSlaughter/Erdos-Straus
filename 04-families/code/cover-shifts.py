"""Finite certificates for Chebyshev shifted inputs. Standard Python 3.9+."""
from math import gcd, isqrt, lcm

# Each pair (q,a) prescribes u = a modulo q, independently of other pairs.
# Only keys p^j dividing r are needed for a given r.
ROWS = {
    (5,1): [(19,-2)],
    (5,2): [(599,555), (2099,-1355)],
    (5,3): [(61751,32794), (260999,-152107)],
    (7,1): [(71,-26), (83,-49)],
    (7,2): [(7643,-7353), (31751,-28377), (44687,-42851)],
    (11,1): [(23,-7), (43,-11), (67,-19)],
    (13,1): [(311,-192), (103,-90), (131,87)],
    (17,1): [(239,-101), (101,-2), (271,-67), (509,-97),
             (647,63), (1259,511)],
    (19,1): [(419,358), (607,-222), (151,-94), (191,-35),
             (227,223), (911,127), (1063,-727), (1103,-259)],
}


def require(condition):
    if not condition:
        raise ArithmeticError('invalid certificate')


def values(a, q, length):
    t, v = 1, a % q
    result = []
    for _ in range(length):
        result.append(t)
        t, v = v, (2*a*v-t) % q
    require((t, v) == (1, a % q))
    return result


def divisor_pairs(h):
    return [(d, h//d) for d in range(1, isqrt(h)+1) if h % d == 0]


def classes(q):
    require(q >= 3 and q % 4 == 3)
    # Every d|h^2 is a product of two divisors of h.
    ds = {x for pair in divisor_pairs((q+1)//4) for x in pair}
    return {(-4*a*b) % q: a*b for a in ds for b in ds}


def verify_rows():
    a, M = 3, 4
    for (p,j), pairs in ROWS.items():
        require(p % 2 == 1 and len(divisor_pairs(p)) == 1)
        require(j == 1 or (p,j-1) in ROWS)
        good = set()
        for q, z in pairs:
            require(gcd(M,q) == 1)
            a += M * ((z-a)*pow(M,-1,q) % q)
            M *= q
            v = values(z, q, 2*p**j)
            hits = direct_hits(q)
            for i in range(1,2*p,2):
                if (v[i*p**(j-1)]-v[p**j]+1) % q in hits:
                    good.add(i)
        require(good == set(range(1,2*p,2)) - {p})
    print('Verified', len(ROWS), 'rows using',
          sum(map(len, ROWS.values())), 'pairwise coprime moduli')
    print('A simultaneous progression is', a, 'modulo', M)


def direct_hits(q):
    if q % 4 == 3:
        return set(classes(q)) | {0}
    # Here the only test is divisibility by q. Check a witness for q itself.
    require(q >= 2 and any(q % k in classes(k) for k in (3,7)))
    return {0}


# (r, period, simple moduli, shifted tests (q, g, d))
FIXED = [
    (5, 7560, [7,11,13,39,53,71,83,87,139,159,419,2159,4607,
               28783,34055,140063,171039], [(95,34,None)]),
    (7, 420, [7,11,31,39,59,71,639,695], [(8799,31075,193131125)]),
    (15, 420, [39,71,87,139,143,239], []),
]


def shifted(n, q, g, d):
    if (n+q) % (4*g) or gcd(n,q) > 1:
        return False
    if d is None:  # D = gX
        return (n+g) % q == 0
    return (4*d+n) % q == 0  # D = n*d


def verify_fixed(r, L, qs, tests):
    require(L % (2*r) == 0)
    for q,g,d in tests:
        require(min(q,g) > 0 and q % 4 == 3)
        if d is not None:
            require(d > 0 and g*g % d == 0)
    M = lcm(4, *qs, *(4*g for _,g,_ in tests), *(q for q,_,_ in tests))
    v = values(3, M, L)
    power = 1
    while r % (power*3) == 0:
        power *= 3
    indices = [m for m in range(1,L,2) if m % r and m % power == 0]
    n = {m:(v[m]-v[r]+1) % M for m in indices}
    for q in qs:
        hits = direct_hits(q)
        indices = [m for m in indices if n[m] % q not in hits]
    print('r =', r, 'modulus', M, 'left after simple tests', indices)
    for q,g,d in tests:
        indices = [m for m in indices if not shifted(n[m],q,g,d)]
    require(not indices)


if __name__ == '__main__':
    verify_rows()
    for spec in FIXED:
        verify_fixed(*spec)
    print('All finite certificates verified.')
