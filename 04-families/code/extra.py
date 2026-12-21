"""Direct denominator checks for the two complete second-coordinate families."""
from itertools import count

def easy(n):
    if n%2==0: return (n//2,n,n)
    if n%3==0: return (n//3,2*n,2*n)
    if n%4==3:
        x=(n+1)//4
        return x,2*n*x,2*n*x
    if n%3==2: return first(n,1,3)
    if n%8==5: return first(n,2,n+2)

def first(n,s,q):
    assert (n+s)%q==0 and (q+1)%(4*s)==0
    a=(q+1)//(4*s)
    b=(n+s)//q
    return a*s*b,n*a*s,n*a*b

def even_trace(u,L,m,B,C):
    A=2*L+1
    s=4*L+1
    n=A*B[m]-2*L
    if m%2==0 or m%4==3: return n,easy(n)
    if m%3==0:
        q=B[3]//(s if u%2 else 1)
        return n,first(n,2*L,q)
    if m%6==5:
        assert n%s==0
        return n,tuple(x*(n//s) for x in first(s,2,s+2))
    e=(m-1)//2
    d=e&-e
    b=B[e+1]*C[d]
    q=A*C[e]//C[d]
    assert b*q==n+s and (n+q)%(4*s)==0
    M=(n+q)//(4*s)
    return n,(b*n*M,s*M,b*s*M)

def odd_trace(t,m,B,C):
    n=2*B[m]-1
    if B[m]%2==0: return n,easy(n)
    if B[m]%4==3: return n,first(n,1,B[m])
    if B[m]%3!=1: return n,easy(n)
    if m%2==0: return n,first(n,1,t)
    e=(m-1)//2
    d=e&-e
    if t%3==2 or t%3==1 and e%2==0 or t%3==0 and e%4==0:
        q=C[d]
    else:
        q=B[e+1]
    x=(n+3)//4
    assert q%3==2 and x%q==0
    return n,(x,n*x*(q+1)//3,n*x*(q+1)//(3*q))

def test(pair):
    n,(x,y,z)=pair
    assert n>=2 and min(x,y,z)>0 and 4*x*y*z==n*(x*y+y*z+z*x)

if __name__=='__main__':
    even=odd=0
    for t in range(3,201):
        B,C=[0,1],[2,t]
        for _ in range(2,130):
            for V in B,C: V.append(t*V[-1]-V[-2])
        if t%2:
            for m in range(2,130):
                if t%12==1 and m%2==0: continue
                test(odd_trace(t,m,B,C)); odd+=1
        else:
            u=t//2
            for L in range(1,u*u+1,2):
                if (u*u)%L or (4*u*u-1)%(4*L+1): continue
                for m in range(2,130):
                    test(even_trace(u,L,m,B,C)); even+=1
    print('even-trace cases',even,'odd-trace cases',odd)
