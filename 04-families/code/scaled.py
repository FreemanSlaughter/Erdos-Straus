"""Exact examples for the even-index family in Section 5 and two scales of Section 8."""
from collections import Counter

counts=Counter()

def chebyshev(u,limit):
    S=[1,u]
    while len(S)<=limit:
        S.append(2*u*S[-1]-S[-2])
    return S

def check(n,b,s,case):
    assert n>1 and b>0 and s>0 and (n+s)%b==0 and (b+1)%s==0
    if s%8==5:
        q=(n+s)//b
        assert (n+q)%(4*s)==0
        M=(n+q)//(4*s)
        x,y,z=b*n*M,s*M,b*s*M
    else:
        assert s%8==7 and (n+s)%(4*b)==0
        x=(n+s)//4
        y=n*x*((b+1)//s)
        z=y//b
    assert min(x,y,z)>0 and 4*x*y*z==n*(x*y+y*z+z*x)
    counts[case]+=1

def even_index(u,S):
    for v in range(3,81):
        s=2*v-1
        if v%4 not in (0,3) or (4*u*u-1)%s:
            continue
        for j in range(1,51):
            h=2*(j & -j)
            D=S[h]
            for A in (1,5,9,17):
                check(1+2*v*(A*S[2*j]-1),2*D,s,'even index')

def odd_multiplier(u,S):
    if u%2==0:
        return
    for t in range(3,101,2):
        e=(t-1)//2
        e+=e%2
        D=S[e & -e]
        for s in range(5,4*u+2,8):
            if (2*D+1)%s:
                continue
            assert S[t]%u==0
            n=1+(s+1)//2*(S[t]//u-1)
            check(n,2*D,s,'odd multiplier')

def polynomial(u,S):
    if u%4==1:
        return
    alpha=u+int(u%4==2)
    for m in range(1,33):
        for r in range(m):
            a,b=m-r,m+r
            e=max(4,(a & -a)//2,(b & -b)//2)
            D=S[e]
            def fold(i):
                return min(i%(4*e),(-i)%(4*e))
            C=sum(S[fold(i*a-j*b-r)] for i in range(2*e//(a & -a))
                  for j in range(2*e//(b & -b)))
            assert (C*(S[m]-S[r])+2)%D==0
            A=alpha*C
            if not (m%2 and r%2):
                A+=D*((-A*D)%8)
                assert A%8==0
            check(1+A*(S[m]-S[r]),2*D,2*alpha-1,'polynomial')

if __name__=='__main__':
    for u in range(2,42):
        S=chebyshev(u,100)
        even_index(u,S)
        odd_multiplier(u,S)
        polynomial(u,S)
    print('Verified scaled triples by construction:',dict(counts))
