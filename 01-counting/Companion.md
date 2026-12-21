# Two tests for a putative Erdős–Straus counterexample

Let \(p\equiv1\pmod4\) be prime. Fix a prime \(q\ne p\) with \(q\equiv3\pmod4\) and put

\[
 A=(p+q)/4,\qquad B=(pq+1)/4,\qquad G=(\mathbb Z/q\mathbb Z)^\times.
\]

For \(N\) equal to \(A\) or \(B\), let \(S_N\subseteq G\) consist of the residue classes of all positive divisors of \(N\). Both numbers are coprime to \(q\).

## Divisor restrictions

Failure of the conjecture at \(p\) implies
\[
 S_A\cap(-S_A)=S_B\cap(-S_B)=\varnothing,
 \qquad S_A\cap(-p^{-1}S_A)=\varnothing.
\]

To see this, take \(4x=p+d\) with positive integers \(x,d\). For a positive divisor \(U\mid(px)^2\) satisfying \(U\equiv -px\pmod d\), the numbers
\[
 y=(px+U)/d,\qquad z=(px+(px)^2/U)/d
\]
are integers provided \(\gcd(px,d)=1\). In that case the congruence transfers to the complementary divisor by inversion. They satisfy \(1/y+1/z=d/(px)\), as required. In the constructions below either \(d=q\), or \(d\) is a divisor of \(4as^2+1\) known to be coprime to \(px\) as detailed below.

For \(N=A\) take \(x=A\), \(d=q\). A pair of divisors \(s,t\) of \(A\) gives \(V=As/t\mid A^2\) because \(As/t\) and \(At/s\) are integers. If \(s/t\equiv-1\pmod q\), use \(U=pV\). If \(s/t\equiv-p\pmod q\), use \(U=V\). The latter condition is equivalent to the final intersection being nonempty after swapping the two divisors.

For \(N=B\), take divisors with ratio \(-1\pmod q\), cancel their common divisor, and call the resulting coprime numbers \(s,t\). Then \(B=ast\) and \(s+t=bq\) for positive integers \(a,b\). Since \(4ast=pq+1\), we have \(4as^2\equiv-1\pmod q\). Put
\[
 d=(4as^2+1)/q,\qquad x=asb.
\]
Now \(p+d=4x\). We have \(p\nmid as\), since \(p\nmid B\), and \(b=(s+t)/q\le (B+1)/q=(pq+5)/(4q)<p\). Thus \(p\nmid x\), giving \(\gcd(px,d)=1\). The integer \(V=as^2\mid x^2\) satisfies \(4V\equiv-1\pmod d\), so \(U=x^2/V\equiv-4x^2\equiv-px\pmod d\). This completes the construction.

## Prime factor bounds

Let \(H=\{g\in G:gS_N=S_N\}\) be the multiplicative stabilizer, \(h=|H|\), and \(M=(q-1)/(2h)\). Let \(\Omega_{\rm out}(N)\) count prime factors of \(N\), with multiplicity, whose residues lie outside \(H\).

If \(p\) fails the conjecture, then \(H\) lies in the subgroup of squares, \(M\) is an odd integer, and
\[
 \Omega_{\rm out}(N)\le M-1.
\]
In fact, \(-1\notin H\) by the first restriction. The cyclic group \(G\) has order twice an odd integer and its only involution is \(-1\). Consequently \(H\) has odd order and lies in the squares. The image of \(S_N\) in \(G/H\) contains at most \(M\) elements by disjointness from its negative. Build this image from \(\{1\}\) by adjoining prime factors one at a time. For each prime factor with image \(r\), replace the current set \(T\) by \(T\cup rT\). If \(r\ne1\) and this step fails to increase the size, then \(rT=T\), and the same equality persists for all later sets by commutativity. This contradicts the trivial stabilizer of the final image. Thus the final size is at least \(1+\Omega_{\rm out}(N)\).

For \(N=A\) and \(p\) a quadratic nonresidue modulo \(q\), put \(c=-p^{-1}\pmod q\) and let \(\ell\) be its order in \(G/H\). Then
\[
 \ell>1,\qquad \Omega_{\rm out}(A)\le M(1-1/\ell)-1.
\]
Indeed \(c\) is a square, so \(\ell\) is odd. Since \(S_A\) is disjoint from \(cS_A\), its image contains at most \((\ell-1)/2\) elements from each of the \(2M/\ell\) cycles of multiplication by \(c\) in \(G/H\). The bound follows from the previous growth argument.

In particular, if \(q=2m+1\) for an odd prime \(m\), and \(p\) is a quadratic nonresidue modulo \(q\), then \(H\) is trivial for \(A\). Otherwise it would be the full subgroup of squares and contain \(c\). Thus \(\ell=m\) and at most \(m-2\) prime factors of \(A\), counted with multiplicity, can differ from \(1\pmod q\). For example, if \(p\equiv2\) or \(6\pmod{11}\), at most three prime factors of \((p+11)/4\) can differ from \(1\pmod{11}\).

## Exact residue lists at \(q=11\)

For \(N=A\) or \(B\), write down the residues modulo 11 of its prime factors, counting repeats and dropping every residue 1. When \(N=A\), the relevant lists for a counterexample must be as follows, up to reordering.

| \(p\bmod11\) | Permitted lists for \(A\) |
|---|---|
| 2 | \((6), (2,3), (2,6,6)\) |
| 6 | \((7), (3,6), (6,6,6)\) |

For \(B\), either every prime factor is a square modulo 11, or the list must be among
\[
 (2,7),\ (6,6),\ (2,3,6),\ (5,7,7),\ (2,6,6,6),\ (7,7,7,7).
\]
Indeed, if \(B\) has a prime factor that is a nonresidue, the stabilizer cannot be all the squares. Otherwise \(S_B\) would contain both cosets and hence all of \(G\). Thus in this case \(H\) is trivial and the list has length at most four.

The lists can be checked by a short enumeration, reproduced in `profiles.py`. For \(A\), take all nondecreasing lists from 2 through 10 of length at most three with product \(3p\bmod11\). For \(B\), take lengths at most four, product 3, and require at least one nonresidue. Form the set of all subset products, including 1, then discard lists violating one of the applicable divisor restrictions. The surviving lists characterize only these particular tests.

For instance, \(p=132721\equiv1\pmod{840}\) has \(p\equiv6\pmod{11}\) and \(A=33183=3^3\cdot1229\). Its four prime factors all differ from 1 modulo 11. Taking \(s=27,t=1\) gives \(s/t\equiv-p\pmod{11}\) and the explicit identity
\[
 \frac4{132721}=\frac1{33183}+\frac1{400452444}+\frac1{1968461067412}.
\]

## Why the nonresidue iteration alone does not prove descent

Suppose \(p\equiv1\pmod{24}\). For any prime quadratic nonresidue \(r<p\) modulo \(p\), take \(k=1\) if \(r\equiv3\pmod4\), and \(k=3\) otherwise. Both \(3\) and \(4\) are quadratic residues modulo \(p\), so the integer \((p+kr)/4<p\) is a quadratic nonresidue modulo \(p\). Hence it has a prime factor \(r'<p\) which is a nonresidue modulo \(p\). This procedure always stays below \(p\), but it can increase \(r\). For \(p=409\) the primes \(7\) and \(13\) are nonresidues and
\[
 (409+7)/4=104=2^3\cdot13,\qquad
 (409+3\cdot13)/4=112=2^4\cdot7.
\]
The only choices give a cycle. This example rules out unconditional strict descent by this rule. It does not rule out a descent that uses further conditions on a hypothetical counterexample.

The divisor bounds are necessary conditions. To deduce the conjecture from them one would need to show that some auxiliary prime violates a bound or produces a divisor intersection for every candidate \(p\). The argument here does not establish that assertion.

\clearpage

# Exact multiplicities in a family of Erdős–Straus congruences

This note counts the distinct residue classes provided by one classical family of solutions, including for composite moduli. It leaves open whether every required integer is covered. The elementary argument is independent of the sieve estimates in the final section. No claim of priority is intended.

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

## How much is lost to repeated classes?

Write \(\Delta_K(h)=\tau(h^2)-|R_K(h)|\). All terms with \(j\ge3\) contribute a bounded amount, even when summing over every modulus with weight \(1/q\). Indeed \(B_j\ge K H_j\) for \(j\ge1\), whence
\[
 H_j(C)\ge KC(1+K^2C)^{j-1}.
\]
Consequently
\[
 \sum_{C\ge1}\sum_{j\ge3}
 \frac{\tau(C)}{KH_j(C)-1}\ll_K\sum_{C\ge1}\frac{\tau(C)}{C^3}<\infty.
\]

For fixed \(K\), as \(X\to\infty\), this gives
\[
 \sum_{\substack{1<q=Kh-1\le X}}\frac{\Delta_K(h)}q
 =\sum_{C\le(X+1)/K^2}\frac{\tau(C)}{K^2C-1}+O_K(1)
 =\frac{(\log X)^2}{2K^2}+O_K(\log X).
\]
For the last step one may replace \(1/(K^2C-1)\) by \(1/(K^2C)\) with bounded total error, then sum \(\sum_{ab\le Y}1/(ab)=\tfrac12(\log Y)^2+O(\log Y)\).

### Weighted count of distinct classes

As a consequence, with \(L=\log((X+1)/K)\), Euler's constant \(\gamma\) and the Riemann zeta function \(\zeta\), the total is
\[
 \sum_{\substack{1<q=Kh-1\le X}}\frac{|R_K(h)|}{q}
 =\frac{L^3}{6K\zeta(2)}
 +\left(\frac{3\gamma}{2K\zeta(2)}
        -\frac{\zeta'(2)}{K\zeta(2)^2}
        -\frac1{2K^2}\right)L^2+O_K(L).
\]
In particular the collision correction appears in the coefficient of \(L^2\).

To see this, write \(\tau_3(r)\) for the number of ordered triples of positive factors of \(r\). Then
\(\tau(h^2)=\sum_{d^2\mid h}\mu(d)\tau_3(h/d^2)\)
by checking prime powers. Put \(Y=(X+1)/K\). The raw weighted count with multiplicity is
\[
 \frac1K \sum_{d\le\sqrt Y}\frac{\mu(d)}{d^2}
      \sum_{abc\le Y/d^2}\frac1{abc} + O_K(1),
\]
since changing \(1/(Kh-1)\) to \(1/(Kh)\) costs at most a constant times \(\sum_h \tau_3(h)/h^2=\zeta(2)^3\), apart from the possible omitted initial term. For \(Z\ge1\), repeated harmonic summation gives
\[
 \sum_{abc\le Z}\frac1{abc}
 =\frac{(\log Z)^3}{6}+\frac{3\gamma}{2}(\log Z)^2+O(1+\log Z).
\]
Indeed the two-factor sum is \(\tfrac12(\log Z)^2+2\gamma\log Z+O(1)\). Both estimates follow by summing the previous one against \(1/a\) at \(Z/a\), starting with the harmonic sum \(\log Z+\gamma+O(1/Z)\). For \(i=1,2\), partial summation gives
\[
 \sum_{a\le Z}\frac{(\log(Z/a))^i}{a}
 =\frac{(\log Z)^{i+1}}{i+1}+\gamma(\log Z)^i
 +O((1+\log Z)^{i-1}).
\]
Now expand in powers of \(L-2\log d\), using
\(\sum\mu(d)/d^2=1/\zeta(2)\) and
\(\sum\mu(d)\log d/d^2=\zeta'(2)/\zeta(2)^2\).
Extending these sums to infinity costs \(O((1+L)^3/\sqrt Y)\) by absolute convergence and integral comparison. Subtracting the collision loss gives the stated result.

### Prime moduli

There is a sharper order for prime \(q\). For a fixed positive integer \(A\), define
\[
 \rho_A=\frac1{\varphi(A)}\prod_{\ell\ \mathrm{prime},\ \ell\nmid A}
       \left(1+\frac1{\ell(\ell-1)}\right).
\]
Then
\[
 \sum_{\substack{q=Kh-1\le X\\q\ \mathrm{prime}}}
 \frac{\Delta_K(h)}{q}
 =\rho_{K^2}\log X+O_K((\log\log X)^2).
\]
In particular this loss has lower order than the full weighted divisor count, of order \((\log X)^2\) for \(K=4\) by [Dahan, Proposition 4.34](https://arxiv.org/abs/2608.24035v2). This statement concerns the weighted counts of residues. It gives no independence of the congruence tests for an individual integer.

**Proof.** By the bounded tail it suffices to handle \(j=1\), with \(A=K^2\) and \(q=AC-1\). We give the standard divisor-switching calculation, using the Bombieri–Vinogradov theorem and the Brun–Titchmarsh inequality. Write \(\pi(x;b,r)\) for the count of primes up to \(x\) congruent to \(r\bmod b\). First,
\[
 \sum_{d\le y}\frac{1}{\varphi(Ad)}
 =\rho_A\log y+O_A(1).
\]
Indeed \(1/\varphi(Ad)=(\varphi(A)d)^{-1}\sum_{e\mid d,\ (e,A)=1}\mu^2(e)/\varphi(e)\). Summing over multiples of \(e\) gives the claim by the harmonic sum formula, since \(\sum_{e\ge1}\mu^2(e)\log(2e)/(e\varphi(e))\) converges.

Set \(Y=\sqrt{(x+1)/A}\), \(D=\sqrt{x}/(A(\log x)^L)\) with \(L\ge 2\) sufficiently large. Count divisors in pairs with smaller member \(d\le\sqrt C\). For \(d\le D\), dropping the condition \(d\le\sqrt C\) adds at most \(d\) terms per \(d\), since \(C<d^2\) must be a multiple of \(d\). The square correction is \(O(Y)\). Thus
\[
 \sum_{\substack{AC-1\le x\\ AC-1\ \mathrm{prime}}}\tau(C)
 =2\sum_{d\le D}\pi(x;Ad,-1)
 +O\left(D^2+Y+\sum_{D<d\le Y}\pi(x;Ad,-1)\right).
\]
Brun–Titchmarsh bounds the last sum by
\(O_A((x/\log x)\sum_{D<d\le Y}1/\varphi(Ad))=O_A(x\log\log x/\log x)\).
Bombieri–Vinogradov gives
\[
 2\sum_{d\le D}\pi(x;Ad,-1)
 =2\operatorname{Li}(x)\sum_{d\le D}\frac1{\varphi(Ad)}
   +O_A(x/(\log x)^2)
 =\rho_A x+O_A(x\log\log x/\log x).
\]
Partial summation with weight \(1/q\) gives the prime-modulus formula. \(\square\)

## Reproduction and scope

Run **python3 verify.py** from this directory to reproduce **checks.txt**. It compares every predicted pair of colliding divisors against direct modular reduction for \(2\le K\le8,\ 1\le h\le150000,\ Kh-1>1\). At \(K=4\) this tests 8,529,198 divisor occurrences and 400,763 pairs. These checks support the algebra and do not verify the conjecture over a new range.

The question left by this calculation is whether an arbitrary prime under study belongs to even one of the classes as the modulus varies, or admits a solution by another family. The calculation determines exactly how many classes are available at each modulus. It gives no such universal existence statement.

\clearpage

# Rigidity of polynomial decompositions over positive definite quadratic forms

Given a prime \(p=a^2+b^2\), the coordinates \(a,b\) contain arithmetic information beyond a fixed collection of congruences on \(p\). Can finitely many rational formulas in these coordinates supply three denominators for every such prime? The following argument gives a negative answer. It places no restriction on search algorithms that use an unbounded choice of parameters.

## 1. Polynomial rigidity

**Proposition.** Let \(P\) be a positive definite homogeneous quadratic form over \(\mathbb Q\) in \(r\ge 2\) variables. Suppose \(x,y,z\) are polynomials over \(\mathbb Q\) in those variables and
\[
\frac4P=\frac1x+\frac1y+\frac1z
\tag{1}
\]
as rational functions. Suppose all three denominators are positive at some common nonzero real input. Then \(x,y,z\in\mathbb Q[P]\).

**Proof.** Write \(R=\mathbb Q[t_1,\ldots,t_r]\). The form \(P\) is irreducible because a product of real linear forms would have nonzero real zeros. In this unique factorization domain, \(P\) is prime.

First, positivity holds throughout \(U=\mathbb R^r\setminus\{0\}\). Indeed, wherever all three denominators are positive, (1) implies that each exceeds \(P/4\). Consequently the common positivity set is both open and closed relative to the connected space \(U\). It is nonempty by hypothesis.

Each denominator has degree at least two by that lower bound. Each has even degree, since a nonzero leading form of odd degree takes both signs. At least one denominator has degree exactly two. Otherwise along a ray \(t=s v\) on which all the leading forms are nonzero, the right side of (1) is \(O(s^{-4})\) while the left side is of order \(s^{-2}\).

We show that one denominator is \(\alpha P+\beta\) with \(\alpha\ne0\), allowing permutation of the three.

* If \(x\) alone has degree two, along every such generic ray
  \[
  4x-P=P x\left(\frac1y+\frac1z\right)=O(1)
  \quad(s\to\infty).
  \]
  This forces the positive-degree homogeneous parts of \(4x-P\) to vanish on an open set of directions, hence identically.

* Now suppose at least two denominators have degree two. Clearing (1) shows that \(P\mid xyz\). If \(P\) divides a degree-two denominator, this denominator is a constant multiple of \(P\). In the remaining case \(x,y\) have degree two, \(P\nmid xy\), and \(z=P d\) for a polynomial \(d\). Then
  \[
  (4d-1)xy=P d(x+y),
  \]
  so \(4d-1=P e\) for a polynomial \(e\). Since \(d>0\) on \(U\) and \(e/d=1/x+1/y\), we have
  \[
  (e x-d)(e y-d)=d^2,\qquad e x-d=d x/y>0\quad\text{on }U.
  \]
  The quotient ring \(R/(P)\) is a graded domain because \(P\) is homogeneous and prime. Its units are the nonzero constants, since the highest nonzero degrees add in a product. In this ring \(d=1/4\), so \(e x-d\) is a unit and equals a nonzero constant \(k\). Evaluating at the origin gives \(k=(e x-d)(0)\ge0\) by continuity. Hence \(e x=k+1/4\) modulo \(P\) is a nonzero constant, and \(x\) itself is a unit modulo \(P\). Since \(\deg x=2\), we obtain \(x=\alpha P+\beta\).

In either case write \(h=4x-P\), a nonzero polynomial by positivity. Then
\[
(h y-P x)(h z-P x)=(P x)^2.
\]
The polynomial \(x=\alpha P+\beta\) is irreducible because its highest-degree part is irreducible. Thus each factor on the left is a constant times a product of powers of \(P\) and \(x\), and lies in \(\mathbb Q[P]\). It follows that \(y,z\) lie in \(R\cap\mathbb Q(P)=\mathbb Q[P]\). For this last equality, a reduced quotient \(A(P)/B(P)\) of univariate polynomials has coprime numerator and denominator even in \(R\), by Bézout's identity, so a polynomial quotient forces \(B\) constant. This proves the proposition. \(\square\)

## 2. A finite list of rational formulas misses a positive proportion of primes

**Theorem.** Fix any finite list of positive definite integral binary quadratic forms \(P_j\). For each one, fix a finite list of triples of rational functions in \(a,b\) with rational coefficients. For an input prime \(p\), allow any choice of form, any integral representation \(P_j(a,b)=p\), and any listed triple for that form. Success means that its values are defined, positive integers and satisfy (1).

There exists a multiple \(M\) of 4 such that, for every \(\varepsilon>0\), at most
\[
O_{\varepsilon,\,\mathrm{lists}}(X^{1/2+\varepsilon})
\]
primes \(p\le X\) with \(p\equiv1\pmod M\) are successes. All primes in this progression are sums of two squares. The proportion of all primes missed by the list has lower limit at least \(1/\varphi(M)\).

The choice can depend arbitrarily on the input. Signs, swapping coordinates, complex conjugation, absolute values of coordinates and finitely many other piecewise rational choices are covered by expanding the list. The functions can also use \(p\) itself by substituting \(P_j(a,b)\).

**Proof.** For \(P_j(a,b)\le X\), positive definiteness bounds both coordinates by \(N=C\sqrt X\) with a fixed common constant \(C\). We use two elementary facts about this box.

1. A fixed nonzero bivariate polynomial vanishes at \(O(N)\) lattice points. Treat it as a polynomial in one variable, omitting the bounded number of rows on which it vanishes identically.
2. A fixed rational function in \(\mathbb Q(a,b)\) that is not a polynomial takes integral values at \(O_\delta(N^{1+\delta})\) lattice points for every \(\delta>0\). Write the function as \(A/B\) with coprime polynomials over \(\mathbb Q\) and integer coefficients, choosing the variable \(a\) so \(\deg_a B>0\). The Euclidean algorithm over \(\mathbb Q(b)\), followed by clearing denominators, gives
   \[
   V A+W B=D(b)
   \]
   for integer polynomials \(V,W\) and a nonzero integer polynomial \(D\). Omit the bounded number of rows where \(D(b)=0\) or the leading coefficient of \(B\) in \(a\) vanishes. On any remaining row, integrality implies \(B(a,b)\mid D(b)\). Each signed divisor occurs for at most \(\deg_a B\) values of \(a\). Since \(|D(b)|\ll (1+N)^{\deg D}\), the standard divisor bound \(\tau(m)\ll_\eta m^\eta\) gives the assertion by taking \(\eta\) sufficiently small.

By fact 1, triples for which (1) is not an identity contribute only \(O(N)\) successes in total, after clearing denominators. A zero function used as a unit-fraction denominator gives no successes. By fact 2, all triples with a nonpolynomial entry contribute \(O_\delta(N^{1+\delta})\) successes. These estimates count representations and therefore bound the number of successful primes.

Discard polynomial identities with no common positive point. By the proposition, each remaining triple is \((F(P_j),G(P_j),H(P_j))\) with univariate polynomials over \(\mathbb Q\). Choose \(M\) divisible by 4 and by all coefficient denominators of those polynomials. For \(p\equiv1\pmod M\), each difference \(F(p)-F(1)\) is an integer, and likewise for \(G,H\). Since \(P_j\) takes the value 1 at a nonzero real input, positivity from the proposition implies that \(F(1),G(1),H(1)\) are positive. Integrality at \(p\) would force all three to be integers at 1. This is impossible because three positive unit fractions sum to at most 3, whereas (1) requires 4.

Taking \(\delta=2\varepsilon\) gives the asserted bound. The prime number theorem for the fixed progression \(1\bmod M\) gives \(\sim\operatorname{Li}(X)/\varphi(M)\) primes, and Fermat's two-square theorem supplies the representations \(p=a^2+b^2\). \(\square\)

## 3. Algebraic formulas

**Corollary.** The same obstruction holds if each entry of each triple may be any root of a prescribed nonzero polynomial \(F(a,b,T)\) over \(\mathbb Q\), with positive degree in \(T\). The bound for the number of successes in the progression becomes \(O_{\mathrm{lists}}(X^{3/4}\log X)\).

**Proof.** Factor each \(F\) over \(\mathbb Q(a,b)\) into monic irreducible factors and a leading coefficient. Exclude the zeros of the leading coefficient, the poles of coefficients, and the zeros of discriminants of the individual irreducible factors. These lie on finitely many proper algebraic curves, hence account for \(O(N)\) points by fact 1 above. Repeated factors can be taken just once.

Every linear factor gives a rational function already covered in Section 2. For an irreducible factor of degree at least two, the generic Galois group acts transitively on the roots. At any remaining specialization with a rational root the specialized group fixes a root, so it is a proper subgroup under the specialization inclusion. Apply the integral version of the quantitative Hilbert irreducibility theorem of Cohen and Serre, as stated in Zywina, Theorem 1.2, with \(k=\mathbb Q\), \(n=2\) and box size \(N\). Such specializations number \(O(N^{3/2}\log N)\) per factor. Taking the finite union and applying Section 2 to all combinations of linear factors proves the claim. \(\square\)

## Scope and references

The obstruction concerns fixed finite families of algebraic expressions using one binary representation at a time. It leaves open methods based on an input-dependent factorization, an unbounded search, or formulas mixing several different representations. The theorem gives no counterexample to Erdős–Straus. No claim of priority is made.

* C. Elsholtz and T. Tao, [*Counting the number of solutions to the Erdős–Straus equation on unit fractions*](https://arxiv.org/abs/1107.1010), Proposition 1.9, for the related classification of polynomial solutions on prime progressions. The arguments here do not require that classification.
* H. Davenport, *Multiplicative Number Theory*, 3rd ed., revised by H. L. Montgomery, Springer, 2000, for the prime number theorem in arithmetic progressions.
* G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, 6th ed., Oxford University Press, 2008, for the two-square theorem and divisor estimates.
* D. Zywina, [*Hilbert's irreducibility theorem and the larger sieve*](https://arxiv.org/abs/1011.6465), Theorem 1.2, for the optional extension to algebraic expressions.

\clearpage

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