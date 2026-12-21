"""Verify the recurrence construction by exact integer arithmetic."""
from collections import Counter
def verify(n, x, y, z):
    assert n >= 2 and min(x,y,z) >= 1
    assert 4*x*y*z == n*(x*y+x*z+y*z)
def v3(m):
    k = 0
    while m%3 == 0:
        k += 1
        m //= 3
    return k
def check(S, m, r):
    U = S[r]
    n = S[m]-U+1
    if m%2 == 0:
        assert n%4 == 3
        x = (n+1)//4
        verify(n,x,2*n*x,2*n*x)
        return 0
    if m%r == 0:
        t = m//r
        e = (t+1)//2 if t%4 == 3 else (t-1)//2
        h = e & -e
        assert h >= 2
        D = S[h*r]
        s = 2*U-1
        b = 2*D
        assert S[e*r]%D == 0 and (b+1)%s == 0 and (n+s)%b == 0
        q = (n+s)//b
        assert (n+q)%(4*s)==0
        M = (n+q)//(4*s)
        verify(n,b*n*M,s*M,b*s*M)
        return 1
    if v3(m)<v3(r):
        d = 3**v3(m)
        q = 2*S[d]+1
        assert q%8==7 and (2*n+1)%q==0
        b, M = (2*n+1)//q, (q+1)//8
        verify(n,M*b,2*M*n,2*M*b*n)
        return 2
    return None

for u_end,m_end,rr in [(99,160,[1,3,9,27,81]),(3,1000,[1,3,9,27,81,243,729])]:
    checks = Counter()
    for u in range(3,u_end+1,4):
        S = [1,u]
        for j in range(2,m_end+1):
            S.append(2*u*S[-1]-S[-2])
        for r in rr:
            for m in range(r+1,m_end+1):
                checks[check(S,m,r)] += 1
    assert checks[None] == 0
    print("Bases 3 mod 4 through",u_end,"m through",m_end,"r in",rr)
    print("Cases (even, odd multiple, smaller exponent of 3):", [checks[j] for j in range(3)],"total",sum(checks.values()))

def exact_power(i):
    return max((i-1)&-(i-1), (i+1)&-(i+1)) if i>1 else float("inf")

from math import gcd
extra=0
for u in (3,7,11,15,19):
    S = [1,u]
    for j in range(2,201):
        S.append(2*u*S[-1]-S[-2])
    for m in range(3,201,2):
        for r in range(1,m,2):
            if m%r==0 or v3(m)<v3(r):
                continue
            g = gcd(m,r)
            ap, bp = exact_power(m//g), exact_power(r//g)
            if ap>=bp:
                continue
            n,Sg = S[m]-S[r]+1,S[g]
            b,s=2*S[g*(ap//2)],2*Sg-1
            assert (n+s)%b==(b+1)%s==0
            q=(n+s)//b
            assert (n+q)%(4*s)==0
            M=(n+q)//(4*s)
            verify(n,n*b*M,s*M,b*s*M)
            extra+=1
print("Additional odd-index cases outside the first rules:",extra)
