"""Verification of explicit denominators for the two Lucas recurrence families."""

def seq(t, sign, m):
    H, V = [0, 1], [2, t]
    for _ in range(2, m+1):
        for A in H, V:
            A.append(t*A[-1]+sign*A[-2])
    return H, V

def scale(n, v, triple):
    assert n%v == 0
    return tuple((n//v)*u for u in triple)

def easy(v):
    if v%2 == 0:
        return v//2, v, v
    assert v%4 == 3
    a = (v+1)//4
    return a, 2*v*a, 2*v*a

def shift1(n, q):
    assert (n+1)%q == 0 and q%4 == 3
    b, d = (n+1)//q, (q+1)//4
    return b*d, n*d, n*b*d

def shift3(n, q):
    x = (n+3)//4
    assert 4*x == n+3 and x%q == 0 and q%3 == 2
    return x, n*x*(q+1)//3, n*x*(q+1)//(3*q)

def raw(t, sign, m):
    assert m >= 3 and t%2
    H,V = seq(t, sign, m)
    n = H[m]
    if m%4 == 0:
        v=t*t+2*sign
        return scale(n,v,easy(v))
    if m%2 == 0:
        if sign == -1:
            return scale(n,H[m//2],raw(t,-1,m//2))
        return scale(n,n//t,raw(t*t+2,-1,m//2))
    if sign == -1:
        if m%6 != 1:
            return easy(n)
        j = (m-1)//2
        if j%2 and t%4 == 1:
            return shift1(n,H[j+1])
    else:
        j = (m-1)//2
        j += j%2
    return shift1(n,V[j & -j])

def quotient(t, sign, r, m):
    H,V = seq(t,sign,r*m)
    n = H[r*m]//H[r]
    if m == 2:
        assert n == V[r] and r >= 2
        if r%2 == 0:
            q=V[r & -r]
            return scale(n,q,easy(q))
        if r%3 == 0:
            return easy(n)
        v=n//t
        if sign == -1 or r%4 == 1:
            j=(r-1)//2
            j += j%2
            return scale(n,v,shift1(v,V[j & -j]))
        if r%6 == 5:
            return scale(n,v,easy(v))
        return scale(n,v,shift1(v,H[(r+1)//2]//t))
    if r%3:
        return raw(V[r],-(-sign)**r,m)
    if m%3:
        s=r
        while s%3 == 0: s//=3
        return scale(n,H[s*m]//H[s],raw(V[s],-(-sign)**s,m))
    v=H[3*r]//H[r]
    if (-sign)**r == 1:
        return scale(n,v,easy(v))
    q=t*t+4 if t%3 else H[3]//2
    return scale(n,v,shift3(v,q))

if __name__ == '__main__':
    num=0
    for t in range(1,26,2):
        for sign in ((1,) if t == 1 else (-1,1)):
            H,_=seq(t,sign,24*40)
            for r in range(1,25):
                for m in range(2 if r>1 else 3,41):
                    n,rem=divmod(H[m*r],H[r])
                    x,y,z=quotient(t,sign,r,m)
                    assert rem == 0 and n>1 and min(x,y,z)>0
                    assert 4*x*y*z == n*(x*y+x*z+y*z)
                    num += 1
    print(num,'verified triples')
