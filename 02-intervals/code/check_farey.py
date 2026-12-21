"""Check the Farey criterion and adjacency against direct congruence enumeration."""
from math import gcd

def search(p, q):
    r, s = p, q
    digits = []
    while s:
        digits.append(r // s)
        r, s = s, r % s
    hits = {}
    before, last = (0, 1), (1, 0)
    for i, digit in enumerate(digits[:-1]):
        b, c = (digit * last[0] + before[0], digit * last[1] + before[1])
        u = last[1]
        before, last = last, (b, c)
        if i % 2:
            a, A = q*b - p*c, digits[i+1]
            v = (q - u*a) // c - A*a
            assert 0 <= v < a
            if c == 1:
                works = A % 4 == 2 and v == a - 1
            else:
                works = A % 4 == 3 and a*(c-u) - v*c == 1
            if works:
                hits[i] = (a,c)
    if len(hits) >= 2:
        i, j = hits
        assert j == i+2 and digits[j] == 1
    return set(hits.values())

def check(limit):
    total = pairs = collisions = 0
    for h in range(1, limit+1):
        q = 4*h-1
        direct = {}
        for a in range(1, h+1):
            if h%a: continue
            for c in range(1, h//a+1):
                if h%(a*c) or gcd(a,c)>1: continue
                p = -a * pow(c,-1,q) % q
                direct.setdefault(p,set()).add((a,c))
        for p in range(1,q):
            if gcd(p,q) != 1: continue
            hits = search(p,q)
            assert hits == direct.get(p,set()), (p,q,hits,direct.get(p))
            total += 1
            pairs += len(hits)
            collisions += len(hits)>1
    print(f"h <= {limit}: {total} reduced residues, {pairs} hits, {collisions} double hits.")

if __name__ == '__main__':
    check(500)
