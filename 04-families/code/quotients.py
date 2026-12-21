"""Construct a triple for any integer quotient above 1 of Fibonacci or Lucas terms.

Example: python3 quotients.py F 18 L 3
Without arguments check all four pairings, including index zero, through 300.
"""
from collections import Counter
import sys
from raw import seq, raw, quotient, easy, scale
from companions import companion

def construct(top, b, bottom, a, terms):
    if top not in terms or bottom not in terms or min(a,b)<0:
        raise ValueError('Use F or L with nonnegative indices.')
    F,L=terms['F'],terms['L']
    if terms[bottom][a]==0:
        raise ValueError('A zero denominator is not allowed.')
    n,rem=divmod(terms[top][b],terms[bottom][a])
    if rem or n<2:
        raise ValueError('The quotient must be an integer greater than 1.')
    if b==0:
        assert top=='L' and n==2
        return n,easy(2)
    if a==0:
        assert bottom=='L'
        bottom,a='F',3
    if terms[bottom][a]==1:
        triple=raw(1,1,b) if top=='F' else quotient(1,1,b,2)
    elif top=='F' and bottom=='F':
        assert b%a==0
        triple=quotient(1,1,a,b//a)
    elif top=='L' and bottom=='L':
        assert b%a==0 and (b//a)%2
        triple=companion(1,1,a,b//a)
    elif top=='F':
        assert b%(2*a)==0
        if b==2*a:
            triple=raw(1,1,a)
        else:
            triple=scale(n,F[b]//F[2*a],quotient(1,1,2*a,b//(2*a)))
    elif F[a]==2:
        assert b%3==0
        if b%2:
            triple=easy(n)
        else:
            d=b & -b
            triple=scale(n,L[d],easy(L[d]))
    else:
        d=a//2
        assert a==2*d and F[d]==1 and F[a]==L[d] and b%d==0 and (b//d)%2
        triple=companion(1,1,d,b//d)
    x,y,z=triple
    assert min(triple)>0 and 4*x*y*z==n*(x*y+y*z+z*x)
    return n,tuple(sorted(triple))

def sequences(limit):
    return dict(zip(('F','L'),seq(1,1,limit)))

def checks(limit=300):
    terms=sequences(limit)
    counts=Counter()
    for top,nums in terms.items():
        for bottom,dens in terms.items():
            for b,num in enumerate(nums):
                for a,den in enumerate(dens):
                    if den and num>den and num%den==0:
                        n,(x,y,z)=construct(top,b,bottom,a,terms)
                        assert n*den==num and min(x,y,z)>0
                        assert 4*x*y*z*den==num*(x*y+y*z+z*x)
                        counts[top+'/'+bottom]+=1
    print('Index pairs through',limit,dict(counts))
    print('Verified',sum(counts.values()),'triples across all pairings (values may overlap).')

if __name__=='__main__':
    if len(sys.argv)==1:
        checks()
    else:
        top,b,bottom,a=sys.argv[1:]
        a,b=int(a),int(b)
        print('n and denominators:',construct(top,b,bottom,a,sequences(max(3,a,b))))
