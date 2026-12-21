"""Verify the index-divisor construction for more general shifts."""
from math import isqrt
def divisors(n):
    for i in range(1,isqrt(n)+1):
        if n%i==0:
            yield i
            if n//i != i:
                yield n//i

def check(n,x,y,z):
    assert n>=2 and min(x,y,z)>0 and 4*x*y*z==n*(x*y+y*z+z*x)

total=0
zero=0
for u in range(2,14):
    T=[1,u]
    U=[0,1]  # U[j+1] represents U_j
    for i in range(2,251):
        T.append(2*u*T[-1]-T[-2])
        U.append(2*u*U[-1]-U[-2])
    for h in range(2,16):
        s=h-2
        W=4*max(s,1)
        z,w=1,0
        period=0
        while True:
            z,w=(2*u*z-w)%W,z
            period+=1
            if (z,w)==(1,0):
                break
            assert period<=W*W
        L=2*period
        for t in range(1,251):
            n=T[t]-h+1
            if n<2:
                continue
            for d in divisors(t):
                if (d+1)%L:
                    continue
                j=d//2
                q=U[j+1]+U[j]
                assert (q+1)%W==0 and (n+s)%(q*q)==0
                if s:
                    a,b=(q+1)//(4*s),(n+s)//q
                    check(n,a*s*b,n*a*s,n*a*b)
                else:
                    check(n,n*(q+1)//(4*q),n*(q+1)//2,n*(q+1)//2)
                    zero+=1
                total+=1
print('General shifts checked:',total,'including',zero,'with h=2.')
