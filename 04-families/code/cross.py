"""Exhaustively verify the cross-quotient reductions in cross.md."""
from raw import seq


def check(t, sign, limit):
    H,V=seq(t,sign,limit)
    count=0
    for a in range(1,limit+1):
        for b in range(1,limit+1):
            if H[b]>V[a] and H[b]%V[a]==0:
                count+=1
                if V[a]==1:
                    assert t==sign==a==1
                else:
                    assert b%(2*a)==0
                    assert H[b]//V[a]==H[a]*(H[b]//H[2*a])
            if V[b]>H[a] and V[b]%H[a]==0:
                count+=1
                if H[a]==1:
                    assert a==1 or (t==sign==1 and a==2)
                elif H[a]==2:
                    assert t==sign==1 and a==3 and b%3==0
                    if b%2:
                        assert V[b]%4==0
                    else:
                        q=V[b & -b]
                        assert q%4==3 and (V[b]//2)%q==0
                else:
                    assert a%2==0 and b%(a//2)==0 and b%a!=0
                    assert H[a//2]==1 and H[a]==V[a//2]
    return count


if __name__=='__main__':
    count=sum(check(t,sign,200) for t in range(1,26,2)
              for sign in ((1,) if t==1 else (-1,1)))
    print(count,'valid cross-quotient reductions')
