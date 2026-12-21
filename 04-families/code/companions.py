"""Direct checks for nonunit integer quotients of the companion sequences."""
from raw import seq,scale,easy,shift1,shift3

def companion(t,sign,r,m):
    H,V=seq(t,sign,r*m)
    n,rem=divmod(V[r*m],V[r])
    assert rem == 0 and m%2
    if r%3:
        if m%3==0:
            return easy(n)
        T=V[r]
        new_sign=-(-sign)**r
        A,B=seq(T,new_sign,m)
        assert B[m]==T*n
        if new_sign==-1 or m%4==1:
            j=(m-1)//2
            j+=j%2
            return shift1(n,B[j & -j])
        if m%6==5: return easy(n)
        return shift1(n,A[(m+1)//2]//T)
    s=r
    while s%3==0: s//=3
    if m%3:
        v=V[s*m]//V[s]
        return scale(n,v,companion(t,sign,s,m))
    v=V[3*r]//V[r]
    if (-sign)**r==-1: return scale(n,v,easy(v))
    y=V[s]
    if y%3==0: return scale(n,3,easy(3))
    return scale(n,v,shift3(v,(y*y-3)//2))

if __name__=='__main__':
    count=0
    for t in range(1,26,2):
        for sign in ((1,) if t==1 else (-1,1)):
            H,V=seq(t,sign,24*39)
            for r in range(1,25):
                for m in range(3,40,2):
                    n=V[r*m]//V[r]
                    x,y,z=companion(t,sign,r,m)
                    assert n>1 and min(x,y,z)>0 and 4*x*y*z==n*(x*y+y*z+z*x)
                    count+=1
    print(count,'verified triples')
