"""Type II decision for primes 1 mod 4. Run with Python 3.9+ and assertions on."""
from math import gcd, isqrt
from check_farey import search

def witness(p, a, b, c, d):
    x, y, z = d*a*b, p*d*a*c, p*d*b*c
    assert min(x,y,z) > 0 and x % p and y % p == z % p == 0
    assert 4*x*y*z == p*(x*y + x*z + y*z)
    return x, y, z

def small(p):
    H = isqrt(p)
    lo, hi = (p+3)//4, (p+H)//4
    schedule = [[] for _ in range(hi-lo+1)]
    for s in range(1, isqrt(hi)+1):
        y = lo + (-lo) % s
        if y <= hi:
            schedule[y-lo].append(s)
    seen = [None]*H
    for i, entries in enumerate(schedule):
        x = lo+i
        t = 4*x-p
        while entries:
            s = entries.pop()
            if x+s <= hi:
                schedule[i+s].append(s)
            for u in (s, x//s):
                seen[u % t] = x, u
                other = seen[-u % t]
                if other and other[0] == x:
                    v = other[1]
                    g = gcd(u, v)
                    a, b = u//g, v//g
                    assert (a+b) % t == 0 and x % (a*b) == 0
                    return witness(p, a, b, (a+b)//t, x//(a*b))

def fraction(p):
    H = isqrt(p)
    for q in range(3, 2*p//H+2, 4):
        if gcd(p,q) != 1:
            continue
        for a,c in search(p,q):
            return witness(p, a, (p*c+a)//q, c, (q+1)//(4*a*c))

def decide(p):
    assert p % 4 == 1 and p > 1
    return small(p) or fraction(p)

def direct(p):
    # Exhaust the independent x range, since p/4 < dab <= p/2.
    for x in range(p//4+1, p//2+1):
        t = 4*x-p
        for a in range(1, isqrt(x)+1):
            if x % a:
                continue
            for b in range(a,x//a+1):
                if x % (a*b) == (a+b) % t == 0:
                    return witness(p,a,b,(a+b)//t,x//(a*b))

if __name__ == "__main__":
    count = misses = second = 0
    for p in range(5, 20001, 4):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        count += 1
        early, later = small(p), fraction(p)
        second += int(not early and bool(later))
        assert bool(early or later) == bool(direct(p))
        misses += int(not early and not later)
    print(f"Primes 1 mod 4 through 20000: {count}. Agreed throughout.")
    print(f"Small shift failed, continued fraction succeeded: {second}. Both failed: {misses}.")
    for p in (409, 577, 132721, 915961, 1351259641):
        print(p, decide(p))
