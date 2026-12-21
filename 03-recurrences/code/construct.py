"""Exact constructors for the Chebyshev theorem and the endpoint search.

python3 construct.py recurrence 3 1 5
python3 construct.py prime 3361
python3 construct.py
The last command runs the finite tests. Only standard-library Python is needed.
"""
import sys
from functools import lru_cache
from math import isqrt
from collections import Counter

def checked(n,x,y,z):
    if n<2 or min(x,y,z)<=0 or 4*x*y*z != n*(x*y+x*z+y*z):
        raise ArithmeticError((n,x,y,z))
    return tuple(sorted((x,y,z)))

def quick(n):
    if n==2:
        return checked(n,1,2,2)
    if n%4==3:
        x=(n+1)//4
        return checked(n,x,2*n*x,2*n*x)
    raise ValueError(n)

def chebyshev(u,j):
    """Return T_j(u) by binary doubling, carrying T_{j+1}(u) as well."""
    if j<0:
        raise ValueError(j)
    a,b=1,u
    for digit in bin(j)[2:]:
        c=2*a*b-u
        a,b=(2*a*a-1,c) if digit=='0' else (c,2*b*b-1)
    return a

def recurrence(u,r,m):
    if not (u>=3 and u%4==3 and m>r>=1 and r%2):
        raise ValueError('Need u >= 3 congruent to 3 modulo 4 and m > r >= 1 with r odd')
    U=chebyshev(u,r)
    n=chebyshev(u,m)-U+1
    if m%2==0:
        return n,quick(n)
    if m%r==0:
        t=m//r
        e=(t-1)//2 if t%4==1 else (t+1)//2
        D=chebyshev(U,e & -e)
        b,s=2*D,2*U-1
        q=(n+s)//b
        M=(n+q)//(4*s)
        return n,checked(n,b*n*M,s*M,b*s*M)
    d=1
    while m%(3*d)==0:
        d*=3
    if r%(3*d):
        raise ValueError('Outside the cases proved for a general odd r')
    q=2*chebyshev(u,d)+1
    b,M=(2*n+1)//q,(q+1)//8
    return n,checked(n,b*M,2*n*M,2*n*b*M)

def divisors(n):
    for i in range(1,isqrt(n)+1):
        if n%i==0:
            yield i
            if i*i<n:
                yield n//i

@lru_cache(maxsize=4096)
def labels(q):
    groups = {},{}
    for a in divisors(q//4):
        for table,value in zip(groups,(a+q//(4*a),q*a+1)):
            for s in divisors(value):
                if s%4==3 and 2*s<q:
                    table[s]=a
    return groups

def prime(p):
    """Precondition: p prime. Return the first q, the branch, and the triple."""
    if p<2:
        raise ValueError(p)
    if p==2 or p%4==3:
        return 0,'elementary',quick(p)
    for q in range(4,2*p,4):
        m=q//4
        sums,products=labels(q)
        for inverse,s in enumerate(((-p)%q,(-pow(p,-1,q))%q)):
            if s in sums:
                a=sums[s]
                b=m//a
                c=(a+b)//s
                if inverse:
                    d=(p*s+1)//q
                    return q,'inverse sum',checked(p,p*a*b*d,a*c*d,b*c*d)
                d=(p+s)//q
                return q,'direct sum',checked(p,a*b*d,p*a*c*d,p*b*c*d)
            if s in products:
                a=products[s]
                d=m//a
                f=(q*a+1)//s if inverse else s
                c=(p+f)//q
                b=(p*a+c)//f
                return q,('inverse' if inverse else 'direct')+' product',checked(p,p*a*b*d,a*c*d,b*c*d)
    raise ArithmeticError('No endpoint hit',p)

def test(limit=1000000):
    mask=bytearray([1])*(limit+1)
    for i in range(2,isqrt(limit)+1):
        if mask[i]:
            mask[i*i::i]=bytes(1+(limit-i*i)//i)
    counts=Counter()
    largest=0
    for p in range(2,limit+1):
        if not mask[p]:
            continue
        q,key,triple=prime(p)
        counts[key]+=1
        if q>largest:
            largest,record=q,(p,q,key,triple)
        if q:
            assert sum(x%p==0 for x in triple)==(2 if key=='direct sum' else 1)
    print('Primes through',limit,'checked:',sum(counts.values()))
    print(dict(counts))
    print('First prime with largest first q:',record)
    for p in (3361,132721,23453015041):
        assert all(p%i for i in range(2,isqrt(p)+1))
        print('Example:',p,prime(p))
    assert 23453015041==2*108289**2-1 and 23453015041+5==6*1451*2693891
    assert all(all(n%i for i in range(2,isqrt(n)+1)) for n in [1451,2693891])
    trials=0
    for u in range(3,100,4):
        S=[1,u]
        for j in range(2,161):
            S.append(2*u*S[-1]-S[-2])
        for r in (1,3,9,27,81):
            for m in range(r+1,161):
                n,xyz=recurrence(u,r,m)
                assert n==S[m]-S[r]+1
                trials+=1
    print('Recurrence checks via binary doubling:',trials)
    print('Example u=3, r=1, m=5:',recurrence(3,1,5))

if __name__=='__main__':
    if len(sys.argv)==1:
        test()
    elif sys.argv[1]=='recurrence' and len(sys.argv)==5:
        print(recurrence(*map(int,sys.argv[2:])))
    elif sys.argv[1]=='prime' and len(sys.argv)==3:
        p=int(sys.argv[2])
        if p<2 or not all(p%i for i in range(2,isqrt(p)+1)):
            raise ValueError("Input must be prime")
        print(prime(p))
    else:
        raise SystemExit(__doc__)
