"""Verify the normalized and full shifted constructions by integer arithmetic."""
def first_kind(index, value):
    x,y=1,value
    for _ in range(index):
        x,y=y,2*value*y-x
    return x

def exact(x,d):
    assert x % d == 0
    return x//d

def check(n,x,y,z):
    assert min(x,y,z)>0
    assert 4*x*y*z==n*(x*y+x*z+y*z)
    return x,y,z

def easy(n):
    if n%2==0:
        return check(n,n//2,n,n)
    if n%4==3:
        x=(n+1)//4
        return check(n,x,2*n*x,2*n*x)
    assert n%8==5
    x=(n+3)//4
    return check(n,x,n*x//2,n*x)

def normalized(w,k,j):
    assert j>=1 and w>=2
    s=2*k-1
    assert k%4==0 or (k%4==3 and w%2==1)
    assert (2*w+1)%s==0
    B,C=1,2*w-1
    for _ in range(j):
        B,C=C,2*w*C-B
    n=1+k*(B-1)
    e=j+(j%2)
    D=first_kind((e & -e)//2,w)
    b=2*D
    if k%4==0:
        x=exact(n+s,4)
        return n,check(n,x,exact(n*x*(b+1),s),exact(n*x*(b+1),b*s))
    q=exact(n+s,b)
    M=exact(n+q,4*s)
    return n,check(n,b*n*M,s*M,b*s*M)

if __name__=='__main__':
    count=0
    for w in range(2,121):
        for k in range(3,w+2):
            if (2*w+1)%(2*k-1) or not (k%4==0 or (k%4==3 and w%2==1)):
                continue
            for j in range(1,81):
                n,triple=normalized(w,k,j)
                if k==w+1:
                    assert n==first_kind(j+1,w)+first_kind(j,w)-w
                count+=1
    print('Normalized checks',count)
    count=0
    for u in range(4,101,4):
        for m in range(2,161):
            target=first_kind(m,u)-u+1
            if m%2:
                n,triple=normalized(2*u*u-1,u,m//2)
                assert n==target
            else:
                easy(target)
            count+=1
    print('Original shifts with 4 dividing the base',count)
    count=0
    for k in range(3,32,4):
        for c in range(1,501,2*k-1):
            if c%4==0:
                continue
            u=c*k
            for m in range(2,81):
                target=first_kind(m,u)-u+c
                if m%2:
                    n,triple=normalized(2*u*u-1,k,m//2)
                    assert c*n==target
                    check(target,*(c*x for x in triple))
                else:
                    easy(target)
                count+=1
    print('Full shifted checks',count)
    count=0
    for w in range(5,301,4):
        for k in range(3,w+1,4):
            s=2*k-1
            if (2*w-1)%s: continue
            C,E=1,2*w+1
            for j in range(1,161):
                C,E=E,2*w*E-C
                n=1+k*(C-1)
                if j%4:
                    easy(n)
                else:
                    b=2*first_kind((j & -j)//2,w)
                    q=exact(n+s,b)
                    M=exact(n+q,4*s)
                    check(n,b*n*M,s*M,b*s*M)
                count+=1
    print('Second normalized checks',count)
