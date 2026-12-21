# A quadratic-form algorithm for the Erdős–Straus problem

## What it proves

For an integer \(X\ge 2\), we can list exactly the primes \(p\le X\) for which
\[
4/p=1/x+1/y+1/z,\qquad x,y,z\in\mathbb Z_{>0}
\]
has no solution. We can return a witness for every other prime. The deterministic algorithm takes
\(O(X^{5/4}\log X)\) arithmetic operations on \(O(\log X)\)-bit integers and \(O(X)\) words of working space. It requires no prime factorization of the auxiliary integers. Arithmetic operations include division with remainder. The bound allows \(O(\log X)\) operations per extended Euclidean algorithm, integer square root or balanced-tree operation.

This is a finite decision theorem. It provides no guarantee that the output list is empty for arbitrary \(X\).

The reference point is B. Dahan, [*Sieve dimension and search depth for the Erdős–Straus conjecture*](https://arxiv.org/abs/2608.24035v2), §3.6. Theorem 3.20 gives a nearly linear Type II pass and identifies a quadratic cost in the Type I divisor scan. Theorem 3.21 reduces the overall bound to \(X^{2-o(1)}\) using an exceptional-set estimate. The argument here changes the Type I scan and requires no exceptional-set estimate. The parametrizations appear also in C. Pomerance and A. Weingartner, [*Exceptions to the Erdős–Straus–Schinzel conjecture*](https://arxiv.org/abs/2511.16817v2), §2. We give elementary derivations to make the ranges explicit. No priority claim is intended.

## Two complete marking rules

For prime \(p\), at least one denominator is divisible by \(p\), by clearing denominators. The least denominator is at most \(3p/4\). Thus exactly one or two denominators are divisible by \(p\).

We use the following observation. If \(h/c=1/x+1/y\) is reduced, write \(x=ga,y=gb\), with \((a,b)=1\). Because \((a+b,ab)=1\), reducing \((a+b)/(gab)\) shows there are positive integers \(d,q\) with
\[
c=dab,\qquad g=dq,\qquad a+b=qh.
\]

### Type I

Write the denominator divisible by \(p\) as \(pc\). Since \(1/x+1/y=(4c-1)/(pc)\) has reduced denominator coprime to \(p\), we have \(4c-1=ph\) and \((h,c)=1\). Apply the observation, ordering \(a\le b\). Then
\[
p=(4dab-1)/h,\qquad
f=4daq-p=(4da^2+1)/h.
\]
Also \(p\ge(4dab-1)/(a+b)\ge 3da/2\). So this rule suffices to catch every such prime. For all \(a,d\ge1\) with \(ad\le X\), mark
\[
n\equiv-f\pmod{4ad}
\quad\text{for each positive } f\mid 4da^2+1.
\tag{I}
\]
Every mark is sound. Set \(q=(n+f)/(4da)\), \(h=(4da^2+1)/f\), and \(b=hq-a=(hn+1)/(4da)>0\). The denominators are \(dqa,dqb,ndab\).

### Type II

If the denominators are \(x,py,pz\), with \(p\nmid x\), then
\((4x-p)/x=1/y+1/z\) is reduced. The observation gives
\(x=duv,\ y=dqu,\ z=dqv,\ u+v=qe\) with \(e=4x-p\), \(u\le v\).
As \(e\le u+v\le2uv\), we have \(p=4duv-e\ge2uv\). Mark
\[
n\equiv-e\pmod{4uv}
\quad\text{for } 1\le u\le v,\quad uv\le X,\quad e\mid u+v.
\tag{II}
\]
Every mark gives the denominators \(duv,ndqu,ndqv\) with \(d=(n+e)/(4uv)\), \(q=(u+v)/e\). For example, make lists of all positive divisors of integers through \(2X\) by appending every \(e\) to the entries indexed by its multiples. For linear space, instead loop over \(1\le u\le\sqrt X\), \(1\le e\le u+\lfloor X/u\rfloor\), then over \(q\) satisfying \(2u\le eq\le u+\lfloor X/u\rfloor\), putting \(v=eq-u\). The outer two loops cost \(O(X\log X)\).

### Cost of productive visits

Each Type I divisor costs \(O(1+X/(ad))\) to mark. Each Type II divisor costs \(O(1+X/(uv))\). All divisor arguments are \(O(X^2)\). For each fixed \(\epsilon>0\), the elementary bound \(\tau(m)\ll_\epsilon m^\epsilon\) follows by bounding \(k+1\le2^k\le\ell^{k\epsilon}\) at large primes \(\ell\) and absorbing finitely many smaller primes into the constant. Since
\[
\sum_{ab\le X}\left(1+\frac X{ab}\right)\ll X(1+\log X)^2,
\]
the total cost of productive visits is \(O_\epsilon(X^{1+2\epsilon}(1+\log X)^2)\), within the target for \(\epsilon=1/16\). This leaves the problem of *finding* the Type I divisors efficiently.

## A split scan for Type I

Write \(M=4da^2+1\). It is enough to visit each divisor \(e\le\sqrt M\) once and use both \(e\) and \(M/e\) as \(f\) in (I).

### Large d

For \(d>\sqrt X\), we have \(a\le\sqrt X\) and \(M\le4aX+1\). For each such \(a\), scan \(1\le e\le\sqrt{4aX+1}\). If \((e,2a)=1\), solve
\[
4a^2d\equiv-1\pmod e
\]
and visit the resulting arithmetic progression in \(\sqrt X<d\le X/a\). For \(e=1\) use the entire interval. Retain \(e^2\le M\). The outer scan uses
\(O(\sum_{a\le\sqrt X}\sqrt{aX})=O(X^{5/4})\) pairs. Each costs \(O(\log X)\) to set up. Even the discarded progression hits are actual divisors, already covered by the productive-visit bound.

### Small d

For each \(1\le d\le\sqrt X\), put
\[
E=\left\lfloor\sqrt{4X^2/d+1}\right\rfloor.
\]
A divisor \(e\le\sqrt M\) satisfies \(e\le E\), \((e,2d)=1\), and
\[
r^2\equiv-d\pmod e,\qquad r\equiv2da\pmod e.
\tag{1}
\]
Conversely, under the coprimality condition (1) implies \(e\mid M\), since \((2da)^2+d=dM\). Generate every distinct pair \((e,r\bmod e)\) satisfying the root congruence in (1) and the size and coprimality constraints. For each, iterate \(a\) in its unique residue class in \([1,X/d]\), retaining \(e^2\le M\). Use the whole interval if \(e=1\). Again every hit is an actual divisor. For fixed \((d,a,e)\), the root is unique, so the productive-visit bound applies once duplicates have been removed.

### Generating the roots by reduced forms

Loop over all integral positive definite forms
\[
Q(x,y)=Ax^2+2Bxy+Cy^2,\qquad
AC-B^2=d,\qquad |2B|\le A\le C.
\]
This uses \(A\le\sqrt{4d/3}\), \(|B|\le A/2\), and a divisibility test for \(C=(d+B^2)/A\). For each, loop over primitive vectors \(v=(x,y)\) with \(e=Q(v)\le E\). A containing rectangle is
\[
A x^2\le 2E,\qquad C y^2\le 2E,
\]
since \(2|Bxy|\le(Ax^2+Cy^2)/2\). Skip \((e,2d)>1\). Complete \(v\) by Bézout to a column pair \((v,w)\) of determinant one. With \(G=\left(\begin{smallmatrix}A&B\\ B&C\end{smallmatrix}\right)\), insert
\[
(e,\ v^{\mathsf T}G w\bmod e)
\]
into a balanced set local to \(d\). Any other such completion adds a multiple of \(v\) to \(w\), preserving the residue. The determinant identity
\(eQ(w)-(v^{\mathsf T}Gw)^2=d\) proves soundness.

For completeness, a required pair defines the positive definite integral matrix
\[
H=\begin{pmatrix}e&r\\r&(r^2+d)/e\end{pmatrix}
\]
of determinant \(d\). Pick a shortest nonzero integer vector for \(H\). It is primitive, so complete it to an oriented integral basis. Add an integer multiple of the first basis vector to the second to arrange \(|2B|\le A\) for the new matrix \(G\). Shortestness gives \(A\le C\). Thus \(G=S^{\mathsf T}HS\) for a determinant-one integer matrix \(S\), and the first column of \(S^{-1}\) is a primitive vector of \(G\)-norm \(e\). The second column recovers the cross term \(r\). This proves that the enumeration includes the required pair. The proof of completeness needs no shortest-vector subroutine.

### Cost of generating the roots

Scanning \(A,B\) costs \(O(d)\) per \(d\), hence \(O(X)\) overall. Each form's rectangle has
\[
O\big((1+\sqrt{E/A})(1+\sqrt{E/C})\big)=O(X/d)
\]
integer points. Indeed \(C\le d/A+A/4\le 2d\), \(E\ge 2d\) in this range, and \(AC\ge d\). For fixed \(d\) there are at most \(O(d)\) forms, so at most \(O(X)\) entries are stored at once. A sharper *aggregate* count gives the time bound. Over \(D\le d<2D\) there are
\[
O\left(\sum_{A\ll\sqrt D} A\cdot D/A\right)=O(D^{3/2})
\]
forms, because for fixed \(A,B\) there are \(O(D/A)\) choices of \(C\), each determining \(d\). Thus this block costs \(O(X\sqrt D)\) vector candidates. Summing over powers of two through \(\sqrt X\) gives \(O(X^{5/4})\) candidates. GCDs, Bézout completions, set insertions and progression setup each cost \(O(\log X)\). All intermediate values are polynomially bounded in \(X\) using the usual bounded Bézout coefficients.

A prime sieve and an array of marks and witnesses take \(O(X\log X)\) time and \(O(X)\) space. This finishes the stated bound. If every prime is marked, multiplying a witness's denominators by \(n/p\) for any prime divisor \(p\mid n\) gives a decomposition for every \(2\le n\le X\).
