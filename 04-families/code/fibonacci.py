"""Explicit constructors and finite checks for F_m and 2F_m-1 (m >= 3).

Run with an index to obtain both triples, or without arguments for all checks.
"""
from collections import Counter
import sys

def fibpair(m, mod=None):
    """Return (F_m, F_{m+1}) by binary doubling."""
    assert m>=0
    a,b=0,1
    for bit in bin(m)[2:]:
        c,d=a*(2*b-a),a*a+b*b
        a,b=(c,d) if bit=="0" else (d,c+d)
        if mod:
            a,b=a%mod,b%mod
    return a,b

def lucas(m):
    f,g=fibpair(m)
    return 2*g-f

def checked(n,triple):
    x,y,z=triple
    assert min(x,y,z)>0 and 4*x*y*z==n*(x*y+x*z+y*z)
    return tuple(sorted(triple))

def easy(n,q):
    assert q%4==3 and (n+1)%q==0
    d,b=(q+1)//4,(n+1)//q
    return checked(n,(b*d,n*d,n*b*d))

def split(n,q):
    x=(n+3)//4
    assert n%4==1 and x%q==0 and q%3==2
    return checked(n,(x,n*x*(q+1)//3,n*(x//q)*((q+1)//3)))

def pair(m):
    if not m%2:
        assert m%4==2
        j,k=m//2-1,m//2+1
    else:
        j,k=m//2,m//2+1
        if j%2:
            j,k=k,j
    assert j%2==0 and j>0
    return j,k

def solve(m,shifted=False):
    if m<3:
        raise ValueError("m must be at least 3")
    f=fibpair(m)[0]
    if not shifted:
        if m%4==0:
            assert f%3==0
            return f,checked(f,(f//3,2*f,2*f)),'scale-3'
        j,_=pair(m)
        return f,easy(f,lucas(j & -j)),'Lucas factor'
    n=2*f-1
    if f%2==0:
        x=(n+1)//4
        return n,checked(n,(x,2*n*x,2*n*x)),'3 mod 4'
    if f%4==3:
        return n,easy(n,f),'F_m'
    if n%3==0:
        return n,checked(n,(n//3,2*n,2*n)),'scale-3'
    if n%3==2:
        return n,easy(n,3),'n+1'
    assert f%12==1
    j,k=pair(m)
    assert j%4==0
    if j%8==0:
        return n,split(n,lucas(j & -j)),'Lucas split'
    if k%3:
        return n,split(n,fibpair(k)[0]),'Fibonacci split'
    h=(m if m%48==7 else -m)%240
    if h==7:
        assert n%5==0
        return n,checked(n,(2*(n//5),4*(n//5),4*n)),'7'
    if h==199:
        assert (7*n+1)%31==(n+31)%28==0
        b,d=(7*n+1)//31,(n+31)//28
        return n,checked(n,(7*b*n*d,7*d,b*d)),'199'
    a,c,q={55:(11,1,615),103:(2,1,15),151:(1,2,15)}[h]
    assert (c*n+a)%q==(q+1)%(4*a*c)==0
    b,d=(c*n+a)//q,(q+1)//(4*a*c)
    return n,checked(n,(a*b*d,a*c*d*n,b*c*d*n)),str(h)

def run_checks(limit=6000):
    for M,p in ((12,24),(5,20),(615,40),(15,40),(31,30),(28,48)):
        a,b=0,1
        for _ in range(p):
            a,b=b,(a+b)%M
        assert (a,b)==(0,1) and 240%p==0
    for h,M,r in [(7,5,0),(55,615,-11),(103,15,-2),(151,15,7),(199,31,22),(199,28,-3)]:
        a,b=0,1
        for _ in range(h):
            a,b=b,(a+b)%M
        assert (2*a-1-r)%M==0
        print('row',h,'modulus',M,'residue',r%M)
    assert [i for i in range(24) if fibpair(i,12)[0]==1]==[1,2,7,17,23]
    from math import prod,isqrt
    assert fibpair(240,1680)==(0,1) and fibpair(79,1680)[0]==1261
    p,triple,branch=solve(79,True)
    assert p==28944668049352441 and p%3360==2521
    factors=[2,2,2,3,5,7,11,41,79,521,859,2161]
    assert prod(factors)==p-1 and pow(23,p-1,p)==1
    for ell in set(factors):
        assert all(ell%d for d in range(2,isqrt(ell)+1))
        assert pow(23,(p-1)//ell,p)!=1
    print('Prime certificate verified for',p,'with triple',triple)
    counts=Counter()
    a,b=0,1
    for m in range(1,limit+1):
        a,b=b,a+b
        if m<3:
            continue
        for shifted in (False,True):
            n,(x,y,z),branch=solve(m,shifted)
            assert n==(2*a-1 if shifted else a)
            assert 4*x*y*z==n*(y*z+x*z+x*y)
            if shifted:
                counts[branch]+=1
    assert len(counts)==11
    print("Checked both families through index",limit,"with",2*(limit-2),"triples.")
    print("Shifted family branches:",dict(counts))
    print("At m=17:",solve(17,True))

if __name__=='__main__':
    if len(sys.argv)==1:
        run_checks()
    else:
        for label,choice in [('F_m',False),('2F_m-1',True)]:
            n,t,b=solve(int(sys.argv[1]),choice)
            print(label,n,t,b)
