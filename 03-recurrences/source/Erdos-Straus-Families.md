# A complete construction on a family of recurrence sequences

The Erdős–Straus conjecture asks for positive integers \(x,y,z\) satisfying
\[
 \frac4n=\frac1x+\frac1y+\frac1z
\]
for every integer \(n\ge2\). Here is a family where every input can be solved, even though every finite list of algebraic formulas in the recurrence coordinates fails along some infinite progression. Later sections prove the latter assertion and give results for more general curves and for the frequency of solutions at quadratic values.

**Status.** This is a research draft. The argument does not cover arbitrary primes. Its proofs and computations have been checked internally. No external review or claim of priority is implied.

## The family

Let \(T_j\) be the Chebyshev polynomial of the first kind. Fix any integer \(u\ge3\) with \(u\equiv3\bmod4\), and write
\[
 S_j=T_j(u),\qquad
 S_0=1,\quad S_1=u,\quad S_{j+2}=2uS_{j+1}-S_j .
\]
**Theorem.** For every \(r=3^i\), \(i\ge0\), and every integer \(m>r\), the number
\[
 \boxed{n=S_m-S_r+1}
\]
has a three-term decomposition of \(4/n\). The proof also works for any positive odd \(r\) when \(m\) is even, \(r\mid m\), or \(\nu_3(m)<\nu_3(r)\), where \(\nu_3\) is the exponent of 3.

The special case \(u=3,\ r=1\) is
\[
 N_m=\frac{(3+2\sqrt2)^m+(3-2\sqrt2)^m}2-2,\qquad m\ge2.
\]
Its first values are \(15,97,575,3361\). It includes primes in the class \(1\bmod840\), such as \(3361\) and \(4478554081\). No primality assertion is needed in the proof.

**Size of the family.** The odd indices, which include the difficult residue classes, produce only \(O(X^{1/3})\) distinct inputs up to \(X\) as the parameters vary. In fact \(S_m\ge uS_{m-1}\ge u^m\), so \(n\ge(1-1/u)u^m\). Thus \(m=O(\log X)\). For \(m=3\) we have \(O(X^{1/3})\) choices of \(u\), and all \(m\ge5\) together give \(O(X^{1/5}(\log X)^2)\) choices of \(u,m,r\). The construction leaves the question for general primes open.

## Proof

With \(w=u+\sqrt{u^2-1}\) we have \(S_j=(w^j+w^{-j})/2\). Hence \(S_j\) is strictly increasing and
\[
 T_a(S_b)=S_{ab},\qquad 2S_a S_b=S_{a+b}+S_{a-b},\qquad S_{-j}=S_j.
\]
Because \(u\) is odd, \(S_j\equiv1\bmod8\) for even \(j\), and \(S_j\equiv u\bmod8\) for odd \(j\). This follows by induction from the recurrence, using \(u^2\equiv1\bmod8\).

**Even \(m\).** Then \(n\equiv3\bmod4\). Take \(x=(n+1)/4\) and \(y=z=2nx\).

**Odd \(m\) divisible by \(r\).** Set \(t=m/r\), \(U=S_r\), \(s=2U-1\). Of \((t-1)/2\) and \((t+1)/2\) let \(e\) be the even one and write \(e=2^k l\) with \(l\) odd, \(k\ge1\). Take
\[
 D=T_{2^k}(U),\qquad b=2D,\qquad q=\frac{n+s}{b}.
\]
To see that \(q\) is integral, factor
\[
 n+s=T_t(U)+U=2T_{(t-1)/2}(U)T_{(t+1)/2}(U).
\]
The factor \(T_e(U)=T_l(D)\) is divisible by \(D\), since \(T_l\) is an odd polynomial over the integers. The key to the choice of the power of two is that
\[
 2T_2(V)+1=(2V-1)(2V+1).
\]
Starting at \(V=U\) and repeatedly doubling the index proves \(s\mid 2D+1\). Thus \(bq=n+s\) gives \(q\equiv-n\bmod s\). Also \(D\equiv1\bmod4\) and \((n+s)/2\equiv U\equiv3\bmod4\), so \(q\equiv3\equiv-n\bmod4\). Since \(s\) is odd,
\[
 M=\frac{n+q}{4s}\ \text{is a positive integer}.
\]
The denominators are
\[
 \boxed{bnM,\quad sM,\quad bsM}.
\]
Indeed \(4bsM=bn+bq=bn+n+s\). This is exactly the cleared equation. For example \(u=3,\ r=1,\ m=5\) gives \(D=17,\ q=99,\ M=173\).

**Odd \(m\) with \(\nu_3(m)<\nu_3(r)\).** Set \(d=3^{\nu_3(m)}\), \(V=S_d\), \(q=2V+1\equiv7\bmod8\). The sequence \(T_j(V)\) modulo \(q\) repeats with period dividing three. Indeed its first four terms reduce to \(1,-1/2,-1/2,1\), and the recurrence gives the next term \(-1/2\). Since \(3\nmid m/d\) and \(3\mid r/d\), we have \(S_m\equiv-1/2\), \(S_r\equiv1\bmod q\), and hence \(q\mid 2n+1\). Set
\[
 b=(2n+1)/q,\qquad M=(q+1)/8.
\]
Use denominators \(Mb,2Mn,2Mbn\). Clearing denominators gives \(8Mb=2n+b+1\).

For \(r\) a power of three the cases exhaust \(m>r\), proving the theorem. \(\square\)

## Why a changing index is useful

For fixed \(u,r\), set \(j=m-r\). The input is the value of
\[
 F(S,T)=S_r S+(u^2-1)B_r T-S_r+1,\qquad
 S_j+B_j\sqrt{u^2-1}=w^j
\]
at \((S_j,B_j)\). It equals 1 at \((1,0)\) and remains positive on the whole forward real arc \(S^2-(u^2-1)T^2=1,\ S\ge1,\ T\ge0\). By the algebraic-formula theorem in Section 3 every finite list of fixed algebraic equations for the denominators in these coordinates misses all sufficiently large multiples of some integer in the index \(j\). Translating by \(r\) is an invertible integral change of coordinates, so the assertion also holds in the original coordinates of index \(m\). The construction above can use arbitrarily large powers of two in the subindex. It avoids this limitation of fixed lists.

Even at the elementary level, for every fixed modulus \(A\) the recurrence matrix has determinant one and a finite period modulo \(A\). Thus infinitely many terms are congruent to 1 modulo \(A\). In particular no finite set of the seven standard congruence families for prime inputs can cover this sequence, by the square obstruction of [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010).

## Reproducible verification

The program **construct.py** computes the triple in the theorem using binary doubling for the recurrence, with no need to factor \(n\). The program **chebyshev.py** uses a linear recurrence instead and verifies the cleared equation in 16,975 cases with \(u=3,7,\ldots,99\), powers of three \(r<m\le160\), followed by a separate run through \(m=1000\) at \(u=3\). These runs overlap. For \(u=3,r=1,m=5\), the sorted triple is
\[
  \frac4{3361}=\frac1{865}+\frac1{29410}+\frac1{19769402}.
\]

## A further set of odd indices

For any odd \(m>r\ge1\) with \(r\) odd let \(g\) be any common divisor, \(a=m/g\), \(b'=r/g\). For odd \(i>1\) put \(v(i)=\max(\nu_2(i-1),\nu_2(i+1))\), and \(v(1)=\infty\). The same construction works whenever \(v(a)<v(b')\). In particular \(g=r\) recovers the odd multiple case when \(r\mid m\).

Indeed take \(U=S_g\), \(e=2^{v(a)-1}\), \(D=T_e(U)\), \(s=2U-1\). Then \(a\equiv2e\pm1\bmod4e\) and \(b'\equiv\pm1\bmod4e\). The product identity gives
\[
 T_{2e+j}(U)+T_j(U)=2D\,T_{e+j}(U)
\]
for every integer \(j\), extending the indices by symmetry. Thus shifting the index by \(2e\) negates the residue modulo \(D\), and shifting by \(4e\) preserves it. It follows that \(S_m\equiv-U\) and \(S_r\equiv U\bmod D\). Hence \(2D\mid n+s\), since \(D\) is odd. As before \(s\mid2D+1\) and \((n+s)/2\equiv U\bmod4\), so \(q=(n+s)/(2D)\) has residue \(-n\bmod4s\). The same boxed denominators work with \(b=2D\).

\clearpage

# Polynomial formulas on a line and a Pell conic

A formula of length \(k\) has \(k\) rational functions over \(\mathbb Q\) as denominators. It works at an input if their values are positive integers and their reciprocals sum to the required fraction. The question here is which *fixed* formulas continue to work on an infinite family of inputs.

## The exact length on a line

Let \(m\ge3\), and let \(F\in\mathbb Z[T]\) have positive leading coefficient and \(F(0)=1\). The least length of a formula for \(m/F(t)\) working for every sufficiently large positive multiple of some \(M\) is given by the following table, with the first applicable row taking precedence.

| Condition | Least length |
|---|---|
| Some irreducible factor of \(F\), taken with positive leading coefficient in \(\mathbb Z[T]\), has constant term \(-1\) | \(2\) |
| \(F\) has a positive real zero | \(3\) |
| Neither condition holds | \(m\) |

The upper bounds use polynomial formulas. The lower bounds apply even if one can choose among a finite list of formulas at each input and only asks for success along some sequence \(t_j\to\infty\) eventually divisible by every fixed positive integer.

**Proof.** A formula working on an infinite subsequence gives a rational-function identity. Each entry is a polynomial. Indeed, divide it into a polynomial part and a proper fraction. After clearing the polynomial part's coefficient denominators, the proper fraction is integral on that subsequence and tends to zero. It must vanish identically. Moreover each entry takes an integer value at zero, since the arguments eventually clear every coefficient denominator. All entries are eventually positive. A single denominator would have to be \(F/m\), which fails at zero.

For two terms, the identity gives
\[
 (mx-F)(my-F)=F^2.
\]
Both factors have positive leading coefficient. At zero, if \(x(0),y(0)\) are nonzero then their reciprocal sum is at most two. Thus both vanish by the cleared identity, and the factors above equal \(-1\) at zero. Factoring over \(\mathbb Q[T]\), this requires an irreducible factor of \(F\) with positive leading coefficient and negative constant term. Each primitive integral factor has constant term \(\pm1\). Conversely write \(F=AB\) with both leading coefficients positive and both constant terms \(-1\). Then \(x=A(B+1)/m\) and \(y=F(B+1)/m\) work on sufficiently large multiples of \(m\).

For three terms, choose an irreducible factor \(G\) of positive leading coefficient having a positive real zero. Its zero is simple, even when the zero of \(F\) is repeated. Choose a rational \(r>0\) with \(C=-G(r)>0\), and set
\[
 Q=\frac{G+C}{T-r},\qquad x=\frac{TQ}{m},\qquad
 u=\frac{T}{mr},\qquad v=\frac{x}{C}.
\]
These are polynomials and \(mx-G=rQ+C=x/u+x/v\). Hence the denominators
\[
 (F/G)x,\qquad F u,\qquad F v
\]
give the desired identity. All three vanish at zero and are eventually positive, so a common coefficient denominator suffices for \(M\).

If \(F\) has no positive real zero, it is positive on \([0,\infty)\). All denominator polynomials stay positive throughout this interval. Otherwise just to the right of their largest nonnegative zero, each denominator is at least \(F/m\), which excludes that zero by continuity. At zero, the reciprocal sum of \(k\) positive integers is at most \(k\). Thus \(k\ge m\), attained by \(m\) copies of \(F\). An arithmetic progression of multiples contains a sequence \(M j!\), so the stronger necessary conditions apply to the original question. \(\square\)

For general \(F(0)=N>0\) the same reasoning gives a three-term criterion. A formula exists precisely if \(F\) has a positive real zero or \(m/N\) already has a three-term decomposition. In the latter case multiply its denominators by \(F/N\).

For example \(F(T)=T^2-3T+1\) requires three terms for \(m=4\). The choice \(r=1\) gives \(x=T(T-2)/4,\ u=T/4,\ v=x\). Values with \(T\) divisible by \(4\) and \(T\ge4\) are all covered. The subfamily \(T=j!\) eventually gives inputs congruent to 1 modulo every fixed modulus.

## A contrasting obstruction on a Pell conic

Let \(D>1\) be a nonsquare integer and \(R=\mathbb Q[S,T]/(S^2-DT^2-1)\). Write \(O=(1,0)\). Take \(\epsilon>1\) in \(\mathbb Z[\sqrt D]\) of norm one and write
\[
 S_j+T_j\sqrt D=\epsilon^j,\qquad P_j=(S_j,T_j).
\]
Let \(F\in R\) be a nonconstant affine linear function with integer coefficients, \(F(O)=1\), positive for large \(j\), and with **no rational zero on the conic**.

**Theorem.** For every finite list of triples of rational functions on the conic, there is a positive integer \(M\) such that none works for \(4/F(P_j)\) at any sufficiently large multiple \(j\) of \(M\). This can happen even if \(F\) has two simple real zeros between \(O\) and the positive end. Four terms always suffice.

**Arithmetic of the parameter.** Over \(K=\mathbb Q(\sqrt D)\), put \(w=S+T\sqrt D\). Then \(w^{-1}=S-T\sqrt D\) and \(R\otimes K=K[w,w^{-1}]\). An element of \(R\) is a Laurent polynomial whose coefficients at opposite exponents are conjugate. Conversely every such Laurent polynomial lies in \(R\). The largest exponent defines a degree on nonzero elements, additive under multiplication. Degree zero means a rational constant. Degree one means nonconstant affine linear. Each degree-one element has two geometric zeros in \(w\ne0\) counted with multiplicity.

Any rational function taking integer values at infinitely many \(P_j\) lies in \(R\). Write the function over \(K\) in coprime Laurent numerator and denominator form \(A/B\), clearing coefficients into \(\mathbb Z[\sqrt D]\). Bézout gives \(U A+V B=c\) for integral Laurent polynomials and a nonzero constant \(c\) after clearing denominators. At every successful index, \(B(\epsilon^j)\) divides \(c\) in \(\mathbb Z[\sqrt D]\). If the extreme exponents of \(B\) are \(b>a\), its absolute norm grows as a positive constant times \(\epsilon^{j(b-a)}\), using conjugation \(\epsilon\mapsto\epsilon^{-1}\). This is impossible. Thus \(B\) is a monomial, and descent gives membership in \(R\).

Every \(g\in R\) with \(g(O)\notin\mathbb Z\) is nonintegral at all \(P_j\) with \(j\) divisible by a suitable positive integer. Indeed, modulo a coefficient denominator, \(\epsilon\) is a unit in a finite ring, so some power equals one. It therefore suffices to rule out identities in \(R\) with denominators integral at \(O\) and eventually positive at \(P_j\). Any other triple either succeeds at finitely many indices or is excluded by such a period.

**A sign lemma.** If \(L\) is degree one, positive at \(O\) and eventually positive, every divisor of \(L^2\) in \(R\) that is eventually positive is positive at \(O\). A divisor has degree zero, one or two. Degree zero and two are immediate. In degree one its pair of zeros either agrees with that of \(L\), making it a scalar multiple of \(L\), or is a double zero. A double zero cannot change sign along \(1\le w<\infty\). The same conclusion holds for divisors of \(F^2 L^2\) if \(F,L\) are nonproportional. Indeed \(F\) generates a prime ideal, since cutting the conic by its line gives an irreducible quadratic over \(\mathbb Q\). Strip the powers of \(F\) from the divisor and apply the first statement.

**Proof of the theorem.** Assume such an identity exists, with denominators \(x,y,z\). Each is eventually at least \(F/4\), and at least one has degree one by comparison at infinity. In each case we show that all three are positive at \(O\), contradicting the sum 4 there.

If a denominator equals \(aF\) for a constant \(a\), then \(a>0\), and the other two satisfy
\[
 (c y-F)(c z-F)=F^2,\qquad c=4-1/a>0.
\]
The factors are eventually positive, so the sign lemma gives the desired conclusion.

Otherwise take \(x\) of degree one and put \(h=4x-F\). If \(h\) is constant, it is positive and \(x(O)>0\). Then
\[
 (h y-Fx)(h z-Fx)=F^2 x^2.
\]
The same argument applies with \(L=x\).

In the remaining case \(h\) has degree one. Since \(h/(Fx)=1/y+1/z\), we may take \(y\) also of degree one. Clearing the original equation shows that \(F\mid xyz\), and primality forces \(z=F u\). Define
\[
 W=4xy-F(x+y),\qquad xy=u W,\qquad F(x+y)=(4u-1)W.
\]
Both \(u,W\) are eventually positive and their degrees sum to two. Constant \(u\) has already been covered. If \(W\) is constant, then
\[
 (4x-F)(4y-F)=F^2+4W>0
\]
on the whole real arc, so both factors stay positive there. Then \(x(O),y(O)>0\), and \(z(O)>0\) follows from \(u=xy/W\).

Finally suppose \(u,W\) have degree one. Since \(F\nmid xy\), we have \(F\nmid W\), hence \(4u-1=cF\) for a positive constant \(c\). Thus \(x+y=cW\) and, with \(L=1+cF\),
\[
 (4cx-L)(4cy-L)=L^2.
\]
Again the factors are eventually positive, since \(1/x+1/y=4c/L\). The sign lemma gives positivity at \(O\), as required. \(\square\)

## An explicit sequence with two real zeros

Take \(D=2\), \(\epsilon=3+2\sqrt2\), and \(F=3S-4T-2\). Eliminating \(S\) from \(F=0\) on the conic gives \(2T^2-16T+5=0\), so the roots are \(4\pm3\sqrt{6}/2\). Both lie on the positive arc and neither is rational. At the integral points,
\[
 n_j=F(P_j)=S_{j-1}-2.
\]
For example \(n_6=3361\) and \(n_{14}=4478554081\) are primes congruent to \(1\bmod840\).

The theorem limits rational functions of the **full index coordinates** \((S_j,T_j)\). Other constructions give actual solutions on parts of this sequence. For odd \(j\ge3\), \(n_j\equiv3\bmod4\) since \(\epsilon^2\equiv1\bmod4\), so the usual two-term identity applies. For \(j=2k\), put \(a=2T_k-S_k\). Squaring \((\sqrt2-1)\epsilon^k\), of norm \(-1\), gives \(n_{2k}=2a^2-1\). For even \(k\ge2\), \(a\equiv-1\bmod4\), so the preceding polynomial construction with \(F(T)=2T^2-4T+1\) and \(T=a+1\) yields
\[
 x=a(a+1)/2,\qquad y=n_{2k}(a+1)/4,\qquad z=n_{2k}x.
\]
Section 1 solves the full sequence, and Section 4 gives additional divisibility and multiplicity results. The formulas do not imply infinitude of primes among these values.

## Why the rational-zero hypothesis matters

On \(S^2-3T^2=1\), let \(\epsilon=2+\sqrt3\) and \(F=4S-5T-3\). The zeros on the positive arc are \((2,1)\) and \((26/23,7/23)\). Here a single formula works at every positive multiple of four in the index. Put
\[
 U=(S+1-3T)/2,\qquad V=(47S-99T-23)/24,\qquad
 x=(F+7)/4.
\]
The conic relation gives \(Fx=2UV\). For
\[
 y=2U(V-1)/7,\qquad z=Fx(1-V)/7
\]
we have \((7y-Fx)(7z-Fx)=(-2U)(-2UV^2)=(Fx)^2\), as required. At \(j=4\) the point is \((97,56)\). There and beyond, \(U,V<0\) and \(F>0\), by substituting \(S=\sqrt{1+3T^2}\) for \(T\ge56\). For \(j=4k\), multiplication by \(97+56\sqrt3\) preserves \(S\equiv1\bmod24\) and \(T\equiv0\bmod8\), so \(U,V,x\) are integral. Modulo seven we have \((S,T)\equiv((-1)^k,0)\). Thus \(U,V\) are both zero or both one modulo seven, making \(y,z\) integral. At \(j=4\) this gives \((x,y,z)=(28,430,18060)\) for \(F=105\).

\clearpage

# Algebraic formulas on a Pell conic

Use the same conic \(S^2-DT^2=1\), with \(O=(1,0)\), \(\epsilon>1\) and \(P_j\) as above. Let \(F\) now be **any** polynomial in \(S,T\) over \(\mathbb Z\), with \(F(O)=1\) and \(F(P_j)>0\) for large \(j\). On the positive real arc write
\[
 P(w)=\left(\frac{w+w^{-1}}2,\frac{w-w^{-1}}{2\sqrt D}\right),
 \qquad w\ge1.
\]
Thus \(P_j=P(\epsilon^j)\). We allow each denominator to be any integer root of an equation \(A(S_j,T_j,Y)=0\) from a fixed finite list. Each polynomial over \(\mathbb Q\) must retain positive degree in \(Y\) on restriction to the conic.

**Theorem.** Such a list supplies three positive unit fractions for \(4/F(P_j)\) at every sufficiently large multiple of some integer \(M\) if and only if \(F\) vanishes somewhere on the positive arc. With a zero, polynomial formulas in the quarter-index coordinates \(P_{j/4}\) suffice. Without a zero, each finite list fails at *every* sufficiently large multiple of a suitable \(M\).

## Construction from a real zero

Write
\[
 [2](S,T)=(S^2+DT^2,2ST),\qquad [2]P(w)=P(w^2).
\]
The pullback \(F([2](S,T))\) can be written on the conic as a homogeneous binary form of even degree by multiplying lower-degree terms by powers of \(S^2-DT^2\). Factor this form over \(\mathbb Q\). Choose an irreducible homogeneous factor \(H\) vanishing on the positive arc, with sign chosen so that it is eventually positive. Its zero there is simple. Indeed the slope \(T/S\) increases from 0 to \(1/\sqrt D\), and the corresponding univariate irreducible factor is separable.

Pull back once more. The homogeneous even-degree form \(G=H\circ[2]\) is negative on some open subinterval of the arc. Choose a rational slope \(r\in(0,1/\sqrt D)\) in that subinterval, and with \(2d=\deg G\) put
\[
 C=-G(1,r)/(1-Dr^2)^d>0,\qquad L=T-rS.
\]
The homogeneous form \(G+C(S^2-DT^2)^d\) vanishes at \((1,r)\), so it is \(LQ\) for a polynomial \(Q\) over \(\mathbb Q\). Both \(L,Q\) are eventually positive on the arc. On the conic put
\[
 x=(L+r)Q/4,\qquad u=(L+r)/(4r),\qquad v=x/C.
\]
Then \(4x-G=rQ+C=x/u+x/v\). Thus \((x,Gu,Gv)\) works for \(4/G\). Multiply these entries by the polynomial cofactor \((F\circ[2]\circ[2])/G\) on the conic, which is eventually positive. All three resulting polynomials vanish at \(O\). Evaluating at \(P_{j/4}\) gives integers whenever \(j/4\) is a multiple of the period of \(\epsilon\) modulo a common coefficient denominator. These coordinates are algebraic over the full-index coordinates because the map \([2]\circ[2]\) is finite. Clearing coefficients in the resulting algebraic equations gives the required list.

## Necessity, including the finite-list assertion

Suppose there is no zero on the arc and a fixed list succeeds at indices \(j_i\to\infty\) with \(i!\mid j_i\). Fix three equations on an infinite subsequence. Impose these, the conic equation and the cleared reciprocal identity in the coordinates \((S,T,x,y,z)\). The projection to the conic has finite fibers except possibly at finitely many points. Some geometrically irreducible curve component therefore contains infinitely many of the successful integral points. It is defined over \(\mathbb Q\), since any distinct Galois conjugate would contain the same infinitely many points.

By Siegel's theorem on integral points, in the form stated in [Nguyen Van Chau, Theorem 2.1(i)](https://arxiv.org/abs/1502.00328v3), its smooth projective model has genus zero and at most two geometric points at infinity. The nonconstant function \(w=S+T\sqrt D\) and its inverse are regular on the affine curve. Thus its zeros and poles give exactly those two points. Over \(\overline{\mathbb Q}\), choose a coordinate \(t\) on the projective line vanishing at the zero of \(w\) and having its pole at the pole of \(w\). Then \(w=\lambda t^d\) for some \(d\ge1\), and \(x,y,z\) are Laurent polynomials in \(t\), since they have no other poles.

For large \(i\), put \(h_i=j_i/d\). On an infinite subsequence we have \(t=\rho\epsilon^{h_i}\) with a single \(\rho\) satisfying \(\rho^d=1/\lambda\). After substituting \(t=\rho v\), the three Laurent polynomials have coefficients in \(\mathbb Q(\sqrt D)\), by interpolation from their integer values at distinct \(v=\epsilon^{h_i}\). Conjugating those values shows that opposite coefficients are conjugates. They thus belong to the rational Pell coordinate ring in \((v+v^{-1})/2,(v-v^{-1})/(2\sqrt D)\). Since every fixed positive integer eventually divides \(h_i\), reduction modulo coefficient denominators as above shows that all three values at \(v=1\) are integral.

The input on this branch is \(F(P(v^d))\), positive on \(v\ge1\). The three Laurent polynomials are eventually positive. Each remains positive down to \(v=1\), by the same largest-zero argument as on the line. Three positive unit fractions cannot sum to four there. This contradiction also proves the final assertion, since its negation would allow us to choose the successful indices with \(i!\mid j_i\). \(\square\)

**Example.** In the family \(n_j=S_{j-1}-2\) with \(D=2\), the linear function vanishes twice on the positive arc, and the half-index construction already suffices at multiples of four. But apply the theorem with the index shifted by two. Now \(n_{j+2}=3S_j+4T_j-2\) starts at 1 and stays positive throughout the arc. Translation by two is an invertible integer linear change of Pell coordinates. Hence for every fixed list of algebraic equations in the original coordinates there exists \(M\) such that no sufficiently large index congruent to \(2\bmod M\) is covered. This conclusion limits the formulas and says nothing about the existence of individual decompositions.

\clearpage

# Multiplicity and both divisibility patterns in the Pell example

Consider the special sequence of Section 1, with the indexing of Section 2 shifted by \(m=j-1\). Write
\[
 (1+\sqrt2)^m=a_m+b_m\sqrt2,\qquad
 N_m=S_m-2=a_m^2+2b_m^2-2 \qquad (m\ge2).
\]
The obstruction for functions of the full coordinates \((S_j,T_j)\) suggests using divisors of the index itself.

**Theorem.** For every \(m\ge2\) there is a solution for \(4/N_m\) with exactly two denominators divisible by \(N_m\). At odd \(m\ge3\) there is also a solution with exactly one such denominator. Whenever \(m\) has a prime divisor not congruent to \(1\bmod8\), there are at least
\[
 c\,3^{\tau(m)}
\]
distinct unordered solutions with exactly two denominators divisible by \(N_m\), for an absolute constant \(c>0\), where \(\tau\) counts positive divisors. Thus the number of indices outside the multiplicity estimate in any interval of length \(X\) is \(O(X/(\log X)^{3/4})\). The exceptional bound counts indices, not the exponentially larger values \(N_m\).

## Three explicit rules

In what follows put \(n=N_m\). The norm identity \(a_m^2-2b_m^2=(-1)^m\) gives
\[
 \begin{array}{ll}
 n+1=4b_m^2 & (m\text{ even}),\\
 n+1=2a_m^2,\quad n+3=4b_m^2 & (m\text{ odd}).
 \end{array}
\]
For \(m\) odd and \(h\mid m\), both \(a_h\mid a_m\) and \(b_h\mid b_m\), by expanding the odd power \((a_h+b_h\sqrt2)^{m/h}\). For odd \(h\),
\[
 a_h\equiv3\bmod4\ \text{if }h\equiv3\bmod4,\qquad
 b_h\equiv-1\bmod3\ \text{if }h\equiv3,5\bmod8.
\]
The first assertion follows from \((3+2\sqrt2)^2\equiv1\bmod4\), and the second by listing \(b_1,b_3,b_5,b_7=1,5,29,169\) and using \((1+\sqrt2)^8\equiv1\bmod3\).

* If \(m\) is even, take \(x=b_m^2\). Then \(4/n-1/x=1/(nx)\). For each \(D\mid x^2\) take \(y=n(x+D)\), \(z=n(x+x^2/D)\).
* If \(m\) is odd and has a divisor \(h\equiv3\bmod4\), take \(q=a_h\), or any divisor \(q\equiv3\bmod4\) of \(a_m^2\). Then \(q\mid n+1\). Put \(d=(q+1)/4,\ b=(n+1)/q\). The denominators \(db,nd,ndb\) work, since \(4db=n+1+b\). The nonmultiple \(db=(n+1)(1+1/q)/4<n\) determines \(q\).
* If \(m\) is odd and has a divisor \(h\equiv5\bmod8\), take \(x=b_m^2\), so \(4/n-1/x=3/(nx)\). Choose coprime \(s,u\) with \(su\mid x,\ s+u\equiv0\bmod3\). One choice is \(s=b_h,u=1\). The denominators
  \[
    y=\frac{nx(s+u)}{3u},\qquad z=\frac{nx(s+u)}{3s}
  \]
  work. Their ratio recovers \(s/u\) up to inversion.

In the first and third cases \(x<n\), and in all three cases the other two denominators are multiples of \(n\). These rules cover exactly the stated sufficient condition if one uses just the divisor tests on the index. The rules on the values \(a_m,b_m\) can cover further indices.

## Completing the second divisibility pattern by the shift five

For \(m>1\) odd and \(3\nmid m\), the proof of Section 1 gives an extra simplification. We have \(n\equiv1\bmod40\). The assertion at 8 was proved there. For the assertion at 5, we have \((1+\sqrt2)^6\equiv-1\bmod5\) in the quadratic ring. Thus \(2m\equiv\pm2\bmod12\) gives \(S_m\equiv3\bmod5\).

Take \(e\) to be the even member of \((m-1)/2,(m+1)/2\). Let \(2^k\) be the exact power of two dividing \(e\) and put \(D=S_{2^k}\). Then \(D\equiv17\bmod20\), by \(S_2=17\) and \(S_{2i}=2S_i^2-1\). Section 1 gives
\[
 q=\frac{n+5}{2D}\in\mathbb Z_{>0}.
\]
Since \((n+5)/2\equiv3\bmod20\), we have \(q\equiv19\bmod20\). Put \(b=2D,\ d=(q+1)/20\). The identity \(20db=n+5+b\) gives denominators
\[
 5db,\quad 5dn,\quad bdn.
\]
Here \(5db=(n+5)(1+1/q)/4<n\) since \(q\ge19\) and \(n\ge97\). This gives a solution with exactly two denominators divisible by \(n\). For odd \(m\) divisible by 3 the second of the three explicit rules applies with \(h=3\), and for even \(m\) the first rule applies. Thus every term has the asserted solution. In fact at every odd \(m\ge3\) the construction in Section 1 also gives a solution with exactly **one** multiple. In its notation \(s=5<n\), \(sM=(n+q)/4<n\), and \(4bsM=bn+n+s\) excludes \(n\mid bsM\).

## Multiplicity

Let \(\omega\) count distinct prime factors. The first rule gives at least \(5^{\omega(b_m)}/2\) solutions, since a complementary pair of divisors of \(b_m^4\) gives one solution. In the second rule \(a_h\) supplies at least one prime \(3\bmod4\). Give each prime of \(a_m\) an exponent \(0,1,2\), choosing the exponent at that particular prime last to obtain \(3\bmod4\). This gives at least \(3^{\omega(a_m)-1}\) distinct choices of \(q\). In the third rule \(3\nmid b_m\) and at least one prime dividing \(b_m\) is \(2\bmod3\). Give each prime of \(b_m\) a signed exponent from \(-2\) to 2 in \(s/u\), choosing the last sign parity at that prime to get \(-1\bmod3\). There are at least \(5^{\omega(b_m)-1}/2\) solutions.

To relate these counts to the index, \(b_m\) is the Lucas sequence for the pair \(1+\sqrt2,1-\sqrt2\), whose sum and product are the coprime nonzero integers \(2,-1\) and whose ratio is not a root of unity. The primitive divisor theorem of Bilu, Hanrot and Voutier (*Existence of primitive divisors of Lucas and Lehmer numbers*, 2001) gives a prime dividing \(b_d\) but no earlier positive term for each \(d>30\). Since \(b_d\mid b_m\) for \(d\mid m\), these primes give \(\omega(b_m)\ge\tau(m)-30\). Similarly \(b_{2d}=2a_d b_d\). For \(2d>30\) its primitive divisor divides \(a_d\), since \(2\mid b_2\). For odd \(m\) we obtain \(\omega(a_m)\ge\tau(m)-15\) by using \(d\mid m\). This proves the multiplicity estimate.

Every prime divisor of an index outside the three rules is \(1\bmod8\). To count it, sieve the interval by primes not \(1\bmod8\) up to \(X^{1/u}\) for a sufficiently large fixed \(u\). The counts of multiples of \(d\) are \(X/d+O(1)\) uniformly. The upper fundamental lemma at level \(X^{1/2}\), with Mertens' theorem in fixed progressions giving sieve dimension \(3/4\), bounds the count by
\[
 \ll X\prod_{\substack{\ell\le X^{1/u}\\\ell\ {\rm prime}\\
                  \ell\not\equiv1\bmod8}}(1-1/\ell)+X^{1/2}
 \ll X/(\log X)^{3/4}.
\]
This proves the distribution bound. \(\square\)

For example \(m=17\) is outside the index test. Nevertheless \(103\mid a_{17}=1607521\) gives a valid second-rule choice. The same choice works whenever \(m\) is an odd multiple of 17.

## Additional multiplicity from neighboring indices

Write \(\tau_o(j)\) for the number of odd divisors of \(j\). Denote by \(R_i(n)\) the number of unordered solutions with exactly \(i\) denominators divisible by \(n\), for \(i=1,2\). In fact the special Pell sequence satisfies, with absolute implied constants,
\[
\begin{aligned}
 R_1(N_m),\,R_2(N_m)&\gg 5^{\tau(m)} &&(2\mid m),\\
 R_1(N_m)&\gg 2^{\tau_o(m-1)+\tau_o(m+1)} &&(2\nmid m),\\
 R_2(N_m)&\gg 2^{\tau_o(m-1)+\tau_o(m+1)} &&((m,6)=1).
\end{aligned}
\]
For even \(m\), the first rule and primitive divisors prove the bound for \(R_2\). For \(R_1\), write \(x=b_m^2\). Choose any \(D\mid x^2\) and put
\[
 y=nx+D,\qquad z=nx+n^2x^2/D.
\]
Then \(1/y+1/z=1/(nx)\). Since \((n,x)=1\), only \(z\) is divisible by \(n\), and the larger nonmultiple recovers \(D\). This proves the first line.

Now take \(m\) odd. Use \(D\) and \(q_0=(n+5)/(2D)\) from the shift-five argument, now also allowing \(3\mid m\). Then \(q_0\equiv-n\bmod20\) by Section 1. This is a unit class since \(n=2a_m^2-1\) cannot be divisible by 5. For any divisor \(f\mid q_0\) congruent to \(1\bmod20\), set \(q=q_0/f,\ b=2Df\). Then \(bq=n+5\). With \(M=(n+q)/20\), the first construction gives \(bnM,5M,5bM\), of which the smaller nonmultiple \(5M\) recovers \(q\). Indeed \(5M<n\) and \(4\cdot5bM=bn+n+5\) prevents \(n\mid 5bM\). When \(3\nmid m\), we also have \(q\equiv-1\bmod20\) and can use the second construction above, with \(d=(q+1)/20\). Its unique nonmultiple \((n+5)(1+1/q)/4\) recovers \(q\).

There are \(\gg2^{\omega(q_0)}\) choices of \(f\). Group the distinct primes of \(q_0\) by their eight possible unit classes modulo 20. In each group of \(h\) primes take a subset of cardinality divisible by four. This gives at least \(2^h/8\) choices, since for \(h=3\) every cardinality modulo four occurs at least once and each next prime at least doubles the minimum of the four counts. The bound also holds for \(h<3\). Every unit class has fourth power one.

Finally \((n+5)/2=a_{m-1}a_{m+1}\). For either \(j=m-1\) or \(j=m+1\), each \(d\mid j\) with \(j/d\) odd and \(d>15\) gives a primitive prime of \(b_{2d}\) dividing \(a_d\mid a_j\). The two sets of \(d\)'s are disjoint because the two indices have different 2-adic valuations. Write \(D=a_H\), with \(H\) the larger of the exact powers of two in \(m-1,m+1\). Apart from \(d=H\), none of these primes can divide \(D\). Indeed divisibility of \(b_v\) by an odd prime is equivalent to the order of \((1+\sqrt2)/(1-\sqrt2)\) in the unit group of the quadratic ring modulo that prime dividing \(v\). A primitive prime of \(b_{2d}\) has order exactly \(2d\), so if it divides \(a_H\) then \(d\mid H\) but \(2d\nmid H\), forcing \(d=H\). It follows that
\[
 \omega(q_0)\ge\tau_o(m-1)+\tau_o(m+1)-31.
\]
This proves the two remaining bounds. \(\square\)

## Many solutions beyond any fixed algebraic list

Apply the last example in Section 3 to any finite list of polynomial equations for the denominators in the coordinates of this family. It gives an integer \(M\) such that all sufficiently large \(m\equiv1\bmod M\) defeat the list. Given any target \(B\), choose sufficiently many distinct primes \(3\bmod4\) not dividing \(M\), and let \(D\) be their product. Require also \(m\equiv0\bmod D\). The Chinese remainder theorem gives an infinite progression on which the theorem above supplies at least \(c\,3^{\tau(D)}\ge B\) different solutions. Thus every such list misses **all sufficiently large terms of a progression with at least \(B\) solutions per term**. The periods used in the obstruction can grow with the list.

## Exact checks and additional progressions

The script **pell.py** checks the three constructions through \(m=1000\). Of the 999 indices starting at 2, exactly 960 pass the index condition. For the other 39 it searches for small \(a,c,d\) with
\[
 q=4acd-1,\qquad q\mid cn+a,\qquad b=(cn+a)/q.
\]
Then \(4abcd=cn+a+b\), giving denominators \(dab,ndac,ndbc\). The ten moduli 19, 23, 31, 39, 43, 47, 71, 79, 99 and 159 suffice for those 39 cases. Every resulting triple is checked by clearing denominators. The output records the period of \(\epsilon=3+2\sqrt2\) modulo \(q\) for each hit. If a hit works at index \(m\), its same divisibility test works at every index at least 2 congruent to \(\pm m\) modulo this period, since \(S_{-m}=S_m\).

This particular finite supplement has a limitation. For indices \(m\equiv1\) modulo all ten periods we have \(N_m\equiv1\) modulo each of those moduli. Then \(q\mid cn+a\) would require \(q\mid c+a\), impossible as \(4acd-1>c+a\). Infinitely many prime indices \(1\bmod8\) also satisfy those period conditions by Dirichlet's theorem. The changing divisor in the shift-five construction is what covers those indices. The script also checks this construction at every applicable index in the range.

\clearpage

# A criterion on affine curves with an integral base point

Let \(C\subset\mathbb A^r_{\mathbb Q}\) be a geometrically irreducible affine curve with infinitely many integral points in these coordinates. Fix a smooth integral point \(O\). On the smooth projective model choose a real arc from the lift of \(O\) toward a point at infinity, stopping at the first point at infinity. Let \(F\) be an integer polynomial in the affine coordinates with \(F(O)=1\), positive sufficiently far along the arc. Evaluate it on the model by pullback.

**Corollary.** The arc contains a zero of \(F\) if and only if there are an integer \(M\ge1\) and a finite list of polynomial equations in the coordinates and one further variable, of positive degree in that variable over \(\mathbb Q(C)\), with the following property. At every sufficiently far integral point \(P\) of the arc satisfying \(P\equiv O\bmod M\) coordinatewise, three positive integer roots from the list give a decomposition of \(4/F(P)\). Every such congruence neighborhood contains integral points arbitrarily far along the arc.

**Reduction to the two parameter spaces.** By Siegel's theorem as above, the smooth projective model has genus zero and one or two geometric points at infinity. The lift of \(O\) makes the model a projective line over \(\mathbb Q\). Away from the points at infinity it is the affine normalization of \(C\).

A rational function \(g\) over \(\mathbb Q\) regular on this normalization has bounded denominators on smooth integral points of \(C\). Indeed it satisfies a monic equation over \(\mathbb Q[C]\), so a fixed integer multiple is integral over the ring generated over \(\mathbb Z\) by the coordinates. If \(g(O)\in\mathbb Z\), then for any \(L\ge1\), sufficiently deep congruence to \(O\) ensures
\[
 g(P)-g(O)\in L\mathbb Z.
\]
To see this, multiply the difference by a fixed denominator \(B\) to get an integer. By smoothness at \(O\) this product is \(U/V\) for integer polynomials with \(U(O)=0\), \(V(O)\ne0\). Taking \(P\equiv O\bmod BL|V(O)|\) ensures that \(V(P)/V(O)\equiv1\bmod BL\) and \(U(P)/V(O)\equiv0\bmod BL\). The finitely many singular points can be discarded near the end.

**One point at infinity.** Take a rational coordinate \(t\) vanishing at \(O\) with this point as pole, choosing the sign so \(t\to+\infty\). The original coordinates are polynomials in \(t\) over \(\mathbb Q\). Hence every specified congruence to \(O\) holds at integral points obtained by taking \(t=Lk\) with \(L\) sufficiently divisible and \(k\) any positive integer. Conversely, the preceding observation forces \(t\) to be an integer multiple of any prescribed step by requiring sufficiently deep congruence. The construction on the line therefore applies if there is a real zero. Rational coefficients of the pulled-back input cause no change to that construction.

Suppose there is no zero and a list works with some modulus. Substitute the coordinate polynomials, factor the equations over \(\mathbb Q(t)\), and set aside the finitely many bad specializations of leading coefficients, denominators and discriminants. Choose \(L\) as above for this modulus and also divisible by every coefficient denominator of the polynomial parts of the rational roots. The factors of degree at least two in the root variable stay irreducible over \(\mathbb Q(k)\) after \(t=Lk\). By quantitative Hilbert irreducibility, all but \(O(\sqrt X\log X)\) positive integers \(k\le X\) preserve their irreducibility over \(\mathbb Q\). For instance apply [Zywina, Theorem 1.2](https://arxiv.org/abs/1011.6465v1) to each monic factor, since preservation of the Galois group acting on the roots preserves transitivity. Thus arbitrarily large positive \(k\) leave only rational-function roots. A fixed triple of those roots works infinitely often. Polynomial division as in the line argument makes its entries polynomials integral at zero. Positivity propagates down to zero, a contradiction.

**Two points at infinity.** They cannot both be rational. Otherwise a coordinate with zero at one and pole at the other, and its inverse, would both have bounded denominators, leaving only finitely many rational values. Since the chosen end is real, the two points are conjugate over a real quadratic field \(K=\mathbb Q(\sqrt D)\). Choose a coordinate \(w\) over \(K\) with pole at the chosen end, zero at the other, and value 1 at \(O\). Its conjugate is \(w^{-1}\). Hence the affine normalization is the Pell conic via
\[
 S=(w+w^{-1})/2,\qquad T=(w-w^{-1})/(2\sqrt D).
\]
The original coordinates are rational polynomials in \(S,T\). The chosen arc runs from \(w=1\) to \(+\infty\).

Taking \(S,T\) integral by deep congruence as above, the points on this arc are powers \(w=\epsilon^j\) of the least norm-one unit greater than 1 in \(\mathbb Z[\sqrt D]\), by Pell's theorem. Conversely every sufficiently divisible index gives integral original coordinates in any prescribed congruence to \(O\), by periodicity modulo coefficient denominators times the desired modulus. The necessity direction of the Pell theorem now applies, with the pulled-back list, if there is no real zero.

For sufficiency we may force \(m\mid j\) for any prescribed \(m>1\) by requiring \((S,T)\equiv(1,0)\bmod T_m\). Indeed if \(j=qm+s\), \(0\le s<m\), then \(T_j\equiv S_m^q T_s\bmod T_m\), where \(S_m\) is a unit modulo \(T_m\) and \(0\le T_s<T_m\). The Pell construction therefore supplies a formula at every sufficiently far point under a suitable congruence to \(O\). Its argument works unchanged for rational polynomial inputs. In both parameter spaces, the equations obtained descend to the original coordinates by equality of function fields and clearing denominators, losing at most finitely many points. \(\square\)

\clearpage

# Many three-term expansions at quadratic values

Here a Type I representation has exactly one denominator divisible by the input, and a Type II representation has exactly two. We use three estimates in *Erdős–Straus solutions in arbitrary intervals*, included in the archive. The argument with independent labels and its prime lower tail are in Section 3 of that paper, the integer interval theorem is in Section 4, and the primitive character estimate (A1) is in Section 6.

**Theorem.** Fix a quadratic polynomial \(g(t)=At^2+Bt+C\) with integer coefficients and \(A\ne0\). There are constants \(c_g,c'_g>0\) such that, in every interval of sufficiently large length \(X\), all but
\[
O_g\big(X\exp(-c_g(\log X)^{3/4})\big)
\]
integer indices \(t\) with \(n=g(t)\ge2\) give at least \(c'_g(\log X)^{3/4}\) distinct unordered representations of \(4/n\) as a sum of three positive unit fractions with exactly two denominators multiples of \(n\). We do not require the remaining denominator to be coprime to \(n\).

This includes \(g(t)=t^2+1\). The count concerns indices in arbitrary translated intervals. Larger denominators and fixed initial prime divisors are allowed. For context, [Lijia Liu](https://doi.org/10.5281/zenodo.24885113) reports in the abstract an exceptional-set estimate of the same exponent for existence at general polynomial values. Our argument addresses multiplicity and divisibility for quadratics.

If \(\Delta=B^2-4AC=0\), positive values require \(A>0\), and \(g(t)=h(bt+c)^2\) with \(h,b,c\) integers, \(h,b>0\). Indeed, factor out the square of the primitive linear polynomial for the rational root and use Gauss's lemma. Apply the cited integer interval result with numerator 4 to \(|bt+c|\), which divides \(g(t)\) when nonzero. There are at most two indices for any absolute value, in a range of length \(O_g(X)\). Scaling all denominators preserves the count and which ones are multiples of the input. Thus assume \(\Delta\ne0\).

## Parameters and a supply of solutions from small primes

Put
\[
L=(\log X)^{1/4},\qquad y=e^L.
\]
Take a fixed \(0<\epsilon<10^{-4}\) sufficiently small relative to the constant \(\delta\) in the prime transfer estimate (A1), for instance \(13\epsilon<0.60\delta\). All subsequent constants may depend on this fixed choice.

Fix a sufficiently large absolute threshold, and call a prime \(r\) above it good if some positive integers \(a,c,d\) give
\[
m=4acd-1\le r^{.01},\qquad m\mid rc+a.
\]
The non-good primes have convergent reciprocal sum. Indeed in each dyadic interval \((Y,2Y]\) the prime lower-tail argument with fixed sufficiently large even moment order and logarithmic cutoff a sufficiently small constant times \(\log Y\) gives \(O(Y/\log^2 Y)\) exceptions to this criterion. The cutoff may be decreased to ensure its constant is below \(.01\). The reciprocal sum converges by dyadic summation.

Suppose \(n=g(t)\ge2\). Consider the good primes at most \(L^{10}\) dividing \(n\). We first dispose of two cases.

* If there are at least \(L^{.4}\) distinct such primes, let \(r\) be the least. Use its witness \(m\le L^{.1}\). All these primes exceed \(m\), so they are units modulo \(m\). Group the primes other than \(r\) into disjoint blocks of \(m\) primes, discarding any remainder. In each block some nonempty subproduct is \(1\bmod m\), by comparing the \(m+1\) successive partial products including the empty one. Taking \(r\) times any selection of these subproducts gives \(2^{\gg L^{.3}}\) distinct divisors \(v\mid n\) congruent to \(r\bmod m\).
* If at least 13 such primes each have multiplicity at least \(L^{.4}\), choose the least of these as \(r\). For each of 12 others vary its exponent independently among multiples of its order modulo \(m\) up to \(L^{.4}\). Each order is at most \(m\le L^{.1}\). This gives \(\gg L^{3.6}\) distinct divisors \(v\mid n\) congruent to \(r\bmod m\), using one factor \(r\).

For every such \(v\), let \(b=(vc+a)/m\). The denominators \(dab,vdac,vdbc\) give a representation for \(4/v\), since \(4abcd=vc+a+b\). Every prime of \(v\) exceeds \(m\ge a,c,d\), so \((v,dab)=1\) by \(mb=vc+a\). Scale all denominators by \(n/v\). From the unique denominator \(x\) not divisible by \(n\) one recovers \(v=n/(n,x)\). The scaled representations are therefore distinct, giving more than the desired count in both cases.

Outside these cases remove from \(n\) the full powers of the relevant good primes of multiplicity below \(L^{.4}\). Their product \(u\) satisfies
\[
u\le\exp(10 L^{.8}\log L)\le y^{\epsilon/10}.
\]
Put \(v=n/u\). At most 12 relevant good primes divide \(v\). In particular the sum of reciprocals of the primes at most \(L^{10}\) dividing \(v\) is bounded by an absolute constant.

## Larger prime divisors

Except for \(O_g(Xe^{-cL^3})\) indices we have
\[
\sum_{\substack{L^{10}<\ell\le y^{\epsilon/10}\\\ell\ {\rm prime},\ \ell\mid g(t)}}\frac1\ell\le1.
\]
To prove this, expand the \(j\)th power of the sum with \(j=\lfloor L^3\rfloor\). For large \(X\) each prime involved has at most two roots of \(g\bmod\ell\). For distinct primes in a monomial, with product \(D\), the number of eligible indices is at most \(2^{\omega(D)}(X/D+2)\) by the Chinese remainder theorem. Group the \(X/D\) contribution by the partition of the \(j\) places into equal primes. Each block of size \(b\) costs
\[
\sum_{\ell>L^{10}}2\ell^{-b-1}\le 4 L^{-10b}
\]
for large \(L\), by integral comparison. The total is at most \(X j^j4^jL^{-10j}\), using at most \(j^j\) partitions. The interval errors total at most \(2^{j+1}(\sum_{\ell\le y}1/\ell)^j=\exp(O(j\log L))\). Both bounds suffice by Markov's inequality.

Thus, apart from the stated exceptions and the cases already settled, we have some \(u\mid n\) with
\[
1\le u\le y^{\epsilon/10},\quad v=n/u>y,\quad
\sum_{\substack{\ell\ {\rm prime},\,\ell\mid v\\\ell\le y^{\epsilon/10}}}\frac1\ell\le C_0. \tag{Q1}
\]
To impose \(v>y\) we have discarded at most \(O(y^{1+\epsilon/10})\) more indices, since each positive value of \(g\) is attained at most twice.

## Conditional count at each possible \(u\)

Fix an integer \(1\le u\le y^{\epsilon/10}\). Use the Type II labels
\[
y^{3\epsilon}\le a,c<y^{4\epsilon},\quad
1\le s\le y^{\epsilon/10},\quad
y^{.60}\le q<y^{.70},\quad q\text{ prime},
\]
\[
(a,c)=(s,4ac)=1,\qquad qs\equiv-1\pmod{4ac}.
\]
The small-coordinate event \(J\) requires \(u\mid g(t)\) and \(s\mid vc+a\), where \(v=g(t)/u\) when defined. Set \(J=0\) if \(u\nmid g(t)\). This is a condition modulo \(us\). The large-coordinate event \(I\) is \(q\mid c g(t)+u a\). Joint occurrence at an index satisfying (Q1) gives \(qs\mid vc+a\). Taking
\[
d=(qs+1)/(4ac),\qquad b=(vc+a)/(qs)
\]
again gives denominators \(dab,vdac,vdbc\) for \(4/v\). The first is smaller than \(v\), since
\[
dab=\tfrac14(v+a/c)(1+1/(qs))<v.
\]
Also \(b>a\) by the ranges. Thus \(a/c\) is recovered in lowest terms from \(v\) times the first denominator divided by the larger multiple of \(v\). The other multiple gives \(d\), and \(4acd-1=qs\) has a unique prime factor in the \(q\) range. Different hits yield distinct representations for this fixed \(v\), and scaling by \(u\) gives the desired pattern for \(n\).

In the auxiliary model of all residue classes, take \(t\) uniform modulo a common multiple of all \(usq\). Condition on coordinates outside the selected primes \(q\). Each \(J\) is then fixed. At a given \(q\), two active labels satisfied together must have \(a/c\equiv a'/c'\bmod q\), because \(q\nmid u\). By size and coprimality \(a=a'\), \(c=c'\), and then \(s=s'\) from the congruence on \(qs\). Hence \(Z=\sum JI\) is conditionally a sum of independent Bernoulli variables, grouped by \(q\). Its conditional mean is
\[
M=\sum J\frac{1+\left(\frac{c(\Delta c-4Aua)}q\right)}q . \tag{Q2}
\]
Indeed the numerator is the number of roots of \(c g(t)+ua\bmod q\). We show \(M\ll L^3\) for every conditioning, and \(M\gg L^3\) for conditionings at indices as in (Q1).

## Main term and the quadratic twist

We give the details because removing \(u\) changes the twist. Take a fixed smooth nonnegative weight \(w\) supported in \((1,2)\), of integral one, as in (A1). For full dyadic ranges \([T,2T]\) inside \([y^{.60},y^{.70}]\) put
\[
\omega(q)=\sum_T\frac{(\log q)w(q/T)}{L T}.
\]
Then \(0\le\omega(q)\ll1/q\). In the untwisted sum \(\sum J/q\), or \(\sum J\omega(q)\), the same Bombieri–Vinogradov calculation as in the independent-label argument gives a main term
\[
C_y\sum_{\substack{a,c,s\ \text{in range}\\ (a,c)=(s,4ac)=1\\s\mid vc+a}}\frac1{\varphi(4ac)}
\]
and error \(o(1)\), uniformly in the small coordinates for which \(u\mid g(t)\). Here \(C_y=\log(7/6)\) for the unsmoothed weight and \(C_y=(\#\{T\})/L\asymp1\) for the smoothed weight. In the latter case partial summation on each dyadic range introduces \(O_w(1/(LT))\) times the maximal discrepancy for the logarithmically weighted prime count. In both cases the sum of the maximal reciprocal discrepancies over moduli at most \(4y^{8\epsilon}\) is \(O_D(L^{-D})\) for every fixed \(D\). To account for repetition of \(4ac\), the multiplicity estimate \(\sum J(a,c)^2/(ac)\ll L^5\) for the number \(J(a,c)\) of eligible \(s\) holds unchanged since \([s,s']\le y^{\epsilon/5}\). The two Cauchy–Schwarz bounds therefore apply as before.

The main term is \(O(L^3)\) in all cases, and \(\gg L^3\) when (Q1) holds. Indeed an active \(s\) must be coprime to \(v\), and whenever it is coprime the unit residue-pair and harmonic estimates on dyadic boxes of \(a,c\) apply. The only altered factor is
\[
\sum_{\substack{s\le y^{\epsilon/10}\\(s,2v)=1}}\frac{\varphi(s)}{s^2}.
\]
This is always \(O(L)\), and is \(\gg L\) under (Q1). To see the latter, the harmonic sum over these \(s\) is at least the unrestricted harmonic sum times \(\prod_{\ell\mid 2v,\ \ell\le y^{\epsilon/10}}(1-1/\ell)\), by stripping those prime factors. The product is bounded below by (Q1). The extra factor \(\varphi(s)/s\) loses at most a fraction \(\sum_{j\ge2}j^{-2}<1\) of that harmonic sum, by summing \(1/\ell\) over prime divisors of \(s\).

It remains to show that the smoothed quadratic-symbol part has size \(o(1)\). Write \(m=\Delta c-4Aua\). This is nonzero, since otherwise \(a\mid\Delta\) by coprimality. The symbol \((cm/q)\) comes from a Dirichlet character of modulus dividing \(4|cm|\). Expanding the progression \(q\equiv-1/s\bmod4ac\) by multiplicative characters gives terms with coefficients of absolute value \(1/\varphi(4ac)\), each involving the product of this quadratic character with one character modulo \(4ac\). The product has primitive conductor
\[
d\le\operatorname{lcm}(4ac,4|cm|)\le 4ac|m|\le y^{13\epsilon}
\]
for large \(y\). All \(q\) under consideration exceed the moduli involved.

Fix any primitive character of conductor \(d\) in this range. For fixed \(a,c\), at most one character modulo \(4ac\) can yield this primitive character in the product, by cancellation on the unit group of the common modulus. Every prime outside the divisors of \(2A\Delta u\) occurring to odd order in \(m\) must divide \(d\): indeed \((m,a)\mid |\Delta|\) and \((m,c)\mid 4|A|u\), so the corresponding odd local quadratic character cannot cancel. Thus the squarefree kernel of \(|m|\) divides \(\operatorname{rad}(2|A\Delta|u d)\). For fixed \(c\) there are at most
\[
O_g\left(\tau(2|A\Delta|ud)y^{2.05\epsilon}\right)
\]
possible \(m\), by writing \(|m|\) as a square times a squarefree divisor of that radical and using \(|m|\ll_g y^{4.1\epsilon}\). Each \(m\) determines \(a\). It follows that the sum of absolute coefficients at the fixed primitive character, over all \(a,c,s\), is
\[
\ll_g y^{(2.05+0.1-3)\epsilon+o(1)}
      \sum_{y^{3\epsilon}\le c<y^{4\epsilon}}\frac1c
\ll_g y^{-\epsilon/2}.
\]
Here we used the elementary divisor bound and \(1/\varphi(4ac)\le y^{o(1)}/(ac)\).

For each dyadic \(T\), (A1) implies
\[
\sum_{\operatorname{cond}\xi\le y^{13\epsilon}}^{*}
\left|\frac1T\sum_{q\ {\rm prime}}(\log q)w(q/T)\xi(q)\right|\ll_w1 ,
\]
where the star denotes primitive characters. Indeed \(y^{13\epsilon}\le T^\delta\), and the principal term and the possible exceptional character each contribute \(O(1)\). Multiplying by the preceding coefficient bound and summing the dyadic ranges with factor \(1/L\) proves the required \(o(1)\). Since the summands in (Q2) are nonnegative and \(\omega(q)\ll1/q\), this gives the claimed lower bound. The upper bound follows from twice the unsmoothed untwisted sum.

## Transfer to translated index intervals

For even \(2\le k\le L^3\), the centered conditional moment satisfies
\[
\mathbb E|Z-M|^k\le (C_g k L^3)^{k/2}
\]
by the conditional Bernoulli argument. To compare with integer indices, expand \(Z-M=\sum J(I-\Pr(I))\). For each label the \(J\)-condition is a union of at most \(us\) classes and \(I\) a union of at most two classes. Each product of congruences is empty or a single residue class after that expansion. There are at most \(y\) labels by the ranges, so the error in the sum over indices relative to \(X\) times the model expectation is \(O((y^2)^k)\) for large \(y\), since \(3us\le y\). This bound is uniform in the location of the interval.

Choose an even \(k\) close to \(\gamma L^3\) for a sufficiently small fixed \(\gamma>0\). At an index satisfying (Q1) with fewer than half the guaranteed mean number of hits, \(|Z-M|\gg L^3\). Dividing by this threshold to the \(k\)th power gives
\[
O_g(Xe^{-cL^3}+X^{1/2})
\]
such indices per \(u\), using \(2kL\le\frac12\log X\). Summing over \(u\le y^{\epsilon/10}\) only reduces the positive constant in the exponent. Combining this with the earlier cases proves the theorem. \(\square\)

## The first divisibility pattern at odd values

For **odd** positive \(n=g(t)\ge2\), the same theorem holds simultaneously with at least \(c'_g(\log X)^{3/4}\) solutions having exactly one denominator a multiple of \(n\). The discriminant-zero case follows as before by scaling from the integer interval result, so take \(\Delta\ne0\).

Require good primes \(r\) to have witnesses of both types in the independent-label argument, with respective full moduli \(qs\) and \(4acqs\) at most \(r^{.01}\). Use the Type II witness as before. For Type I the label is written after switching the names of the two short parameters, so its conditions are
\[
qs\mid rc+a,\qquad 4ac\mid r+qs,\qquad (a,c)=(s,4ac)=1.
\]
In the two initial cases with many good factors, use the same divisor construction separately with \(m=4acqs\) and this label to obtain \(v\equiv r\bmod m\). The Type I formulas are
\[
 b=(vc+a)/(qs),\qquad d=(v+qs)/(4ac),\qquad
 (x_1,x_2,x_3)=(vcbd,\ cad,\ bad).
\]
Indeed \(4abcd=vc+vb+a\). Since \((v,acqs)=1\), also \((v,bd)=1\), so the latter two denominators are coprime to \(v\). After scaling, either nonmultiple of \(n\) recovers \(v\) by the same gcd rule. These cases supply the first pattern as well.

In the other cases use the same \(u\). For the large-prime reciprocal bound replace the endpoint \(y^{\epsilon/10}\) there by \(y^{4\epsilon}\) and the threshold 1 by \(1/L\). The moment argument is unchanged except for a multiplier \(L^j\), harmless since \(j\le L^3\) and the main bound before division was \(X j^j4^jL^{-10j}\). Thus we may require in addition to (Q1) that
\[
 2\nmid v,\qquad \sum_{\substack{L^{10}<\ell\le y^{4\epsilon}\\
                   \ell\ {\rm prime},\ \ell\mid v}}\frac1\ell\le 1/L. \tag{Q3}
\]
For the Type I labels replace the static restriction \(qs\equiv-1\bmod4ac\) by the condition \(qs\equiv-v\bmod4ac\) inside \(J\). The latter is now a condition modulo \(4acus\) on \(t\). A hit automatically gives \((v,acqs)=1\), since \(qs\) is a unit modulo \(4ac\) and \(qs\mid vc+a\). Use the displayed Type I formulas and then scale by \(u\). The ratio of the unique multiple \(vcbd\) to \(v\) times the larger nonmultiple \(bad\) is \(c/a\), determining the coprime pair because \(b>c\). The other nonmultiple determines \(d\), then \(qs\) and the whole label.

At fixed small coordinates the disjointness proof for \(q\) still applies since \(s\) is determined modulo \(4ac\). The root counts are unchanged. In the two prime sums, \(q\) now lies in the class \(-v/s\bmod 4ac\) when \((v,4ac)=1\), with no available primes otherwise. Both the maximal Bombieri–Vinogradov estimate and the bound for the coefficients at each primitive character are uniform in the reduced residue. Dropping the additional coprimality condition gives the same upper bound. For the lower bound we need only check that the harmonic mass remains \(\gg L^3\) after requiring \((ac,v)=1\).

Work on full dyadic boxes \(a\in[P,2P), c\in[D,2D)\) inside the two short ranges. Write \(S=y^{\epsilon/10}\). For each \(s\le S\) coprime to \(2v\), there are \(\varphi(s)\) pairs of unit classes modulo \(s\) satisfying \(vc+a\equiv0\bmod s\). In one such pair impose the following restrictions at primes \(\ell\le L^{10}\) not dividing \(s\).
If \(\ell\mid v\), require both entries to be units modulo \(\ell\). Otherwise exclude simultaneous divisibility of both entries by \(\ell\). The excluded fractions are \(2/\ell-1/\ell^2\) and \(1/\ell^2\) respectively. They have bounded sum by (Q1) and are uniformly bounded away from one. The product of the surviving fractions is therefore bounded below by a positive constant.

For clarity this product supplies a lower bound on the actual count by finite inclusion–exclusion. Truncate after a fixed sufficiently large odd subset size \(J_0\). If \(B_0\) bounds the sum of the excluded fractions, the omitted main terms have total absolute value at most \(\sum_{j>J_0} B_0^j/j!\) times \(PD/s^2\). Choose this smaller than half the product lower bound times \(PD/s^2\). Each retained intersection involves at most \(J_0\) primes of size at most \(L^{10}\), so direct residue-class counting by the Chinese remainder theorem costs a total error bounded by a fixed power of \(L\) times \(P/s+D/s+1\). This is \(o(PD/s^2)\) uniformly. The resulting count summed over the unit pairs and \(s\) is
\[
\gg PD\sum_{\substack{s\le S\\(s,2v)=1}}\frac{\varphi(s)}{s^2}
\gg PD L.
\]

For larger primes dividing \(v\), work across all unit pairs at once. A multiple \(a\) of \(\ell\) in the box has \(O(D/s)\) possible \(c\) satisfying the congruence. There are \(O(P/\ell)\) such multiples if \(\ell\le 2P\), and none for larger primes. The symmetric estimate holds for multiples \(c\). Summing over \(s\) and using (Q3) bounds these losses by \(O(PD)\). For common prime factors \(\ell>L^{10}\) of \(a,c\), one may take \(\ell\nmid s\). Stripping \(\ell\) from both leaves the same congruence. For each \(s\) the count to remove is at most
\[
\ll\sum_{L^{10}<\ell\le2\min(P,D)}
\frac P\ell\left(\frac{D}{s\ell}+1\right)
\ll\frac{PD}{sL^{10}}+P L.
\]
Its sum over \(s\le S\) is \(o(PD L)\). Weighting the remaining pairs by \(1/\varphi(4ac)\gg1/(PD)\) and summing over \(\gg L^2\) full boxes proves the lower bound.

Finally, even with the enlarged small modulus, \(3(4acus)\le y\), so the moment transfer and the union bound over \(u\) are unchanged. This proves the assertion for odd values. \(\square\)

**Even values with a bounded power of two.** The two-pattern conclusion also holds for all values of any fixed quadratic \(g\) with no root in \(\mathbb Z_2\). Indeed the power of 2 dividing \(g(t)\) is then bounded, by compactness of \(\mathbb Z_2\) and continuity. In the first two cases the divisors built from good primes are already odd, and in the other cases absorb the entire bounded power of 2 into \(u\). The estimate \(u\le y^{\epsilon/10}\) is unchanged for large \(X\), and \(v\) is now odd. In particular the simultaneous conclusion holds for \(g(t)=t^2+1\), since \(4\nmid t^2+1\).

## Odd powers with a constant shift

**Theorem.** Fix integers \(A,b_*,c_*,D_*\), with \(Ab_*\ne0\), and an odd positive integer \(j\). For
\[
 g(t)=A(b_*t+c_*)^j+D_*
\]
the quadratic theorem's estimate holds for **both** divisibility patterns simultaneously at all positive values \(g(t)\ge2\), including even values. That is, outside \(O_g(Xe^{-c_g(\log X)^{3/4}})\) indices in any interval of length \(X\), each such value has at least \(c'_g(\log X)^{3/4}\) unordered representations of each pattern.

Use the same \(L,y,\epsilon\) and the good primes for both types. The two constructions with many good factors depend only on divisibility of the input, so they still apply. In the remaining case let \(u_0\) be the product of the light good-prime powers removed earlier, with good primes taken odd. Thus \(u_0\le y^{\epsilon/10}\). The large-prime reciprocal bound with threshold \(1/L\) and endpoint \(y^{4\epsilon}\) also applies. In that argument the number of roots at a sufficiently large prime is at most \(j\) instead of two, so with moment order \(\lfloor L^3\rfloor\) the change only costs a constant depending on \(g\) to that power.

Write \(h=\nu_2(g(t))\). We may discard the indices with \(h\ge H_0=\lceil L^3\rceil\) at a cost \(O_g(Xe^{-c_g L^3})\). To see this write \(a_j=A b_*^j\) for the leading coefficient and \(h_0=\nu_2(a_j)\). Put
\[
b_0=1+\left\lfloor\frac{H_0-h_0-1}{j}\right\rfloor.
\]
At most \(j\) classes modulo \(2^{b_0}\) can contain an index with \(2^{H_0}\mid g(t)\). Otherwise take \(j+1\) such indices \(t_0,\ldots,t_j\) in distinct classes and use the leading coefficient in Lagrange interpolation,
\[
a_j=\sum_{i=0}^j\frac{g(t_i)}{\prod_{\ell\ne i}(t_i-t_\ell)}.
\]
Each summand has 2-adic valuation at least \(H_0-j(b_0-1)>h_0\), a contradiction. Counting indices in those classes proves the discard bound.

Now set \(u=2^h u_0\) and \(v=g(t)/u\). The complementary factor \(v\) is odd, with the reciprocal bounds of (Q1) and (Q3). We still impose \(v>y\), at a cost at most \(j\,2^{H_0}y^{1+\epsilon/10}\) indices since each integer value is attained at most \(j\) times. There are only \(O(L^3 y^{\epsilon/10})\) possible \(u\), even though an individual \(u\) can now be larger than \(y\).

For a fixed such \(u\) use the same labels and both types of \(J\). Write \(M_0=\operatorname{rad}(j)\), taking \(\operatorname{rad}(1)=1\). Require also
\[
 (ac,M_0)=1,\qquad q\equiv-1\pmod{M_0}.
\]
For sufficiently large \(X\), \(q\nmid A b_* u\), since the large factor of \(u\) is a power of two. Each prime divisor of \(j\) is odd and does not divide \(q-1\). Thus \(x\mapsto x^j\) permutes \(\mathbb F_q\), and so does \(t\mapsto g(t)\). Consequently the large-coordinate test \(q\mid c g(t)+u a\) has exactly one root, regardless of the size of \(u\). We again condition on all other coordinates. These include every prime in \(4acus\). Different simultaneous labels at the same \(q\) would coincide by the same reduced-ratio argument.

The mean therefore uses \(1/q\) without a quadratic twist. The two conditions on \(q\) specify a single reduced class modulo \(4acM_0\) whenever the label is compatible. The maximal Bombieri–Vinogradov and repeated-modulus estimates apply unchanged since \(M_0\) is fixed. The reciprocal main term has \(1/\varphi(4acM_0)\) in place of \(1/\varphi(4ac)\), costing the fixed factor \(1/\varphi(M_0)\). For the lower bound use the dyadic box argument for odd values above, requiring \(ac\) coprime to \(vM_0\) in both patterns. The extra exclusions at primes dividing \(M_0\) change only the constant. When such a prime already divides \(s\), the required pair of unit classes already meets the condition. Thus the mean is \(O_g(L^3)\) uniformly and \(\gg_g L^3\) on the required inputs.

Finally the interval transfer must charge the large modulus \(u\) only **once** in each expanded term. In a product of \(k\) factors in the centered moment the small-coordinate tests together are decided modulo
\[
u\,\operatorname{lcm}_{1\le i\le k}(4a_i c_i s_i).
\]
There are at most \(u\prod_i(4a_i c_i s_i)\) possible classes there. Each large-coordinate condition occurring in the term imposes one class, hence does not increase this count. With at most \(y\) labels, the total interval error per \(u\) is \(O(u y^{2k})\). Choosing an even \(k\) close to a sufficiently small fixed constant times \(L^3\), this is \(O(X^{1/2})\), since \(\log u=O(L^3)=o(\log X)\). The same centered moment and union bound over \(u\) finish the proof. \(\square\)

\clearpage

# An index-divisor construction for general Chebyshev shifts

Let \(T_t\) be the Chebyshev polynomial of the first kind, normalized by \(T_0(x)=1,\ T_1(x)=x,\ T_{t+1}(x)=2xT_t(x)-T_{t-1}(x)\). Fix any integers \(u,h\ge2\) and put
\[
 n_t=T_t(u)-h+1,\qquad t_{\rm odd}=t/2^{v_2(t)}.
\]
We consider positive integer indices with \(n_t\ge2\). No primality assumption on \(n_t\) is needed.

**Theorem.** In every interval of length \(X\ge3\), apart from \(O_{u,h}(X/\sqrt{\log X})\) positive indices, the fraction \(4/n_t\) has at least
\[
 c_h\,3^{\tau(t_{\rm odd})}
\]
distinct unordered representations by three positive unit fractions. Here \(c_h>0\) and \(\tau\) counts positive divisors.

This applies to \(T_t(u)-u+1\) by taking \(h=u\), including \(u=2\). It also applies to \(S_m-S_r+1\) for every fixed \(r\ge1\) and \(m>r\). With the notation of Section 1 take \(h=S_r,\ t=m\) at the chosen base \(u\).

## A sufficient condition on the index

Write \(s=h-2,\ W=4\max(1,s)\). Define
\[
 F=\begin{pmatrix}2u&-1\\1&0\end{pmatrix},\qquad
 L=2\,\operatorname{ord}_{\mathrm{GL}_2(\mathbb Z/W\mathbb Z)}(F).
\]
The matrix has determinant 1, so the order is finite. Also \(L\ge4\). We will prove the conclusion whenever \(t\) has a positive divisor \(d\equiv-1\bmod L\).

Let \(U_{-1}=0,\ U_0=1,\ U_{j+1}=2uU_j-U_{j-1}\), extending backwards to \(U_{-2}=-1\). These are the values of the second-kind Chebyshev polynomials at \(u\) for nonnegative indices. For \(d=2j+1>0\) put \(C_d=U_j+U_{j-1}\). Then
\[
 T_d(u)-1=(u-1)C_d^2.
\]
For example, this follows by writing \(\alpha=\sqrt{u+\sqrt{u^2-1}}>1,\ \beta=\alpha^{-1}\). The recurrence gives
\[
 C_d=\frac{\alpha^d-\beta^d}{\alpha-\beta},
 \qquad T_d(u)=\frac{\alpha^{2d}+\beta^{2d}}2.
\]
Since \(T_t(u)=T_{t/d}(T_d(u))\) when \(d\mid t\), and \(T_{t/d}(1)=1\), it follows that
\[
 C_d^2\mid T_t(u)-1=n_t+s
 \quad\text{for every odd } d\mid t. \tag{1}
\]
Moreover \((U_j,U_{j-1})^{\mathsf T}=F^j(1,0)^{\mathsf T}\). If \(d\equiv-1\bmod L\), then \(j\equiv-1\bmod L/2\), so \(C_d\equiv U_{-1}+U_{-2}=-1\bmod W\). Thus at least one divisor \(q\mid n_t+s\) lies in the class \(-1\bmod W\).

Write \(n=n_t\). When \(s>0\), for every such \(q\) take
\[
 a=\frac{q+1}{4s},\qquad b=\frac{n+s}{q}.
\]
Then \(4asb=n+s+b\), giving
\[
 \frac4n=\frac1{asb}+\frac1{nas}+\frac1{nab}.
\]
For \(n>s\) the smallest denominator is \(asb=(n+s)(1+1/q)/4\), since \(b<n\) and \(s<n\). It determines \(q\). When \(s=0\), we have \(q\mid n\) and \(q\equiv3\bmod4\). The denominators
\[
 \frac{n(q+1)}{4q},\qquad
 \frac{n(q+1)}{2},\qquad
 \frac{n(q+1)}{2}
\]
give the identity, again with \(q\) determined by the smallest denominator.

## Counting the representations

The pair \((\alpha,\beta)\) above is a Lehmer pair. Its members are algebraic integers by \(Z^4-2uZ^2+1=0\), the integers \((\alpha+\beta)^2=2(u+1)\) and \(\alpha\beta=1\) are coprime, and \(\alpha/\beta>1\). For odd \(d\) its \(d\)-th Lehmer number is exactly \(C_d\). By the primitive divisor theorem of Bilu, Hanrot and Voutier (*Existence of primitive divisors of Lucas and Lehmer numbers*, 2001), every odd \(d>30\) dividing \(t\) gives a prime dividing \(C_d\) and no earlier positive term. Hence the chosen primes are distinct, and by (1) each occurs in \(n+s\) with exponent at least 2.

Let \(B\) be the largest divisor of \(n+s\) coprime to \(W\), and let \(\omega\) count distinct prime divisors. Removing the primes dividing \(W\) gives
\[
 \tau(B)\ \ge\ 3^{\tau(t_{\rm odd})-15-\omega(W)}.
\]
We use the following elementary observation. Among the positive divisors of any integer coprime to a fixed modulus \(W\), each attained residue class contains at least a constant \(c_W>0\) times the total number of divisors.

To see this, choose a divisor uniformly by selecting each prime exponent independently and uniformly from \(0,\ldots,e_i\), where \(e_i\) is the corresponding exponent in the integer. Group the primes by their residue in \(G=(\mathbb Z/W\mathbb Z)^\times\). For each group of order \(k\) (the order of its common residue), prescribe the exponent sum modulo \(k\) of a fixed witness divisor. If \(k=1\) nothing is required. If some \(e_i\ge k-1\), expose that exponent last. The chance of meeting the required class is at least \(1/(2k)\), whatever the other values. Otherwise each exponent has fewer than \(k\) choices. If there are at least \(k-1\) primes, reserve \(k-1\) of them and use values 0 or 1 on those primes to obtain any desired residue sum. The chance is at least \(k^{-(k-1)}\). If there are fewer, matching the witness values gives the same lower bound. Multiplying the boundedly many positive probabilities proves the observation.

The class \(-1\bmod W\) is attained in \(B\) by the index condition, so the preceding construction gives the claimed multiplicity. The case \(2\le n\le s\) can be absorbed by decreasing \(c_h\), since \(T_t(u)\ge T_t(2)\) bounds \(t\) in terms of \(h\) alone and the construction still gives one solution.

## Uniform bound for the exceptional indices

Let \(G=(\mathbb Z/L\mathbb Z)^\times\). Suppose \(t\) has no divisor congruent to \(-1\bmod L\). Take \(S\subseteq G\) to be the residues of divisors of \(t\) coprime to \(L\), and put
\[
 H=\{g\in G:gS=S\},\qquad j=[G:H].
\]
Since \(1\in S\) and \(-1\notin S\), the subgroup \(H\) misses \(-1\), so \(j\ge2\). At most \(j-2\) prime factors of \(t\), counted with multiplicity and ignoring primes dividing \(L\), can have residues outside \(H\).

Indeed the image of \(S\) in \(G/H\) has trivial stabilizer since \(S\) is a union of \(H\)-cosets. Build this image from the identity by adjoining the prime factors one at a time, replacing the current set \(E\) by \(E\cup gE\). If a nonidentity image \(g\) did not increase the size, it would stabilize \(E\). By commutativity it would then stabilize every subsequent set, a contradiction. The final image has at most \(j-1\) elements because it misses the coset of \(-1\), proving the claim.

For each possible \(H\), let \(\mathcal P_H\) be the primes coprime to \(L\) with residues outside \(H\). They have sieve dimension \(\theta=1-1/j\) by Mertens' theorem in fixed arithmetic progressions. Set \(z=X^{1/v}\) for a sufficiently large constant \(v\) depending only on \(L\). For any index counted for this \(H\), let \(b\) be the product of the distinct primes in \(\mathcal P_H\) at most \(z\) dividing it. There are at most \(j-2\) such primes, so \(b\le X^{1/4}\) by increasing \(v\) if necessary.

For a fixed \(b\), the integers \(t/b\) lie in an interval of length \(X/b\) and avoid all primes in \(\mathcal P_H\) at most \(z\) not dividing \(b\). The upper fundamental lemma of the sieve at level \(X^{1/2}\) gives a count
\[
 \ll_L \frac{X}{b}\prod_{\substack{\ell\le z,\ \ell\in\mathcal P_H\\\ell\nmid b}}
        (1-1/\ell)+O(X^{1/2})
 \ll_L \frac{X}{b(\log X)^\theta}.
\]
Here the count of multiples of each squarefree modulus differs from its expected value by at most a constant, independently of the location of the interval. The error is absorbed since \(X/b\ge X^{3/4}\), and omitting the primes of \(b\) costs at most \(2^{j-2}\).

The sum of \(1/b\) is \(O_L((1+\log\log X)^{j-2})\) by the reciprocal prime sum estimate. When \(j=2\) this factor is 1. When \(j>2\), the gain \(\theta-1/2>0\) absorbs it. Summing over the finitely many subgroups proves the uniform interval bound. \(\square\)