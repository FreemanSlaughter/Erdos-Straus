"""Smallest modulus in the seven displayed families. Python 3.9 or newer."""
from math import gcd, isqrt
from collections import defaultdict

def divisors(n):
    for a in range(1,isqrt(n)+1):
        if n%a==0:
            yield a
            if a*a<n:
                yield n//a

def classes(Y):
    table=defaultdict(dict)
    def add(m,r,fam):
        assert 1 < m <= Y and gcd(r,m)==1
        table[m].setdefault(r % m, fam)
    for t in range(1,(Y+1)//4+1):
        for a in divisors(t):
            d=t//a
            if 4*t-1<=Y:
                for b in divisors(d):
                    add(4*t-1,-4*a*a*b,'II.2')
            if 4*t>Y: continue
            for f in divisors(4*a*a*d+1):
                add(4*t,-f,'I.1')
            for e in divisors(a+d):
                if gcd(e,4*t)==1:
                    add(4*t,-e,'II.1')
                    add(4*t,-pow(e,-1,4*t),'I.4')
            for f in range(1,Y//(4*t)+1):
                if gcd(f,4*t)!=1: continue
                m=4*t*f
                add(m,-4*a*a*d-f,'II.3')
                # N = 4t k - f, with aN = -d or N^2 = -4a^2d modulo f.
                k=(-d*pow(4*t*a,-1,f))%f
                add(m,4*t*k-f,'I.2')
                for k in range(f):
                    if ((4*t*k)**2+4*a*a*d)%f==0:
                        add(m,4*t*k-f,'I.3')
    return table

def run(X,Y):
    table=classes(Y)
    for m,S in table.items():
        squares={i*i%m for i in range(m)}
        assert squares.isdisjoint(S)
    prime=bytearray([1])*(X+1)
    prime[:2]=bytes(2)
    for q in range(2,isqrt(X)+1):
        if prime[q]:
            for n in range(q*q,X+1,q): prime[n]=0
    dist=defaultdict(list)
    ordered=sorted(table)
    for p in range(2,X+1):
        if prime[p]:
            d=next((m for m in ordered if p%m in table[m]),Y+1)
            dist[d].append(p)
    print('Primes through',X,'tested up to modulus',Y)
    print('Uncovered at cutoff:',len(dist.get(Y+1,[])))
    for m in sorted(dist,reverse=True)[:6]:
        p=dist[m][0]
        print(m,len(dist[m]),p,table[m].get(p%m,'beyond cutoff'))
    for Y0 in (10,20,50,100,200,500,1000):
        if Y0<=Y: print('D >',Y0,':',sum(len(ps) for d,ps in dist.items() if d>Y0))
if __name__=='__main__':
    run(1000000,1000)

def direct(Y):
    """Alternate enumeration by sampling N within each modulus and checking the definitions."""
    for m in range(2,Y+1):
        found=set()
        if m%4==3:
            for a in divisors((m+1)//4):
                for d in range(1,(m+1)//(4*a)+1):
                    if (m+1)%(4*a*d)==0: found.add((-4*a*a*d)%m)
        if m%4==0:
            for N in range(1,m):
                if gcd(N,m)!=1: continue
                for a in divisors(m//4):
                    b=m//(4*a)
                    if any((N+f)%m==0 for f in divisors(4*a*a*b+1)):
                        found.add(N)
                    if any((N+e)%m==0 or (N*e+1)%m==0 for e in divisors(a+b)):
                        found.add(N)
                    for f in divisors(b):
                        c=b//f
                        if gcd(4*a*c,f)!=1: continue
                        if (N+4*a*a*c+f)%m==0:
                            found.add(N)
                        if (N+f)%(4*a*c)==0 and ((a*N+c)%f==0 or (N*N+4*a*a*c)%f==0):
                            found.add(N)
        yield m,found

if __name__=='__main__':
    table=classes(1000)
    for m,found in direct(1000):
        assert set(table[m])==found,m
    p=915961
    x,y,z=229746,69613036,7996658284428
    assert 4*x*y*z==p*(x*y+x*z+y*z)
    print('Class tables agreed for every modulus through 1000. Example identity verified.')
