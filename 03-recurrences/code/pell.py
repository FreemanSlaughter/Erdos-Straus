"""Three direct constructions in the Pell family. Standard library only."""
from collections import Counter

A, B = [1], [0]
for m in range(1, 1001):
    a, b = A[-1], B[-1]
    A.append(a+2*b)
    B.append(a+b)
    assert A[m]**2-2*B[m]**2 == (-1)**m

def verify(n,x,y,z):
    assert 0 < x < n <= min(y,z)
    assert y % n == z % n == 0
    assert 4*x*y*z == n*(x*y+x*z+y*z)

def second(n,q):
    assert q%4==3 and (n+1)%q==0
    d, b = (q+1)//4, (n+1)//q
    verify(n,d*b,n*d,n*d*b)

counts=Counter()
for m in range(2,1001):
    n = A[m]**2 + 2*B[m]**2-2
    x = B[m]**2
    if m%2==0:
        verify(n,x,n*(x+1),n*(x+x*x))
        counts[1]+=1
        continue
    hits=0
    for h in range(1,m+1,2):
        if m%h:
            continue
        assert A[m]%A[h]==B[m]%B[h]==0
        if h%4==3:
            second(n,A[h])
            counts[2]+=1
            hits+=1
        if h%8==5:
            s = B[h]
            verify(n,x,n*x*(s+1)//3,n*x*(s+1)//(3*s))
            counts[3]+=1
            hits+=1
    if not hits:
        counts["outside"]+=1
        assert all(h%8==1 for h in range(1,m+1) if m%h==0)
assert A[17]==1607521 and A[17]%103==0
second(2*A[17]**2-1,103)
print("Checks of each rule, counting each qualifying divisor:", [counts[j] for j in (1,2,3)])
print("Indices outside the sufficient test among m=2,...,1000:",counts["outside"])
print("Separate m=17 witness with q=103 checked.")

def period(q):
    s,t = 1,0
    for length in range(1,q*q+1):
        s,t = (3*s+4*t)%q, (2*s+3*t)%q
        if (s,t) == (1,0):
            return length
    raise AssertionError("A unit in a finite ring must have finite order.")

def extra(n):
    for h in range(1,41):
        q=4*h-1
        for a in range(1,h+1):
            for c in range(1,h//a+1):
                if h%(a*c)==0 and (n*c+a)%q==0:
                    d=h//(a*c)
                    b=(n*c+a)//q
                    verify(n,d*a*b,n*d*a*c,n*d*b*c)
                    return q,a,c,d
    raise AssertionError("No witness in search range.")

print("Further witnesses for indices outside the three-case index test")
print("m q a c d period")
periods = {}
for m in range(2,1001):
    if any(h%8!=1 for h in range(1,m+1) if m%h==0):
        continue
    q,a,c,d = extra(2*A[m]**2-1)
    length = period(q)
    periods[q]=length
    print(m,q,a,c,d,length)
print("Periods by modulus:", sorted(periods.items()))

for m in range(3,1001,2):
    if m%3 == 0:
        continue
    e = (m-1)//2 if m%4==1 else (m+1)//2
    D = A[2*(e & -e)]
    n = 2*A[m]**2-1
    assert D%20==17 and n%40==1 and (n+5)%(2*D)==0
    q=(n+5)//(2*D)
    assert q%20==19
    d,b = (q+1)//20,2*D
    verify(n,5*d*b,5*d*n,b*d*n)
print("The shift-five construction also passed at every odd m coprime to 3 in the range.")
