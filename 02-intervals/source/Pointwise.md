# The question left by the counting argument

For every integer \(n\ge2\), do positive integers \(x,y,z\) exist with
\(4/n=1/x+1/y+1/z\)? Scaling reduces this to primes. The estimates in *Erdős–Straus solutions in arbitrary intervals* allow exceptional primes. These notes investigate how to find one solution at a **specified** prime \(p\).

**Status.** No universal proof or counterexample has been established here. These are research arguments checked within the investigation. There has been no external refereeing or formal verification, and we make no claim of priority. Each section uses its own local notation.

## How to read the results

* Sections 2 and 3 extract necessary conditions on a counterexample. In particular the least quadratic nonresidue forces a nonresidue factor of some \(p+j\) with a smaller shift \(j\). Several such shifts are impossible. The example \(p=1351259641\) in Section 3 shows how the fifth shift can still cause trouble.
* Sections 4 and 5 try to use many prime shifts at once. The supply of nonresidues is large. Even when actual divisors generate the entire multiplicative group and their ratios occupy many residues of each sign, three specific target residues can all be missing. Section 5 uses estimate (A1) from the accompanying paper.
* Section 6 gives an exact test via continued fractions and a deterministic square-root search for the pattern with two denominators divisible by \(p\). Section 7 bounds how much of a certain divisor ratio in the other pattern can come from \(p-1\) or \(p+1\).
* Section 8 connects one approach to a counting formula for integral Gram matrices. Section 9 includes the collision recurrence used in Section 6, reproduced from the earlier companion note for convenience.

The elementary core of the difficulty already appears at the first denominator. For \(p/4<x\le3p/4\) put \(q=4x-p\). For odd prime \(p\), we have \((q,px)=1\). The equality of interest is equivalent to
\[
 (qy-px)(qz-px)=(px)^2.
\]
Thus a solution with this \(x\) exists exactly when \((px)^2\) has a positive divisor congruent to \(-px\bmod q\). Positivity of the factors follows from \(1/y+1/z=q/(px)\), and a qualifying divisor gives the required congruence for its complement by inversion. Every solution has at least one denominator in the indicated interval. The basic unsolved step is a guarantee of such a divisor at **some** \(x\) for every candidate prime.

\clearpage

# The fifth shift in a quadratic-residue approach

Let \(p\) be a hypothetical prime counterexample to Erdős–Straus. We prove a necessary restriction if \(p+5\) has a prime factor that is a quadratic nonresidue modulo \(p\). This leaves one case open.

## Premises

We use the following two elementary constructions for \(4/p\).

* **Type II.** If \(q=4mac-1\) divides \(pc+a\), set \(b=(pc+a)/q\). Then \(4mabc=pc+a+b\), yielding denominators \(mab,pmac,pmbc\).
* **Type I.** If \(q=4mac-p>0\) divides \(pa+c\), set \(b=(pa+c)/q\). Then \(4mabc=p(a+b)+c\), yielding denominators \(pmab,mac,mbc\).

All parameters are positive integers. The identities follow by multiplication by \(pmabc\). In particular for any \(s\), a divisor \(q\mid p+s\) with \(q\equiv-1\bmod 4s\) gives a solution of Type II by taking \(a=s,c=1,m=(q+1)/(4s)\). A divisor \(q\mid p+s\) with \(q\equiv-p\bmod 4s\) gives one of Type I by taking \(a=1,c=s,m=(p+q)/(4s)\).

We spell out the elementary residue reductions. The exceptional prime is odd, since \(4/2=1+1/2+1/2\). If \(p\equiv3\bmod4\), then \(4/p=1/x+1/(px)\) with \(x=(p+1)/4\), and the second term can be split into two equal unit fractions. A prime \(p\equiv2\bmod3\) is covered by \(3\mid p+1\) using \(s=1\). Thus \(p\equiv1\bmod12\).

If \(p\equiv5\bmod8\), write \(x=(p+3)/4\), which is even. We have
\[
 4/p=1/x+1/(px/2)+1/(px).
\]
Thus \(p\equiv1\bmod24\). If \(p\equiv2,3\bmod5\), respectively \(p\equiv17,13\bmod20\), put \(q=3,7\), respectively. Use \(x=(p+q)/4\), a multiple of 5. We have \(q\mid 21=4\cdot5+1\). Put \(U=x^2/5\). Then \(U\mid (px)^2\) and \(U\equiv-4x^2\equiv-px\bmod q\). Since \(p\ne q\) and \(q\) is prime, \(px\) is a unit modulo \(q\). The complementary divisor \((px)^2/U\) has the same residue. Hence
\[
 \frac4p=\frac1x+
 \frac1{(px+U)/q}+
 \frac1{(px+(px)^2/U)/q}.
\]
Consequently \(p\equiv1\) or \(49\bmod120\).

Here is the shift argument through \(p+4\). For an odd prime \(\ell\mid p+s\), quadratic reciprocity gives
\((\ell/p)=(p/\ell)=(-s/\ell)\). The prime 2 is a residue modulo \(p\).

* For \(s=1,4\), a nonresidue would be \(\ell\equiv3\bmod4\). At \(s=1\) this gives the Type II construction above. At \(s=4\) use Type II with \(h=(\ell+1)/4,\ a=1,\ c=h,\ m=1\). Then \(4(pc+a)=p(\ell+1)+4\equiv0\bmod\ell\), as required.
* For \(s=2\), a nonresidue would be \(\ell\equiv5,7\bmod8\). Since \(p+2\equiv3\bmod8\), either \(\ell\) or its complementary divisor is \(7\bmod8\). This gives Type II at \(s=2\).
* For \(s=3\), a nonresidue would be \(\ell\equiv2\bmod3\), necessarily odd. Let \(x=(p+3)/4\), \(m=x/\ell\), and \(c=(\ell+1)/3\). Taking \(a=\ell,\ b=1\) gives \(4mabc=pc+a+b\), as required.

## The residual case at \(s=5\)

Suppose some prime divisor of \(p+5\) is a nonresidue modulo \(p\). Then necessarily
\[
 p\equiv1\pmod{120},\qquad p+5=6T,
\]
where **every prime dividing \(T\) is \(1\) or \(11\bmod20\)** and a positive even number of prime factors, with multiplicity, are \(11\bmod20\).

To prove this, put \(N=(p+5)/2\). We have \(3\mid N\). It is odd and coprime to 5. The possibilities are
\[
\begin{array}{c|c|c}
p\bmod120 & N\bmod20 &\text{forbidden divisors of }N\bmod20\\
1&3&19\\
49&7&19,\ 11
\end{array}
\]
where the last column follows from the two constructions at \(s=5\). No divisor of \(N\) can be \(17\bmod20\), since its complementary divisor would be \(19\) or \(11\bmod20\), respectively. A prime factor \(13\bmod20\) is impossible since multiplying it by the separate factor 3 produces \(19\bmod20\). The nonresidue classes of \((-5/\ell)\) are \(11,13,17,19\bmod20\). Only \(11\bmod20\) remains and it forces \(p\equiv1\bmod120\).

Fix one such prime factor \(11\bmod20\). A prime factor \(7\bmod20\) would combine with it to give a divisor \(17\bmod20\). A prime factor \(9\bmod20\), or \(3^2\mid N\), would combine with it to give \(19\bmod20\). Also, any *second* prime factor \(3\bmod20\) would combine with 3 to give a divisor \(9\bmod20\), with the same consequence. This leaves the stated classes for \(T=N/3\). Since \(T\equiv1\bmod20\), the number of factors \(11\bmod20\) is even.

The shape is compatible with primality and the four earlier shift restrictions. For example \(132721\) is prime and
\[
\begin{aligned}
132721+1&=2\cdot66361,\\
132721+2&=3^2\cdot14747,\\
132721+3&=4\cdot33181,\\
132721+4&=5^2\cdot5309,\\
132721+5&=6\cdot11\cdot2011.
\end{aligned}
\]
Primality, all four restrictions and the separate solution can be checked using the script **shift5.py**. The denominators are \(33183\), \(400452444\) and \(1968461067412\).

## Why this shift would matter

Let \(r\) be the least positive quadratic nonresidue modulo \(p\). It exists since precisely half the nonzero residues of a prime field are squares. It is prime by multiplicativity, lies below \(p\), and exceeds 5 by the premises. Then
\[
 1\le j=r-(p\bmod r)<r,\qquad r\mid p+j .
\]
Control of every shift below \(r\) would give a contradiction. For \(j=5\) the preceding result forces \(r\equiv11\bmod20\) and at least one more nonresidue factor of \(T\), possibly \(r\) again. The argument gives neither a contradiction in this branch nor control at all larger shifts.

## Limitation of using the factors of \(p+5\) alone

Here is the precise scope of a local obstruction in the residual branch. It concerns the seven displayed moduli in [Elsholtz–Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010v6), labelled in their printed order. Choose primes \(u,v\equiv11\bmod20\) with \(u>10^{12}\) and \(v>10^{12}u^3\). Let \(P\) be any integer satisfying
\[
 P\equiv1\bmod120,\qquad P\equiv-5\bmod uv.
\]
There is **no** hit of these seven families with displayed modulus dividing \(120uv\). This applies in particular to \(P=6uv-5\), without claiming that value is prime. Dirichlet's theorem also gives arbitrarily large primes in this primitive class, for which \(uv\mid P+5\) but \(P+5\) may have additional factors.

Write such a modulus as \(tR\), \(t\mid120,\ R\mid uv\). If \(R=1\) then \(P\) is a square unit in this class, which is impossible by the polynomial square obstruction stated immediately before Proposition 1.9. We take \(R>1\), so \(R\ge u,\ R\equiv1\bmod5\).

**I.1.** We would have \(4ad=tR,\ f\mid atR+1\) and \(P\equiv-f\bmod tR\). Thus \(f=5+kR\) with \(k\ge1\) since \(f\equiv-1\bmod4\). Now \(k<at\) and \(f\mid 5at-k\), so \(a>R/(5t)\). If \(R\nmid a\), then \(a\le tR/(4u)\), impossible. Hence \(a=bR,\ b\le30\). The integer \((btR^2+1)/f\) is an inverse of 5 modulo \(R\), hence greater than \(R/5\). This gives \(k\le18001\). But \(f\mid25bt+k^2\), a positive integer below \(10^{12}\), impossible.

**I.2, I.3 and II.3.** In these cases write the two factors of the modulus as \(t_1R_1\) and \(t_2R_2\), respectively
\[
 (4ac,f),\qquad (4cd,f),\qquad (4ad,e).
\]
Here \(t_1t_2=t,\ R_1R_2=R\). In each case \(P\) is congruent to the negative of the second factor modulo the first. Consequently the second factor is \(3\bmod4\), and if \(R_1>1\) it is \(5\bmod R_1\), hence larger than \(R_1\). In that case necessarily \(R_1=u,\ R_2=v\) by the size separation. If \(R_1=1\), then \(R_2=R\). Either way \(R_2>10^{12}R_1^2\).

In I.2 the other congruence gives \(R_2\mid c-5a\), forcing \(c=5a\) by size. Hence \(20a^2=t_1R_1\). The prime \(u\) cannot appear to exponent 1 here, so \(R_1=1,\ a=1,\ t_1=20\). Then \(t_2\mid6\) and \(t_2R_2\equiv-1\bmod20\), impossible since \(R_2\equiv1\bmod5\). In I.3 we would need \(R_2\mid25+4c^2d\), and in II.3 we would need \(R_2\mid4a^2d-5\). Both are impossible because the expressions are nonzero and have absolute value at most \(25+3600R_1^2\).

**I.4 and II.1.** In both cases \(4ab=tR,\ e\mid a+b,\ e\equiv-1\bmod t\). In I.4 one has \(5e=1+kR\) and in II.1 one has \(e=5+kR\). In both cases \(k\ge1\), since \(e=5\) is excluded in II.1 by reduction modulo 4. Thus \(e>R/5\). If neither \(a\) nor \(b\) is divisible by \(R\), then \(a+b\le tR/(2u)\), impossible. By symmetry let \(a=AR,\ b=B\), so \(4AB=t,\ A,B\le30,\ k\le300\).

In I.4 we obtain \(e\mid kB-A\), so \(A=kB\) by size. Then \(k\mid t\) and \(e\equiv-1\bmod t\) imply \(k\mid6\), whereas \(5e=1+kR\) requires \(k\equiv4\bmod5\). In II.1 we obtain \(e\mid kB-5A\), so \(kB=5A\). Then \((a+b)/e=B/5\) is integral, hence \(B=5b_0,\ A=kb_0\). Now \(20k\mid t\). From \(e=5+kR\equiv-1\bmod t\) we again have \(k\mid6,\ k\equiv4\bmod5\), impossible.

**II.2.** Write \(f=tR,\ h=(f+1)/4\). Since \(4ad\mid f+1\), the integer \(D=a^2d\) divides \(h^2\). Let \(D'=h^2/D\). We would have
\[
 4D=5+kR,\qquad (4D)(4D')=(tR+1)^2.
\]
Here \(k\ge1\) as \(4D\ne5\). Thus \(4D'>R/5\) by reducing modulo \(R\), which gives \(k\le 5(t+1)^2\). But \(4D\mid(k-5t)^2\), and the latter square is less than \(10^{12}\). It follows that \(k=5t\) and \(4D=5(tR+1)\). The product identity gives \(5\mid tR+1\), hence \(t\equiv4\bmod5\). On the other hand \(1\equiv P\equiv-4D\equiv-5\bmod t\), so \(t\mid6\), a contradiction.

This proves the stated local obstruction. It says nothing about displayed moduli not dividing \(120uv\).

\clearpage

# Forced quadratic residues at shifts 7, 8 and 15

**Claim.** Let \(p\equiv1\pmod{24}\) be prime. If any prime factor of
\[
 (p+7)(7p+1)(p+8)(8p+1)(p+15)(15p+1)
\]
is a quadratic nonresidue modulo \(p\), then \(4/p\) is a sum of three positive unit fractions.

## Three divisor constructions

For \(q\in\{7,15\}\) put
\[
 A=(p+q)/4,\qquad B=(pq+1)/4.
\]
Both are even because \(q\equiv7\pmod8\). Both are coprime to \(q\). Consider a ratio \(s/u\) of positive divisors of either \(A\) or \(B\), cancelling common factors first. The reduced terms are coprime and their product divides the number, which we write as \(asu\).

* If \(A=asu\) and \(s/u\equiv-1\pmod q\), put \(b=(s+u)/q\). Then \(4absu=pb+s+u\), and the denominators are \(asu,pabs,pabu\).
* If \(A=asu\) and \(s/u\equiv-p\pmod q\), put \(v=(pu+s)/q\). Then \(4asuv=p(u+v)+s\), and the denominators are \(asu,asv,pauv\).
* If \(B=asu\) and \(s/u\equiv-1\pmod q\), put \(b=(s+u)/q\). Then \(4absu=p(s+u)+b\), and the denominators are \(abs,abu,pasu\).

Each identity gives the required sum by dividing through by its left side and multiplying by \(4/p\). All introduced parameters are positive integers.

For any odd prime \(r\mid AB\), quadratic reciprocity gives
\[
 \left(\frac rp\right)=\left(\frac pr\right)
 =\left(\frac{-q}r\right)=\left(\frac rq\right).
\]
For a factor of \(A\) use \(p\equiv-q\pmod r\), and for a factor of \(B\) use \(p\equiv-q^{-1}\pmod r\). The last symbol is Jacobi, and the last equality follows from \(q\equiv3\pmod4\). The prime 2 is a residue modulo \(p\).

## Shift 7

Let \(q=7\), and suppose \(r\) is a nonresidue prime factor of \(A\) or \(B\). Then \(r\equiv3,5,6\pmod7\). The respective divisors or ratios
\[
 2r,\qquad r/2,\qquad r
\]
are all \(-1\pmod7\). They are available because the number is even and \(r\) is odd. Apply the first or third construction.

## Shift 15

Let \(q=15\). The Jacobi nonresidues modulo 15 are \(7,11,13,14\). For \(r\equiv7,13,14\pmod{15}\) use \(2r,r/2,r\), respectively, which again give \(-1\pmod{15}\). If \(r\equiv11\pmod{15}\), then \(4r\equiv-1\pmod{15}\). Thus
\[
 \frac A r\equiv-p\pmod{15}\quad\text{if }r\mid A,
 \qquad
 \frac B r\equiv-1\pmod{15}\quad\text{if }r\mid B.
\]
Use the divisor on the applicable side as the numerator of the ratio and take denominator 1. The second or third construction applies.

## Shift 8

Now let \(r\) be a nonresidue prime dividing \(N=p+8\) or \(N=8p+1\). The number \(N\) is odd. Again by reciprocity, \((r/p)=(-8/r)=(-2/r)\), using \(p\equiv-8\) or \(-8^{-1}\pmod r\), respectively. Hence \(r\equiv5\) or \(7\pmod8\). Both choices for \(N\) are divisible by 3, so \(N\) has a divisor \(q\equiv7\pmod8\). Take \(q=3r\) when \(r\equiv5\pmod8\) and \(q=r\) otherwise.

Write \(m=(q+1)/8\). For \(q\mid p+8\) put \((a,c)=(1,m)\), giving \(8(pc+a)\equiv p+8\equiv0\pmod q\). For \(q\mid8p+1\) put \((a,c)=(m,1)\), giving \(8(pc+a)\equiv8p+1\equiv0\pmod q\). As \(q\) is odd, \(b=(pc+a)/q\) is an integer. Now \(q=8ac-1\), so \(8abc=pc+a+b\) and
\[
 \frac4p=\frac1{2ab}+\frac1{2pac}+\frac1{2pbc}.
\]
This proves the claim.

## A surviving example

The prime \(p=1351259641\equiv1\pmod{120}\) has every prime factor of \(p+j\) and \(jp+1\) a residue modulo \(p\) for \(j=1,2,3,4,7,8,15\). All prime factors of \(5p+1\) are also residues. But
\[
 p+5=6\cdot11\cdot71\cdot288361
\]
has the two nonresidue factors 11 and 71. Its least positive quadratic nonresidue is 11. Neither a divisor \(-1\) nor one \(-p\pmod{20}\) occurs in \(p+5\), and none of the three divisor constructions succeeds at \(q=11\).

This is a limitation of the tests. The prime itself is covered at \(q=19\) by the third construction, whose identity works for any \(q\equiv3\pmod4\) coprime to \(p\). In fact
\[
 (19p+1)/4=440195\cdot 7\cdot 2083,\qquad 7+2083=110\cdot19.
\]
Thus
\[
 \frac4p=\frac1{338950150}+\frac1{100861880350}+\frac1{8673037432966197095}.
\]
The accompanying **check-shifts.py** verifies the example by trial division, Euler's criterion and exact integer arithmetic.

\clearpage

# Prime shifts with many controlled factors for every input prime

**Theorem.** There are absolute constants \(\delta>0\) and \(c>0\) such that for every sufficiently large prime \(p\equiv1\pmod4\), at least \(cp/\log p\) primes \(q\) in \((p/4,p/2]\) satisfy all the following conditions. Write
\[
 L=\log\log p,\qquad w=p^{1/L^2},\qquad x=(p+q)/4.
\]

1. We have \(q\equiv3\pmod4\).
2. The integer \(x\) has three distinct prime factors \(r_1,r_2,r_3\) in \((p^\delta,p^{0.165}]\) with
\[
 \left(\frac{r_i}{p}\right)=\left(\frac{r_i}{q}\right)=-1 .
\]
3. The number of distinct odd prime factors of \(x\) at most \(w\) is \(L+O(L^{3/4})\). In particular, these smaller factors give at least \(L/2-O(L^{3/4})\) pairwise coprime divisors greater than 1, each a square modulo both \(p\) and \(q\).
4. The positive divisors of \(x\) give at least \((\log p)^{\log 3-o(1)}\) distinct ratios modulo \(q\) of **each** Legendre sign.

One can impose \(M\mid x\) for any fixed positive integer \(M\), allowing the lower-bound constant and the threshold for \(p\) to depend on \(M\). For example, taking \(M=3\cdot5\cdot7\) forces three further prime factors of square sign when \(p\equiv1\bmod840\).

The result concerns individual input primes. It does not ensure a representation of \(4/p\). The missing step is specified at the end.

## 1. A supply of prime nonresidues

Let \(\chi(n)=(n/p)\). We first show that for a sufficiently small fixed \(\delta>0\) and all sufficiently large \(p\),
\[
 \sum_{\substack{p^\delta<r\le p^{0.165}\\ r\ {\rm prime},\ \chi(r)=-1}}\frac1r
 \ \ge\ 0.05. \tag{1}
\]
We include the proof so the quantitative margin in the exponents is explicit.

We use the standard Burgess bound for a nonprincipal character modulo a prime. In particular, for any fixed \(\nu>0\) one has
\[
 \left|\sum_{n\le U}\chi(n)\right|\ll_\nu U p^{-\eta_\nu}
 \qquad (p^{1/4+\nu}\le U\le p)
\]
with some \(\eta_\nu>0\). This follows from the usual
\(O_{j,\epsilon}(U^{1-1/j}p^{(j+1)/(4j^2)+\epsilon})\) by taking \(j\) sufficiently large, then \(\epsilon\) sufficiently small.

We also use the fundamental lemma of the dimension-one sieve in the following standard form. If the count of multiples of each squarefree \(d\le D\) supported on primes \(\le z\) in a finite sequence is \(Y/d+R_d\), then the count of elements with no prime factor \(\le z\) is bounded above and below by
\[
 (1+O(e^{-s}))Y V(z)+O\left(\sum_{d\le D}|R_d|\right),
 \qquad V(z)=\prod_{\ell\le z,\ \ell\ {\rm prime}}\left(1-\frac1\ell\right),
 \qquad s=\frac{\log D}{\log z},
\]
for sufficiently large \(s\), with the error sum over the indicated squarefree integers. Only the fact that the relative error tends to zero as \(s\) grows is needed. The dimension-one condition here is Mertens' product estimate.

Set
\[
 X=p^{0.251},\quad Y=p^{0.165},\quad z=p^\delta,\quad
 \epsilon_0=10^{-4},\quad D=p^{\epsilon_0/2}.
\]
Choose \(\delta<\epsilon_0/2\) so small that the relative error from the fundamental lemma at this \(s\) is less than 0.005. All limits below are for fixed \(\delta\).

For \(d\le D\), the integers \(n\le X\) with \(d\mid n\) and \(\chi(n)=-1\) number
\[
 \tfrac12\left(\lfloor X/d\rfloor-\chi(d)\sum_{j\le X/d}\chi(j)\right)
 =\frac{X}{2d}+O\left(1+\frac Xd p^{-\eta}\right)
\]
for some absolute \(\eta>0\), by Burgess since \(X/D>p^{0.2509}\) and \(X<p\). The sum of the errors is \(o(XV(z))\). The lower sieve therefore gives at least \(0.49XV(z)\) such nonresidues having all prime factors greater than \(z\). For convenience call these integers \(z\)-rough. Let \(\Phi(U,z)\) count all \(z\)-rough positive integers up to \(U\), including 1. The upper sieve with the same \(D\) and individual errors \(O(1)\) gives
\[
 \Phi(U,z)\le1.01 U V(z)\qquad(p^{\epsilon_0}\le U\le X).
\]

We discard the rough integers with some prime factor \(r>Y\). Those with \(Y<r\le X/p^{\epsilon_0}\) are at most
\[
 \sum_{Y<r\le X/p^{\epsilon_0}}\Phi(X/r,z)
 \le 1.01 X V(z)\sum_{Y<r\le X/p^{\epsilon_0}}\frac1r
 \le 1.01\cdot0.42 X V(z)
\]
for sufficiently large \(p\), since the sum over primes tends to
\(\log((0.251-\epsilon_0)/0.165)<0.42\) by Mertens' theorem.

For \(r>X/p^{\epsilon_0}\), sum first over the small rough cofactor \(b\le p^{\epsilon_0}\), including \(b=1\). Since \(X/b\ge p^{0.2509}\), the prime number theorem gives
\[
 \begin{aligned}
 \sum_{\substack{b\le p^{\epsilon_0}\\b\ z\text{-rough}}}\pi(X/b)
 &\le \frac{8X}{\log p}
       \prod_{z<\ell\le p^{\epsilon_0},\ \ell\ {\rm prime}}
              (1-1/\ell)^{-1}\\
 &\le \frac{16\epsilon_0 X}{\delta\log p}
 \le 32\epsilon_0 X V(z).
 \end{aligned}
\]
Here Mertens' product formula bounds the product by \(2\epsilon_0/\delta\) and gives \(V(z)\ge1/(2\delta\log p)\) for large \(p\). In particular the short-cofactor contribution can be made arbitrarily small by taking \(\epsilon_0\) small before choosing \(\delta\).

At least
\[
 (0.49-1.01\cdot0.42-32\epsilon_0)X V(z)>0.06 XV(z)
\]
rough nonresidues remain. Each is divisible by at least one nonresidue prime \(r\in(z,Y]\). Since \(X/r\ge p^{0.086}\), the upper bound for \(\Phi(X/r,z)\) applies to every such \(r\). A union bound now proves (1).

## 2. Imposing three factors on a prime shift

Denote the primes in (1) by \(\mathcal R\), and take \(p\) large enough that \(z>M\). For each unordered triple of distinct members let \(R=r_1r_2r_3\), so \(4MR\le4Mp^{0.495}\). Count primes
\[
 p/4<q\le p/2,\qquad q\equiv-p\pmod{4MR}. \tag{2}
\]
This residue is coprime to the modulus. The Bombieri–Vinogradov theorem applies at both endpoints, since \(4Mp^{0.495}\) is less than either square-root cutoff divided by any fixed power of \(\log p\) for large \(p\). The maximum over reduced residues in the theorem allows the class \(-p\) to depend on \(p\). The moduli for distinct triples are distinct. Thus with \(J=\operatorname{Li}(p/2)-\operatorname{Li}(p/4)\), the total count with multiplicity is
\[
 \frac{J}{\varphi(4M)}
 \sum_{\{r_1,r_2,r_3\}\subseteq\mathcal R}\frac1{\varphi(R)}
 +O_{M,B}\left(\frac{p}{(\log p)^B}\right)
\]
for any fixed \(B>0\). The displayed sum is bounded below by a positive constant. Indeed the ordered triple sum with weights \(1/R\) and repetitions allowed is at least \(0.05^3\). Removing repeated entries costs at most \(3(\sum_{r\in\mathcal R}r^{-2})(\sum_{r\in\mathcal R}r^{-1})=o(1)\), and we divide by 6 for unordered triples.

Every prime counted has \(MR\mid x\). Since \(x<p\), it has at most \(1/\delta\) prime factors exceeding \(z\), counted with multiplicity. Thus each prime \(q\) occurs only \(O_\delta(1)\) times. This proves the required positive proportion with the three factors.

For any odd prime \(\ell\mid x\), we have \(q\equiv-p\bmod\ell\), \(q\equiv3\bmod4\), and \(p\equiv1\bmod4\). Neither \(p\) nor \(q\) divides \(x\). Quadratic reciprocity gives
\[
 \left(\frac{\ell}{q}\right)
 =\left(\frac{-1}{\ell}\right)\left(\frac{q}{\ell}\right)
 =\left(\frac{p}{\ell}\right)
 =\left(\frac{\ell}{p}\right).
\]
This proves the simultaneous nonresidue statement.

## 3. Adding small prime factors

Over all primes \(q\) in the interval with \(q\equiv3\bmod4\), let
\[
 Z(q)=\sum_{\substack{3\le\ell\le w\\\ell\ {\rm prime}}}
             \mathbf{1}_{\ell\mid x},\qquad
 H=\sum_{\substack{3\le\ell\le w\\\ell\ {\rm prime}}}
             \frac1{\ell-1}=L-2\log L+O(1).
\]
Let \(J_0=J/2\). Summing over these \(q\) and using Bombieri–Vinogradov for moduli \(4,4\ell,4\ell\ell'\) with distinct odd primes \(\ell,\ell'\le w\) gives
\[
 \begin{aligned}
 \sum_q1&=J_0+O_B(p/(\log p)^B),\\
 \sum_qZ(q)&=J_0H+O_B(p/(\log p)^B),\\
 \sum_q Z(q)^2&=J_0\left(H+H^2-
           \sum_{\substack{3\le\ell\le w\\\ell\ {\rm prime}}}\frac1{(\ell-1)^2}\right)
           +O_B(p/(\log p)^B).
 \end{aligned}
\]
The largest modulus is \(4w^2=p^{o(1)}\) and the ordered off-diagonal pairs give each such modulus at most twice. Taking \(B=4\) yields
\(\sum_q(Z(q)-H)^2\ll pL/\log p\).
Except for \(O(p/(\sqrt L\log p))\) shifts we have \(|Z(q)-H|\le L^{3/4}\). Removing this exceptional set preserves a positive proportion of the primes found in (2).

For each retained \(q\), keep each small prime of positive sign as a divisor, and pair off the small primes of negative sign, discarding at most one. This gives the claimed number of pairwise coprime square-residue divisors. The same second-moment argument applies to any prescribed subset of the small primes, replacing \(H\) by its corresponding harmonic sum. For instance, if the small nonresidue primes have harmonic sum \(H_-\), then \(H_-+O(L^{3/4})\) of these primes divide \(x\) for all but \(o(p/\log p)\) of the shifts. We have not assumed that the two signs are equally frequent among small primes.

## 4. Distinct ratios and the remaining gap

For one retained shift \(q\), put \(A=R\prod_{\ell\mid x,\ 3\le\ell\le w}\ell\), with the product over primes. The factors of \(R\) are larger than \(w\) for sufficiently large \(p\), and \(A\mid x\). With \(k=3+Z(q)\) we have
\[
 A\le p^{0.495}w^{Z(q)}
    \le p^{0.495+2/L},\qquad A^2<q
\]
for sufficiently large \(p\). Each assignment of exponents \(-1,0,1\) to these \(k\) primes produces a reduced ratio \(a/b\) of divisors of \(A\). Different assignments give different rational numbers by unique factorization. They remain distinct modulo \(q\), since \(ab'\) and \(a'b\) are positive and at most \(A^2<q\).

Write \(v\ge3\) for the number of negative signs among these primes. The difference between the numbers of positive and negative ratios equals
\[
 \prod_{\ell\mid A,\ \ell\ {\rm prime}}
      \left(1+2\left(\frac{\ell}{q}\right)\right)
 =(-1)^v3^{k-v}.
\]
Of the \(3^k\) distinct ratios, at least \(13\cdot 3^{k-3}\) have each sign. This proves the theorem.

To solve the Egyptian fraction problem at this shift, it would suffice that some positive divisor ratio \(a/b\) of \(x\) equal \(-1\) or \(-p\bmod q\). Indeed \(V=xa/b\mid x^2\). Taking \(U=pV\) in the first case or \(U=V\) in the second gives \(U\mid(px)^2\) and \(U\equiv-px\bmod q\). The complementary divisor has the same residue, so the denominators
\[
 x,\qquad (px+U)/q,\qquad (px+(px)^2/U)/q
\]
give the required identity. The counting theorem controls the two Legendre signs, while the target requires a specific residue within a sign. In fact none of the small ratios constructed above can equal \(-1\bmod q\) because \(a+b\le2A<q\). A full proof would have to use larger factors of \(x\), identify a ratio equal to \(-p\), or employ a different construction.

## 5. Variants of the argument

**Two shifted integers at once.** Put \(x'=(pq+1)/4\). For any fixed \(j=1,2\), we may arrange \(j\) of the three large prime factors in \(x\) and the other \(3-j\) in \(x'\), keeping a positive proportion of prime shifts. Order the triple by size and impose \(q\equiv-p\bmod r_i\) on the first \(j\), \(q\equiv-p^{-1}\bmod r_i\) on the others, and \(q\equiv-p\bmod4M\). The Chinese remainder theorem gives one reduced class per triple of the same modulus as before. The multiplicity remains bounded because \(xx'<p^3\). For prime factors of \(x'\), reciprocity gives the same sign identity using \(q\equiv-p^{-1}\) instead of \(q\equiv-p\). The small-factor argument for \(x'\) uses the class \(-p^{-1}\) modulo \(4\ell\) or \(4\ell\ell'\). Its exceptional set also has size \(o(p/\log p)\). Thus both \(x\) and \(x'\) have \(L+O(L^{3/4})\) small factors, and for each the sign count in part 4 above holds with at least one negative factor. In particular each sign occurs for at least one third of the constructed ratios in either integer.

**Six nonresidue factors with almost-prime shifts.** If one allows shifts \(q\) with a bounded number of prime factors, then one can force six distinct nonresidue factors of \(x\). More precisely, for some fixed \(\kappa>0\) and every sufficiently large prime \(p\equiv1\bmod4\), there are \(\gg p/\log p\) integers \(q\in(p/4,p/2]\) all of whose prime factors exceed \(p^\kappa\), with \(q\equiv3\bmod4\) and six distinct prime divisors \(r_i\) of \(x\) as in part 2 of the theorem. The symbol with denominator \(q\) now denotes the Jacobi symbol.

Indeed, let \(R\) run over products of six distinct members of \(\mathcal R\), so \(R\le p^{0.99}\). In \(q\equiv-p\bmod 4R\) the count with \(d\mid q\), for squarefree \(d\) coprime to \(4R\), is \(p/(16Rd)+O(1)\). Sieve by primes at most \(p^\kappa\) other than 2 with \(0<\kappa<\delta\) sufficiently small, taking level \(D=p^{0.005}\). These primes are coprime to \(4R\), and 2 never divides \(q\). The same fundamental lemma gives a lower bound \(\gg p/(R\log p)\) per \(R\), since \(D=o(p/(R\log p))\) uniformly. As in Section 2, (1) implies \(\sum_R1/R\gg1\) by removing repetitions from the sixth power of the prime sum. Bounded multiplicity follows from \(x<p\) and \(r_i>p^\delta\). Reciprocity for Jacobi symbols gives \((r_i/q)=(r_i/p)=-1\).

This last argument uses boundedly many prime factors of \(q\) in place of primality. The triple proof for prime shifts requires only level \(0.495\) in Bombieri–Vinogradov. To see why the same estimates do not automatically reach four large factors, replace the two exponents \(0.251,0.165\) in part 1 above by \(\alpha,\beta\). The Burgess and rough-number estimates there require \(\alpha>1/4\) and \(\log(\alpha/\beta)<1/2\). Four factors of size up to \(p^\beta\) would then call for a level \(4\beta>1/\sqrt e\), beyond the level \(1/2\) of the classical theorem.

\clearpage

# Many divisor ratios can miss every target

Here is a stronger limitation on the preceding approach. It concerns individual primes \(p\), including all sufficiently large candidates for an exception. Even prime shifts with very large sets of divisor ratios of **both** signs can miss all three required residues at once.

**Theorem.** There is an absolute \(c>0\) such that for every sufficiently large prime \(p\equiv1\bmod4\) there are at least \(p^{0.69}\) primes \(q\equiv3\bmod4\) in \((p^{0.7},2p^{0.7})\) with the following properties. Put
\[
 A=(p+q)/4,\qquad B=(pq+1)/4,\qquad
 S(N)=\{s/u\bmod q:\ s,u\text{ positive divisors of }N\}.
\]
Both \(S(A)\) and \(S(B)\) contain at least
\(\exp(c\log p/\log\log p)\) elements of **each** Legendre sign modulo \(q\). Each set generates the full multiplicative group modulo \(q\). Nevertheless
\[
 -1,-p\notin S(A),\qquad -1\notin S(B).
\]
The lower bound on the two set sizes has the largest possible order in the exponent up to a constant, by \(|S(N)|\le\tau(N)^2\) and the classical maximal order of the divisor function.

A small example uses \(p=132721\). At \(q=4159\) we have \(A=34220\), \(B=137996660\). Counting residues of positive and negative Legendre sign respectively gives \((75,60)\) for \(S(A)\) and \((71,56)\) for \(S(B)\). Both generate the full group and miss the indicated targets. The same prime \(p\) works at \(q=11\), since \(27\mid(p+11)/4\) and \(27\equiv-p\bmod11\). The script **ratio-example.py** checks both shifts by exact arithmetic.

## Setting up two products of small primes

Use the set \(\mathcal R\) and the exponent \(\delta<10^{-4}\) of the preceding prime nonresidue estimate (1). Write \(X=p^{0.7}\). Choose absolute positive constants \(\eta,\gamma,\kappa\) in that order. We require \(10\eta<\delta\), \(\eta\) small enough for the prime estimate below, \(\gamma\) sufficiently small in terms of \(\eta\) for the fundamental lemma of the sieve, and \(100\kappa<\gamma<\eta\).

Take \(M=M_1M_2\) with \(M_1,M_2\) coprime squarefree products, each of \(\lfloor\kappa\log p/(2\log\log p)\rfloor\) primes from \((2\log p,5\log p]\) not dividing \(p+1\). We also avoid one possible exceptional prime specified below. There are enough choices by the prime number theorem, since \(p+1\) has at most \(\log(p+1)/\log(2\log p)\) prime divisors in that interval. Then \(M\le p^{2\kappa}\).

For each pair \(r<s\) in \(\mathcal R\), impose
\[
 q\equiv -p\pmod{4M_1 r},\qquad
 q\equiv -p^{-1}\pmod{4M_2 s}.
\]
These define one reduced class modulo \(4Mrs\), because they agree modulo 4. For the resulting prime shifts \(M_1r\mid A\), \(M_2s\mid B\). The primes \(r,s\) are nonresidues modulo \(q\) by reciprocity as before. Both products are at most \(p^{0.165+2\kappa}<\sqrt q\). The argument with exponents \(-1,0,1\) from the preceding section gives distinct ratios. At least one third have each sign, since each product has a nonresidue prime factor.

## A simultaneous sieve on the shift

We additionally arrange that \((q-1)/2\) has no prime factor at most \(z=p^\gamma\). It is already odd. The primes of \(M\) do not divide \(q-1\) by the choice of \(M\). Let \(P\) be the product of odd primes through \(z\) not dividing \(M\), and \(C\) the indicator of the prescribed single class modulo \(4M\). On uniform units modulo \(4MP\), put
\[
 F(n)=C(n)\mathbf{1}_{(n-1,P)=1},\qquad
 \mu_0=\mathbb E F=\frac1{\varphi(4M)}\prod_{\ell\mid P}
       \left(1-\frac1{\ell-1}\right)\gg\frac1{\varphi(4M)\log p}.
\]
The last bound follows by comparison with Mertens' product. By the fundamental lemma of the dimension-one sieve, take real lower weights \(\lambda_j\), supported on \(j\mid P,\ j\le p^\eta\), with \(|\lambda_j|\le1\), such that
\[
 W(n)=C(n)\sum_{j\mid(n-1,P)}\lambda_j\le F(n),
 \qquad \mathbb E|W-F|\le\mu_0/100.
\]
Indeed the local densities are \(1/(\ell-1)\), the dimension-one product condition follows by the same comparison, and the level parameter \(\eta/\gamma\) can be taken arbitrarily large. In particular \(\mathbb E|W|\le1.01\mu_0\). Each Fourier character of \(W\) has conductor dividing \(4Mj\) for some such \(j\).

Let \(w\) be smooth, nonnegative, supported in \((1,2)\), with integral 1. Give each prime \(q\) weight \((\log q)w(q/X)\). Use (A1) from Section 6 of the accompanying paper *Erdős–Straus solutions in arbitrary intervals*, with error parameter \(1/100\) and conductor cutoff \(Q=p^{3\eta}\), taking \(\eta\) sufficiently small. This includes every conductor of \(W\). If the exceptional character exists, omit from \(M\) the largest odd prime \(\ell_*\) of its conductor. Along any sequence on which the character exists, \(\ell_*\to\infty\), since the primitive real conductors supported on a fixed set of primes form a finite set and each corresponding \(L\)-function is nonzero at 1. In particular the exceptional prime is well defined for large \(p\). If the conductor divides \(4MP\), then \(\ell_*\mid P\), and
\[
 |\mathbb E F\chi_*|\le \mu_0/(\ell_*-2)=o(\mu_0).
\]
Indeed at that coordinate the conditional law is uniform on the nonzero classes other than 1, and the character is the Legendre symbol.

Fourier expansion of \(W\), with each coefficient bounded by \(1.01\mu_0\), now gives
\[
 \sum_{q\ {\rm prime}}(\log q)w(q/X)W(q)\ge 0.9X\mu_0.
\]
To check this, the principal term divided by \(X\) is at least \(0.99\mu_0\). The possible exceptional coefficient is at most \(\mu_0/100+o(\mu_0)\) in absolute value, with zero contribution if its conductor does not divide \(4MP\). Its multiplier in (A1) has absolute value at most 1. The total error after division by \(X\) is at most \(1.01\mu_0/100\).

## Adding the two nonresidue factors

For each \(r<s\), multiply \(W\) by the two required class indicators modulo \(r,s\). This remains a lower bound for the corresponding count with \(F\) in place of \(W\). The contribution from characters trivial at \(r,s\) is the preceding weighted prime sum divided by \(\varphi(rs)\). Summing over pairs gives \(\gg X\mu_0\) by (1), since repetitions cost \(o(1)\) in the sum of reciprocal prime pairs.

For the remaining terms expand both the sieve weights and the classes. All characters are evaluated at primes larger than the individual moduli. Each primitive conductor \(d\) has the form \(d_0 h T\) with \(d_0\mid4M,\ h\mid j\) and \(T\) a nonempty subproduct of \(rs\). These parts are determined by \(d\) since the three prime sets are disjoint. For each fixed primitive character the sum of the absolute coefficients in all these expansions is at most
\[
 \sum_{\substack{r<s,\ j\mid P,\ j\le p^\eta\\d\mid4Mjrs}}\frac1{\varphi(4Mjrs)}
 \ll_\delta \frac{\log p}{\varphi(4M)\varphi(h)\varphi(T)}
 \ll_\delta \frac{\log p}{\varphi(d)} .
\]
Indeed the possible other prime in the pair has bounded reciprocal sum by Mertens' theorem, and \(\sum_{j\le p^\eta,\,h\mid j}1/\varphi(j)\ll(\log p)/\varphi(h)\). Induction from a fixed primitive character gives at most one character per modulus. In particular \(p^\delta<d\le p^{0.331}\).

For completeness a convenient form of Vaughan's mean value estimate is given below. On \(D<d\le2D\) in this range it gives
\[
 \sum_{D<d\le2D}\frac1{\varphi(d)}
 \sum_{\chi\bmod d}^{*}
 \left|\sum_{q\ {\rm prime}}(\log q)w(q/X)\chi(q)\right|
 \ll_w (X/D+X^{0.95}+D\sqrt X)(\log X)^C . \tag{V}
\]
The star means primitive characters. Since \(D\le p^{0.331}\) and \(\sqrt X=p^{0.35}\), the total error including the extra logarithm is \(O_\delta(Xp^{-\delta}(\log X)^{C+2})=o(X\mu_0)\).

Each \(q\) has only \(O_\delta(1)\) possible pairs since \(rs\mid AB<p^3\) and \(r,s>p^\delta\). Dividing by the maximum prime weight gives \(\gg X/(M\log^2 X)\) distinct prime shifts with the required sieve conditions.

## Generating the full multiplicative group

For \(i=1,2\) take any fixed number \(k>4/\gamma\) of distinct prime divisors \(l_1,\ldots,l_k\) of \(M_i\), which may depend on \(p\). Outside \(O_k(Xp^{-\gamma/2})\) primes \(q\in(X,2X)\) the subgroup they generate modulo \(q\) has more than \(2X p^{-\gamma}\) elements. Indeed set \(H=\lfloor(2Xp^{-\gamma})^{1/k}\rfloor\). If that order bound fails, two products \(\prod l_j^{a_j}\) with exponents from 0 through \(H\) agree modulo \(q\). Subtraction of the exponent vectors then gives a nonzero vector \(b\in[-H,H]^k\) for which
\[
 q\ \bigg|\ \prod_{b_j>0} l_j^{b_j} - \prod_{b_j<0} l_j^{-b_j}.
\]
By unique factorization the integer on the right is nonzero. Its logarithmic absolute size is \(O_k(H\log\log p)\), so it has \(O_k(H)\) prime factors greater than \(X\). The exceptional count is \(O_k(H^{k+1})=O_k(Xp^{-\gamma/2})\).

Remove these exceptions for both products. This costs \(o(X/(M\log^2 X))\). The generated subgroups now have index less than \(p^\gamma\). Since \((q-1)/2\) has no prime factors that small, the index is 1 or 2. In the latter case the subgroup consists exactly of the squares. Adjoining the relevant nonresidue \(r\) or \(s\) gives the full group. All these generators are divisors of \(A\) or respectively \(B\), as claimed.

## Removing successful shifts

Any occurrence of \(-1\) or \(-p\) in \(S(A)\) supplies a solution with denominator \(A\), by the divisor construction above. An occurrence of \(-1\) in \(S(B)\) supplies one with denominator \(pB\), by the third construction in the section on shifts 7, 8 and 15. Each given denominator can determine at most one \(q\) in each of those two ways. By [Elsholtz and Tao, Proposition 1.7](https://arxiv.org/abs/1107.1010), the total number of ordered solutions at \(p\) is at most \(p^{3/5+o(1)}\). Removing all these shifts therefore leaves more than \(p^{0.69}\) shifts for sufficiently large \(p\). This proves the theorem. \(\square\)

## Proof of the estimate (V)

Here are details so the power saving in this use of the mean value theorem is explicit. Use the von Mangoldt weight \(\Lambda\) throughout, at a total prime-power correction \(O_w(D\sqrt X\log^2 X)\), by counting the powers and the characters. Write \(*\) for Dirichlet convolution, \(\mathbf 1\) for the constant function 1, \(\mu\) for the Möbius function, and split both \(\mu,\Lambda\) into restrictions to \(n\le X^{1/10}\) and its complement, denoted by subscripts \(\le,>\). Vaughan's identity in this notation is
\[
 \Lambda=\Lambda_{\le}+\mu_{\le}*\log
 -\mu_{\le}*\Lambda_{\le}*\mathbf 1
 +\Lambda_>*(\mu_>*\mathbf 1).
\]
It follows at once from \(\log=\Lambda*\mathbf 1\) and \(\mu*\mathbf 1=\mathbf 1_{n=1}\).

The first term is absent on the support. In the next two terms fix the short variable or the product of short variables, at most \(X^{1/5}\). Absolute values of their convolution coefficients are bounded by \(1+\log(2X)\) using \(\sum_{d\mid n}\Lambda(d)=\log n\). The long smooth sum costs \(O_w(\sqrt D\log^2 X)\) per character by Pólya–Vinogradov and partial summation. The characters are nonprincipal as \(D>1\). Thus the total is \(O_w(D^{3/2}X^{1/5}\log^3 X)\), within (V) since \(D\le\sqrt X\).

In the last convolution use dyadic blocks \(m\asymp U,n\asymp V\), both \(\gg X^{1/10}\), with \(UV\asymp X\). The two coefficient sequences have squared norms \(O(U\log^2 X)\), \(O(V\log^3 X)\) by the bounds \(\log(2X)\), \(\tau(n)\). Mellin inversion of \(w(mn/X)\) separates the two sums with an integrable weight on \(\Re s=0\), and the imaginary powers preserve the norms. For each frequency use Cauchy–Schwarz and the classical multiplicative large sieve
\[
 \sum_{d\le 2D}\frac d{\varphi(d)}\sum_{\chi\bmod d}^*
 \left|\sum_{n\le N}a_n\chi(n)\right|^2
 \ll (D^2+N)\sum_{n\le N}|a_n|^2.
\]
Up to powers of \(\log X\) the result per block is at most a constant times
\[
 \frac{\sqrt{UV}}D\sqrt{(D^2+U)(D^2+V)}
 \ll D\sqrt X+X^{0.95}+X/D,
\]
since \(U,V\ll X^{0.9}\). Summing the blocks proves (V).

\clearpage

# Upper convergents and Farey neighbors in the Type II search

Let \(p\ge2\) be prime. For \(q=4h-1\), \(h\ge1\), call a pair of coprime positive integers \(a,c\) a *hit* if
\[
 ac\mid h,\qquad q\mid pc+a. \tag{F1}
\]
This is the second Type II family of [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010). Indeed, on putting \(d=h/(ac)\), the residue is \(-a/c\equiv-4a^2d\bmod q\). Reducing a ratio to lowest terms preserves the condition that the product of its numerator and denominator divides \(h\).

For a hit put \(b=(pc+a)/q\). Then
\[
 4abcd=pc+a+b,\qquad
 \frac4p=\frac1{dab}+\frac1{pdac}+\frac1{pdbc}. \tag{F2}
\]
If \(p\mid q\) no hit is possible, since \(\gcd(a,q)=1\). Below take \(\gcd(p,q)=1\).

## A test with no factorization of the modulus

Use the ordinary finite simple continued fraction
\[
 p/q=[A_0;A_1,\ldots,A_N],\quad A_N\ge2,
\]
with convergents \(P_i/Q_i\) indexed from 0, \(Q_{-1}=0,\ Q_0=1\). In particular \(A_0=0\) is allowed. For each **odd** \(i<N\) let
\[
 b=P_i,\quad c=Q_i,\quad u=Q_{i-1},\quad
 a=qP_i-pQ_i>0,\quad A=A_{i+1}.
\]
Write \([A_{i+1};\ldots,A_N]=A+v/a\) with \(0\le v<a\). The denominator really is \(a\), as verified below.

**Criterion.** The hits at \(q\) correspond bijectively to these indices satisfying the following tests.

* For \(c>1\), require
  \[
    A\equiv3\pmod4,\qquad a(c-u)-vc=1. \tag{F3}
  \]
  Thus \(v/a<(c-u)/c\) must be Farey neighbors, meaning reduced fractions with cross determinant one. When \(a=1\), the tail is integral and the determinant test is \(u=c-1\).
* For \(c=1\), require \(A\equiv2\bmod4\) and \(v=a-1\). This includes \(a=c=1\).

**Proof.** From (F1) any common divisor of \(b,c\) divides \(a\), hence is one. Also
\[
 0<\frac bc-\frac pq=\frac{a}{qc}
 \le \frac{q+1}{4q c^2}<\frac1{2c^2}.
\]
By Legendre's continued-fraction criterion, \(b/c\) is a convergent. This is an upper convergent, so its index is odd, and the strict error excludes the final index. For a rational input the alternative terminal expansion adds only the penultimate fraction with denominator \(q-Q_{N-1}\ge q/2\). That fraction has error \(1/(q(q-Q_{N-1}))\), too large for the strict inequality. Thus the indicated canonical expansion suffices.

Conversely at such an odd index, write the complete quotient in lowest terms as \(R/S\). The standard convergent identity gives
\[
 p=P_i R+P_{i-1}S,\qquad q=Q_i R+Q_{i-1}S,
\]
with no common factor on the right since \(P_iQ_{i-1}-P_{i-1}Q_i=1\). It follows that \(S=qP_i-pQ_i=a\). Writing \(R=Aa+v\) yields
\[
 q+1=Aac+ua+vc+1.
\]
When \(c>1\), \(1\le u<c\), so \(0<ua+vc+1<2ac\). The condition \(4ac\mid q+1\) is exactly (F3), which itself implies \((a,c)=1\). Both fractions in (F3) are reduced by the convergent and complete quotient identities. When \(c=1\), necessarily \(i=1\), \(A_1=1\) and \(u=1\). Now \(q+1=(A+1)a+v+1\) with \(1\le v+1\le a\). Divisibility by \(4a\) gives precisely the second test. This proves the criterion. \(\square\)

For example, \(7/23=[0;3,3,2]\) gives \(i=1,\ a=2,\ c=3,\ u=v=1\) with \(2(3-1)-3=1\). Both boundary cases occur in \(11/15=[0;1,2,1,3]\). The indices 1 and 3 give respectively \((a,c)=(4,1)\) and \((1,4)\).

## If two indices work, they are consecutive upper convergents

Suppose \(i<j\) both work. Then
\[
 j=i+2,\qquad A_{i+2}=1. \tag{F4}
\]
In particular there cannot be three successful indices. This strengthens the multiplicity bound by locating the second hit when it exists.

Here we use the exact recurrence in Section 9 at \(K=4\). Denote the pairs by \(a,c\) and \(a',c'\). The upper convergents strictly decrease with their odd indices, so \(a/c>a'/c'\). The distinct integers \(D=ha/c>D'=ha'/c'\) divide \(h^2\) and give the same residue \(-4D\equiv-4D'\bmod q\). By that recurrence, writing \(G=(D,D')\), \(B_+=D/G,\ B_-=D'/G,\ C=h^2/(B_+B_-)\), we have
\[
  G\mid C,\qquad B_+-B_-=q,\qquad C\mid B_+.
\]
For the last divisibility, all \(H_j\) of the recurrence are multiples of \(C\), and its \(B_j\) alternate between 1 and 0 modulo \(C\), starting with \(B_0=1\). The larger member has odd index.

Since \(B_+/C\) and \(B_-\) are coprime and their product is \((h/C)^2\), write \(B_+=CU^2,\ B_-=V^2,\ h=CUV\). The ratios become
\[
 a/c=GU/V,\qquad a'/c'=V/((C/G)U).
\]
These are already reduced since \((CU^2,V)=1\). Hence \(ac'-a'c=CU^2-V^2=q\), and
\[
 P_iQ_j-P_jQ_i=(ac'-a'c)/q=1.
\]
For fixed \(i\) the determinants \(P_iQ_k-P_kQ_i\) start with \(0,1\) at \(k=i,i+1\), then satisfy the convergent recurrence with positive digits. At \(i+2\) the determinant equals \(A_{i+2}\), and at every later index it exceeds 1. This proves (F4).

## A finite range and the remaining difficulty

For \(p\equiv1\bmod4\), any hit has a companion obtained by exchanging \(a\) and \(b\) in (F2), changing \(q\) to \(4bcd-1\). Indeed \(a+b\) is a multiple of \(c\), so \((b,c)=(a,c)=1\). Take the orientation \(a\le b\) and put
\[
 t=(a+b)/c=4abd-p\equiv3\pmod4.
\]
In fact \(a<b\), since \(a=b\) would give \(c\mid2\) by coprimality and then \(t=2a/c\), with \(p=4a^2 d-t\). If \(c=1\) this gives even \(p\), while \(c=2\) gives \(p=a(4ad-1)\), forcing \(a=1\) and \(p\equiv3\bmod4\) by primality. Thus
\[
 q=\frac{pc+a}{b}<\frac{2p}{t}+1\le\frac{2p}{3}+1.
\]
More generally, one may first check \(0<t<T,\ t\equiv3\bmod4\) for coprime \(a,b\) or even unrestricted positive \(a,b\) with \(ab\mid(p+t)/4\) and \(t\mid a+b\). In the oriented representation the condition \((a,b)=1\) is automatic since \(pc+a=bq\) and \(p\nmid a\) by (F2), while \((a,c)=1\). Conversely such a divisor test gives (F2) on putting \(d=(p+t)/(4ab)\) and \(c=(a+b)/t\). After this stage it suffices to examine \(q\equiv3\bmod4\) below \(2p/T+1\) by the continued-fraction criterion. A square-root split gives \(O(\sqrt p)\) choices of the outer parameters \(t,q\), without accounting for the work of factoring in the first stage.

The test locates every hit for each fixed modulus. A pointwise proof by this route would need to force at least one successful index for each remaining input as the modulus varies. The adjacency statement only controls coincidences at a common modulus.

As a check, **python3 check_farey.py** compares the index test against direct enumeration of (F1) for every reduced residue modulo every \(4h-1\) through \(h=500\). The 405,626 residues give 9,472 hits, including 623 double hits, all satisfying (F4).

## A deterministic square-root search for one prime

For \(p\equiv1\bmod4\) prime, existence of a Type II solution can be decided, with a witness on success, in \(O(\sqrt p\log p)\) arithmetic operations on \(O(\log p)\)-bit integers, using \(O(\sqrt p)\) words. The algorithm requires no factorization. This statement concerns Type II alone. A negative result leaves Type I to be decided.

Here is a direct check of completeness. In a Type II solution \((x,py,pz)\) we have
\[
 \frac{4x-p}x=\frac1y+\frac1z
\]
in lowest terms on the left. Write \(y=ga,z=gb\), with \((a,b)=1\), and \(c=(g,a+b)\). Reducing the right side gives \(x=dab\) and \(t=4x-p=(a+b)/c\), with \(d=g/c\) and \((a,c)=1\). These give (F1) and (F2). Conversely in (F2) one has \(p=4abd-(a+b)/c\ge 2abd\), so \(dab\) is not divisible by \(p\). Thus it is a Type II solution.

Take \(H=\lfloor\sqrt p\rfloor\). For \(t\le H,\ t\equiv3\bmod4\), it suffices to test whether the positive divisors of \(x=(p+t)/4\) contain a pair \(s,u\) with \(s\equiv-u\bmod t\). Indeed \((x,t)=1\), so after cancelling the greatest common divisor the congruence remains true, and the product of the reduced pair divides \(x\). This is exactly the small-\(t\) test above. Use a table of residues modulo \(t\) storing one representative divisor per class. On inserting a divisor check whether its negative is present, allowing equality. Time stamps avoid resetting the entire table for each \(t\).

The \(x\)'s form an interval of \(O(\sqrt p)\) consecutive integers. For every \(s\le\sqrt{x_{\max}}\) schedule its first multiple in this interval, if any, in a list for that integer. Visit the integers in order. When visiting \(x\), each scheduled \(s\) gives divisors \(s,x/s\). Schedule \(s\) again at \(x+s\) if in range. There is at most one pending entry per \(s\). Every divisor occurs because the smaller of each complementary pair is among the scheduled values. The total number of visits is
\[
 O\left(\sum_{s\le\sqrt{x_{\max}}}(1+\sqrt p/s)\right)
 =O(\sqrt p\log p).
\]
This proves both resource bounds for the first stage. For larger \(t\) the oriented hit must have \(q<2p/H+1\). Enumerate these \(q\equiv3\bmod4\), ignoring any with \((p,q)>1\), and apply the continued-fraction test. The Euclidean algorithm takes \(O(\log p)\) operations per \(q\) and the additional work per digit is bounded. This proves the assertion.

The script **split.py** compares the method with exhaustive divisor tests in a small range, checking witnesses by integer identities. It runs both stages separately in this comparison, so the continued-fraction stage is exercised even when a small shift works. In the comparison over all 1,125 primes \(p\equiv1\bmod4\) through 20,000 the two methods agreed throughout. Exactly one input required the second stage of the split search.

\clearpage

# Restrictions from the two neighbors of a prime

This result bounds how much of a ratio in a Type I solution can come from divisors of \(p-1\) or \(p+1\). It does not establish existence. The bounds are sharp in their exponents if the integrality assumptions are retained and primality is dropped.

## Normalization

Let \(p\equiv1\pmod4\) be prime. Consider a solution of
\[
 4/p=1/x+1/y+1/z
\]
in which only \(z\) is divisible by \(p\), and take \(x\le y\). We use the following normalization
\[
 x=asu,\qquad y=asv,\qquad z=pauv,\qquad
 u+v=bs,\qquad pb+1=4auv,
\]
with positive integral parameters and \(\gcd(u,v)=1\). To see this, write \(z=pw\). Then \((4w-1)/(pw)=1/x+1/y\) has reduced denominator coprime to \(p\), so \(4w-1=pb\) and \(b/w\) is reduced. Write \(x=gu,y=gv\), with coprime \(u,v\). Reducing \((u+v)/(guv)\) gives \(u+v=bs\), \(g=as\), \(w=auv\), with \(s=\gcd(u+v,g)\). In particular \(s,u\) are coprime.

Put \(d=4x-p\). Then
\[
 d>0,\qquad b,d\equiv3\pmod4,\qquad bd=4au^2+1.
\]
Indeed \(bd=4asu b-pb=4au(u+v)-(4auv-1)\). Since \(z\ge p\), the smallest denominator is \(x\) and \(4asu\le 3p\).

The ratio of interest is \(s/u\). The equations imply \(d v=pu+s\), so \(s/u\equiv-p\pmod d\). Thus this is the divisor-ratio construction at \(x=(p+d)/4\), with \(su\mid x\).

## Bounds

For each \(\epsilon\in\{-1,1\}\), one has
\[
\begin{aligned}
 \gcd(s,p-\epsilon)^3&\le 5p^2,\\
 \gcd(u,p-\epsilon)^3&\le 10p^2,\\
 \gcd(su,p-\epsilon)^5&\le 30p^4.
\end{aligned}
\]

**Proof.** Take any \(r\mid\gcd(su,p-\epsilon)\). Write \(r=ce\), \(s=cS\), \(u=eU\), with \(c\mid s\) and \(e\mid u\). Put \(Q=p/r\ge1\). Since \(d\equiv-\epsilon\pmod r\) and \(bd\equiv1\pmod{e^2}\), there are positive integers \(l,m\) such that
\[
 d=lce-\epsilon,\qquad b=me-\epsilon.
\]
Positivity follows from \(b,d\ge3\). Expanding \(bd=4ae^2U^2+1\) gives \(e\mid lc+m\). Also
\[
 lmc
 =\frac{(d+\epsilon)(b+\epsilon)}{e^2}
 \le \frac{16bd}{9e^2}
 \le \frac{80}{9}aU^2
 \le 5Q^2.
\]
The last inequality uses \(aSU\le3Q/4\), hence \(aU^2\le(aSU)^2\).

For \(r\mid s\) we may take \(e=1\), giving \(r=c\le5Q^2\). For \(r\mid u\) take \(c=1\), giving \(r=e\le l+m\le2lm\le10Q^2\). In general
\[
 r=ce\le lc^2+mc\le(lmc)^2+lmc\le30Q^4.
\]
Substitute \(Q=p/r\) to obtain all three assertions. \(\square\)

For example, if \(p-1=AR\) and \(p+1=BS\) with primes \(R,S>(10p^2)^{1/3}\), then neither prime can divide \(su\). If one seeks solutions using only \(su\mid p^2-1\), this forces \(su\mid AB\). It leaves open solutions involving other primes.

## Sharpness without primality

Choose \(a\equiv2\pmod3\) positive and fixed. Let \(U\) run through positive odd integers coprime to 3. Define
\[
 C=4aU^2+3,\qquad E=(C+1)/3.
\]
Then \(4\mid E\), \(\gcd(C,E)=1\), and \(\gcd(CE,U)=1\). The following rows give parameters for explicit solutions at positive integers \(p\equiv1\pmod4\).

| \(s\) | \(u\) | \(d\) | \(b\) | \(p\) |
|---|---|---|---|---|
| \(E\) | \(U\) | \(E-1\) | \(3\) | \((4aU-1)E+1\) |
| \(1\) | \(EU\) | \(E-1\) | \(CE-1\) | \((4aU-1)E+1\) |
| \(C\) | \(EU\) | \(CE-1\) | \(E-1\) | \((4aU-1)CE+1\) |

Set \(v=bs-u\). The inequalities \(v\ge u\) follow from \(C\ge 8U^2+3\) and \(E\ge4\). In all rows \(4asu=p+d\). For the first row \(3(E-1)=4aU^2+1\), and for the last two
\[
 (CE-1)(E-1)=CE^2-(C+1)E+1=4aU^2E^2+1.
\]
Thus \(bd=4au^2+1\), giving \(pb+1=4auv\). The displayed denominators yield a solution by direct substitution. They obey the normalization, since \(\gcd(s,u)=1\) and \(\gcd(b,u)=1\) imply \(\gcd(u,v)=1\).

In the first row \(\gcd(s,p-1)=E\), and in the second \(\gcd(u,p-1)=E\). Here \(E\) grows as \(U^2\) and \(p\) as \(U^3\). In the third row \(\gcd(su,p-1)=CE\), growing as \(U^4\) while \(p\) grows as \(U^5\). The inequalities therefore have optimal exponents in this broader integral setting. For a prime example of the third row, \(a=11\), \(U=7\) gives \(p=477225361\), \(C=2159\), \(E=720\). There is no assertion that these polynomial values are prime infinitely often.

\clearpage

# A weighted Gram matrix approach

For a prime \(p\equiv1\pmod 8\), take positive integers \(e,a,b,f\) satisfying
\[
p=4eab-f,\qquad f\mid a+b.
\]
Put \(c=(a+b)/f\). This suffices for an Erdős–Straus solution with denominators \(eab,peac,pebc\). We may restrict \(e\) to squarefree values, since a square factor can be absorbed by multiplying both \(a\) and \(b\) by its square root. We have \(4e-2\le p\) because \(f\le a+b\le ab+1\), so \(ep\) is squarefree.

Write \(q=4eac-1\) and \(r=2a\). The conditions are equivalent to the existence of positive \(q,r,f\) with
\[
p=qf-er^2,\quad r\equiv0\pmod 2,\quad 2er\mid q+1.
\]
Indeed, the reverse direction takes \(a=r/2,\ c=(q+1)/(2er),\ b=cf-a\). The resulting \(b\) is positive by the equation for \(p\).

## An exact count

Fix any positive \(q,r,f\) satisfying \(p=qf-er^2\), with \(q\) odd and \(ep\) squarefree. The number of ordered integer vectors \(u,v\in\mathbb Z^4\) with
\[
\langle u,u\rangle=q,\qquad \langle u,v\rangle=er,\qquad
\langle v,v\rangle=ef
\]
is exactly \(8r_3(ep)\), where \(r_3\) counts ordered signed representations by three squares. In particular this number depends only on \(ep\), even before the divisibility condition \(2er\mid q+1\) is imposed.

**Proof.** Use Hamilton quaternions with integer coordinates and norm \(N(x)=x\bar x\). Then \(H=u\bar v\) has real part \(er\) and its imaginary coordinates have squared length \(qef-e^2r^2=ep\). Conversely, each such \(H\) has norm \(qef\). It is primitive since \(ep\) is squarefree. We show there are precisely eight choices of a left factor of norm \(q\), each determining the second vector uniquely.

Let \(\ell\) be an odd prime dividing \(q\). Modulo \(\ell\) the quaternion algebra is the matrix algebra of order two, with norm given by determinant and conjugation by adjugation. Explicitly, take
\[
i=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
j=\begin{pmatrix}A&B\\B&-A\end{pmatrix}
\]
with \(A^2+B^2=-1\) in \(\mathbb F_\ell\). Such a pair exists since the sets of squares and of negative squares minus one both have size \((\ell+1)/2\). The matrices \(1,i,j,ij\) are linearly independent, and \(i^2=j^2=-1\), \(ij=-ji\).

The reduction of \(H\) has rank one since it is nonzero and singular. The lattice of integer quaternions \(D\) satisfying \(\bar D H=0\pmod\ell\) has index \(\ell^2\). Indeed, the corresponding matrices have both columns in the image line of \(H\), as follows by checking the two by two minors of each column of \(D\) with the image line. Every such \(D\) has norm divisible by \(\ell\). The open four-ball of radius \(\sqrt{2\ell}\) has volume \(2\pi^2\ell^2>16\ell^2\), so Minkowski's convex body theorem gives a nonzero lattice vector of norm strictly below \(2\ell\), hence of norm \(\ell\). Thus \(H=D K\) with \(K=\bar D H/\ell\) integral.

Every left factor \(U\) of \(H\) of norm \(q\) also has both columns in the image line modulo \(\ell\), since it is singular and its image contains that of \(H\). Consequently \(U=D U'\) with \(U'=\bar D U/\ell\) integral. This gives a bijection between left factors of norm \(q\) of \(H\) and left factors of norm \(q/\ell\) of the primitive quaternion \(K\). Primitivity holds because any common integer factor of the coordinates of \(K\) would divide all coordinates of \(H\). Iterating reaches norm one, for which there are eight integer units. This proves the count. \(\square\)

Legendre's three-square theorem now gives a representation by vectors exactly when \(ep\not\equiv7\pmod 8\), since \(ep\) is squarefree. This excludes only \(e\equiv7\pmod8\) for the primes under discussion. The formula shows that varying the three-square representation cannot by itself force the required divisibility. The missing step is to find at least one scalar triple satisfying it for some weight.

## A check on the unweighted approach

For \(p=3361\), no square weight works. After absorption, \(e=1\) would require \(f\equiv3\pmod4\) and \(f\le(p+4)/3\). The 280 possibilities can be checked by trying every factor pair of \((p+f)/4\) and testing divisibility of the sum by \(f\). The accompanying script `gram-test.py` performs that check and also confirms that the first successful weight is 5. The certificate \((e,a,b,f)=(5,5,34,39)\) gives \(q=99\), \(r=10\). One pair of vectors is \(u=(-9,-4,-1,1)\) and \(v=(-9,7,-4,-7)\).

\clearpage

# Exact multiplicities in a family of Erdős–Straus congruences

This note counts the distinct residue classes provided by one classical family of solutions, including for composite moduli. It leaves open whether every required integer is covered. No claim of priority is intended.

## The family

Fix integers \(K\ge 2,\ h\ge 1\) with \(q=Kh-1>1\). Write \(\tau\) for the number of positive divisors. Consider the set
\[
 R_K(h)=\{-K d\bmod q:\ d\mid h^2,\ d>0\}.
\]

Every positive \(n\) in one of these classes has a three-term representation of \(K/n\). Indeed, write \(d=ma^2\) with \(m\) squarefree. Since \(d\mid h^2\), we have \(ma\mid h\). Put \(c=h/(ma)\). The congruence \(n\equiv -Kma^2\pmod q\) gives \(nc+a\equiv0\pmod q\). Set \(b=(nc+a)/q>0\). Then \(Kmabc=nc+a+b\), so
\[
 \frac K n=\frac{1}{mab}+\frac{1}{nmac}+\frac{1}{nmbc}.
\]
Conversely, every triple \(m,a,c\ge1\) with \(mac=h\) gives a class in this set by taking \(d=ma^2\). Equivalently the classes are \(-u/v\bmod q\) for coprime positive \(u,v\) with \(uv\mid h\). Here \(v\) is invertible modulo \(q\). This equivalence follows by reducing \(d/h=u/v\) to lowest terms, so \(uv\mid h\), and using \(Kh\equiv1\pmod q\). In the other direction take \(d=h u/v\).

For \(K=4\) this is the second Type II family in [Elsholtz–Tao, Proposition 1.9 and §10](https://arxiv.org/abs/1107.1010v6). See [Trybushnyi, Lemma 2.1](https://arxiv.org/abs/2611.14167v2) for the identity and its attribution to earlier work. [Dahan, Lemmas 3.12 and 4.19](https://arxiv.org/abs/2608.24035v2) proves distinctness for pairs \(u,v\le J\) when \(q\) is prime and \(q>J^2\). The discussion before his Proposition 4.34 compares with the untruncated parameter count \(\sum_{e\mid h}2^{\omega(e)}=\tau(h^2)\), where \(\omega\) counts distinct prime factors. Trybushnyi's Appendix A.3–A.4 treats duplicates in a sieve with moduli modified by removing factors. [Pomerance and Weingartner, §4](https://arxiv.org/abs/2511.16817v2) use Vaughan's lower bound \(\lfloor\tau(h^2)/2\rfloor\) for primes \(q=Kh-1\), \(K\ge4\). Their formula (4.1) reduces to this value by multiplicativity of the divisor sum inside the floor.

## Theorem

For each positive integer \(C\), start with \(H_0=0,\ B_0=1\) and form
\[
 H_j=H_{j-1}+K C B_{j-1},\qquad
 B_j=B_{j-1}+K H_j-(-1)^{j-1}\qquad(j\ge 1).
\]
The dependence of \(H_j,B_j\) on \(K,C\) is implicit.

* Each residue occurs once or twice among the divisors giving \(R_K(h)\).
* Every pair \(d>d'\) giving the same residue has the unique form
\[
 (d,d')=(gB_j,gB_{j-1}),\quad j\ \text{odd},\quad H_j(C)=h,\quad g\mid C.
\]
Conversely each such choice gives a pair.
* In particular the exact count is
\[
 |R_K(h)|=\tau(h^2)-
 \sum_{\substack{C\ge1,\ j\ge1\ \mathrm{odd}\\ H_j(C)=h}}\tau(C).
\]
Thus all classes are distinct exactly when \(K\nmid h\), and every collision satisfies \(d-d'=q\gcd(d,d')\).

### Proof

Suppose \(d>d'\) collide. Let \(g=\gcd(d,d')\), \(A=d/g\), \(B=d'/g\). As \(gAB=\operatorname{lcm}(d,d')\mid h^2\), we can put \(C=h^2/(AB)\) with \(g\mid C\). Since \(q\) is coprime to \(Kg\), we have \(A-B=kq\) for some integer \(k\ge1\).

We have \(d\ge A\ge Kh\), while \(d'=gB\le CB=h^2/A\le h/K\). A third divisor in the same class would put the middle divisor in both disjoint ranges. This proves the multiplicity bound.

For descent allow either sign \(\epsilon=\pm 1\) in the system
\[
 A>B\ge1,\qquad \gcd(A,B)=1,\qquad
 h^2=CAB,\qquad A-B=k(Kh-\epsilon).
\]
Our pair starts at \(\epsilon=1\). Set \(H=h-KkBC\). Substitution gives
\[
 hH=CB(B-\epsilon k).
\]
Since \(h^2\ge CBk(Kh-\epsilon)\ge (K-1)CBkh\), a negative \(H\) would have \(0<|H|<CBk/h\le 1\), which is impossible. If \(H=0\), then \(B=\epsilon k\), hence \(\epsilon=1\) and \(B=k\). As \(k\mid A-B\), coprimality gives \(B=k=1\) and \(h=KC\).

If \(H>0\), define \(D=B-\epsilon k-KkH\). Using \(h=H+KkBC\) gives
\[
 H^2=CBD,\qquad B-D=k(KH+\epsilon).
\]
Thus \(0<D<B\). Every prime factor of \(B\) divides \(H\), so it cannot divide \(KH+\epsilon\). Also \(\gcd(B,k)=1\). It follows that \(\gcd(B,D)=1\). We have the same system with \((A,B,h,\epsilon)\) replaced by \((B,D,H,-\epsilon)\) and \(0<H<h\).

Consequently descent terminates at the zero case with \(k=1\). Reversing these uniquely determined steps gives precisely the stated recurrence, starting from \(H_0=0,\ B_0=1\). The initial sign and terminal sign are both \(+1\), so the original index is odd.

Conversely the recurrence gives \(H_j^2=CB_{j-1}B_j\). At \(j=1\) this follows from \(H_1=KC,\ B_1=K^2 C\), and for the induction step expand \((H_{j-1}+KCB_{j-1})^2\) using the previous identity and \(B_{j-2}=B_{j-1}-K H_{j-1}-(-1)^{j-1}\). Any prime factor of \(B_{j-1}\) divides \(H_j\), hence cannot divide \(B_j\). Therefore \(\gcd(B_j,B_{j-1})=1\). When \(j\) is odd, \(B_j-B_{j-1}=KH_j-1\), and each \(g\mid C\) produces the claimed colliding divisors of \(H_j^2\). This proves both directions and the formula. All \(H_j\) are multiples of \(K\), and every multiple of \(K\) occurs at \(j=1\). \(\square\)

For example, \(K=4,\ h=8,\ q=31\) gives the two collisions \((32,1),(64,2)\). Later terms do matter. With \(K=4,\ C=5,\ j=3\), one has \(H_3=132840,\ q=531359\) prime and \((B_3,B_2)=(537920,6561)\). This pair and its multiple by 5 occur in addition to the \(j=1\) pairs.
