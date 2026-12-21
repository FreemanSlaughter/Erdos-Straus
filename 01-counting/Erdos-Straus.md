# Results and scope

The Erdős–Straus conjecture asks whether
\[
 \frac4n=\frac1x+\frac1y+\frac1z,\qquad x,y,z\in\mathbb Z_{>0},
\]
for every integer \(n\ge2\). A solution for a prime divisor of \(n\) scales to one for \(n\). Clearing denominators shows that for prime input \(p\) some denominator is a multiple of \(p\). At least one is at most \(3p/4\), so there are two possibilities. In **Type I** exactly one denominator is divisible by \(p\). In **Type II** exactly two are.

**Status.** These are research arguments for partial results. The universal conjecture remains unresolved by this work. No claim of priority is made. The arguments have been checked within this investigation and have not been independently refereed or formally verified.

## The main conclusions

**A. Many solutions.** For each fixed \(A>0\), all but \(O_A(X/(\log X)^A)\) primes in \((X,2X]\) have at least \(c_A (\log p)^3\) distinct unordered solutions of each type, for some \(c_A>0\). In particular the total number of solutions has order \((\log p)^{3+o(1)}\) on a set of primes of relative density one, using the mean upper bound of Elsholtz and Tao. The proof centers a count of congruences on the part of their moduli made up of large primes. For the higher moments, a single shared prime in a pair of moduli gives a saving that pays for the remaining correlations.

**B. A limitation on small congruences.** For a prime \(p\), let \(D(p)\) be the smallest displayed modulus of any hit in the seven families in the next section, or infinity if there is no hit. This convention is essential. The bound concerns the moduli displayed in that table. For some absolute \(b,B,\kappa>0\), if \(X,y\) are sufficiently large and \(\log y\le\kappa(\log X)^{1/10}\), then
\[
 \frac X{\log X}\exp(-B(\log y)^3)
 \ll \#\{X<p<2X:\ p\text{ prime},\ D(p)>y\}
 \ll \frac X{\log X}\exp(-b(\log y)^3).
\]
For example, **no fixed power of** \(\log p\) **can bound** \(D(p)\) **for all primes**. The proof first gives both bounds for independent residues. To reach primes it combines a result on random restrictions of Boolean formulas with estimates for primes in progressions.

**C. Quadratic characters.** Outside a fixed finite set of small primes, one may prescribe any pattern of quadratic residue and nonresidue signs and still find a compatible system of local units avoiding every family. This system need not come from an ordinary integer. For any finite subset of the prescribed signs and any finite list of hits, arbitrarily large primes realize those signs while avoiding the listed hits.

## Why the bounds leave room for exceptional primes

A lower bound for the number of solutions on most primes is compatible with a single counterexample. The constant in A depends on the moment order, so increasing that order with \(X\) is not justified by A. In B, the lower bound counts primes for which **larger moduli may work**. It gives no counterexample. The upper bound is still much larger than one throughout the proved range.

There is a concrete gap between the two scales. In fact the conjecture would follow if \(D(p)\le4p\) for every prime. Conversely any solution at \(p\) gives this bound. For Type I use the positive parameters of [Elsholtz and Tao, Proposition 2.2](https://arxiv.org/abs/1107.1010) with \(a\le b\). Then \(p=(4abd-1)c/(a+b)\ge3ad/2\) and \(f=4acd-p\mid4a^2d+1\), giving I.1. For Type II their Proposition 2.6 gives \(p=4abd-e\) with \(e\mid a+b\), hence \(p\ge2ab\). For odd \(p\) this makes \((p,4ab)=1\), hence \((e,4ab)=1\), giving II.1. The prime 2 has the solution \((1,2,2)\) and a hit in II.2 with \(f=3,a=d=1\). A direct derivation of the two parametrizations is also given in the companion note on finite verification.

## Literature checked

* [Elsholtz and Tao, 1107.1010v6](https://arxiv.org/abs/1107.1010v6) give the mean bounds, the two parametrizations and a classification of polynomially solvable primitive progressions. Their Theorem 1.8 gives a density-one lower exponent of \((\log 3)/2\) for prime inputs. Their Remark 1.2 describes a heuristic for the exponent 3.
* [Elsholtz and Planitzer, 1805.02945](https://arxiv.org/abs/1805.02945) give large lower bounds at infinitely many primes in each fixed reduced progression. Their quantifier is important when comparing this result with A.
* [Mihnea and Dumitru, 2509.00128](https://arxiv.org/abs/2509.00128) report verification through \(10^{18}\). We did not repeat this computation.
* [Dahan, 2611.08717](https://arxiv.org/abs/2611.08717) and [Trybushnyi, 2611.14167v2](https://arxiv.org/abs/2611.14167v2) treat the exceptional set using composite moduli. The latter preprint reports an upper bound \(X\exp(-c(\log X)^{3/4})\) for inputs with **no** solution, together with Lean verification. We did not run its formalization. This is a stronger rarity estimate for a different set from B.
* [Ventas, 2605.04551v3](https://arxiv.org/abs/2605.04551v3) explicitly uses a probabilistic model for shifts of the input. Summability under a model does not establish a deterministic assertion about all primes.
* [Bradford, 2602.11774v1, p. 4](https://arxiv.org/pdf/2602.11774v1#page=4) leaves the assertion that the displayed classes form a covering unproved. [Dyachenko, 2511.07465v1, Theorem 9.21](https://arxiv.org/pdf/2511.07465v1#page=28) requires both \(4bc-b-c=P\delta\) and \(b,c\le (\log P)^{A_0}\) for a fixed \(A_0\) and positive integer \(\delta\). These imply \(P<4(\log P)^{2A_0}\), impossible for sufficiently large primes. In the same version, Proposition 9.25 fails for \(g=2, b'=c'=1\). The lattice \(u+v\equiv0\pmod 2\) has diagonal period 1 and misses \([1,2)\times[2,3)\).

## A finite illustration

Among the 78,498 primes up to one million, the largest \(D(p)\) in the seven-family table was 303, attained only by \(p=915961\). The numbers surviving cutoffs 10, 20, 50, 100 and 200 were respectively 4832, 1367, 248, 45 and 4. The script `example.py` constructs the classes and checks them against a second enumeration for every modulus through 1000.

For that prime, choose \(a=1,c=38,d=2\). Then \(4acd-1=303\), and \(p\equiv-8=-4a^2d\pmod{303}\), a hit in II.2. This gives \(b=(pc+a)/303=114873\) and
\[
 \frac4{915961}=\frac1{229746}+\frac1{69613036}+\frac1{7996658284428}.
\]
The example shows how a prime that passes every smaller test can still have a solution.

## Reading guide

Section 2 lists the seven families, proves C and supplies the lower bound for B in the independent residue model. Section 3 proves the corresponding upper bound. Sections 4 and 5 prove A and can be read directly after the estimates in Section 3. Section 6 transfers the two probability estimates to primes, completing B. Constants and auxiliary variables in each section are local to that argument.

\clearpage

# A limitation of congruence methods for Erdős–Straus

Here is a probabilistic result about the seven families in Elsholtz and Tao, [*Counting the number of solutions to the Erdős–Straus equation on unit fractions*](https://arxiv.org/abs/1107.1010), Proposition 1.9. It concerns simultaneous avoidance of congruences. It does **not** give a counterexample to Erdős–Straus.

Write \(G=\widehat{\mathbb Z}^{\,*}=\prod_p \mathbb Z_p^*\), with its product probability measure \(\mu\) in which each unit class modulo \(m\) has mass \(1/\varphi(m)\). A *hit* means membership in any of the following congruences, with the displayed modulus \(m\). All parameters are positive integers. In an intersection the modulus is the product of the two coprime moduli.

| Family | Congruence for \(N\) | Conditions | \(m\) |
|---|---|---|---|
| I.1 | \(N\equiv-f\bmod 4ad\) | \(f\mid 4a^2d+1\) | \(4ad\) |
| I.2 | \(N\equiv-f\bmod 4ac,\ aN\equiv-c\bmod f\) | \((4ac,f)=1\) | \(4acf\) |
| I.3 | \(N\equiv-f\bmod 4cd,\ N^2\equiv-4c^2d\bmod f\) | \((4cd,f)=1\) | \(4cdf\) |
| I.4 | \(eN\equiv-1\bmod 4ab\) | \(e\mid a+b,\ (e,4ab)=1\) | \(4ab\) |
| II.1 | \(N\equiv-e\bmod 4ab\) | \(e\mid a+b,\ (e,4ab)=1\) | \(4ab\) |
| II.2 | \(N\equiv-4a^2d\bmod f\) | \(4ad\mid f+1\) | \(f\) |
| II.3 | \(N\equiv-4a^2d-e\bmod 4ade\) | \((4ad,e)=1\) | \(4ade\) |

**Theorem.** An absolute constant \(p_0\) exists with both of the following properties.

1. At every prime \(p>p_0\), prescribe an arbitrary sign \(\sigma_p\in\{-1,1\}\). There is an \(N\in G\) with \((N/p)=\sigma_p\) for every such \(p\), avoiding every hit. Here \((N/p)\) is the Legendre symbol. At all smaller primes we can require \(N\) to be a local square.
2. Let \(E_y\subset G\) consist of the units avoiding every hit whose modulus has largest prime factor at most \(y\), with no bound on prime powers. For every \(\eta>0\), as \(y\to\infty\),
   \[
   \mu(E_y)\ \ge\ \exp\{-O_\eta((\log y)^{3+\eta})\}.
   \]
   In particular, the fraction of unit classes modulo \(\operatorname{lcm}(1,\ldots,\lfloor y\rfloor)\) avoiding all the hits of modulus at most \(y\) is at least \(\exp(-(\log y)^{3+o(1)})\). Both conclusions hold uniformly if one also prescribes the sign at **one** prime \(p_0<q_*\le y\) as a measurable function of the coordinates at smaller primes. For the finite-modulus conclusion that function must only use residues visible in the least common multiple.

The first part rules out a finite cover by these congruences even for all sufficiently large primes in any prescribed finite pattern of quadratic characters away from \(p\le p_0\). Indeed, take a unit as above and reduce it modulo the least common multiple of all moduli in the proposed cover and all primes in the pattern. Dirichlet's theorem supplies arbitrarily large primes in that class. By the classification in Proposition 1.9 the same obstruction applies to a finite list of primitive residue classes solved by polynomials. This does not address a cover with moduli that grow with the input.

## Counting the congruences

Let \(K(m)\) count unit residue classes of hits with displayed modulus \(m\), allowing multiplicity from the parameter choices. There are two estimates we need. Write \(L(X)=\log(2X)\) and \(\tau_k\) for the ordered \(k\)-fold divisor function, with \(\tau=\tau_2\).

**First moment.** For \(X\ge 2\),
\[
\sum_{m\le X}K(m)\ll X L(X)^2. \tag{1}
\]

For I.1, sum \(\tau(4a^2d+1)\) over \(ad\le X/4\). Elsholtz–Tao Proposition 1.4 with coefficient \(4\) gives \(O(AD\log(2AD))\) on a rectangle \(a\le A,\ d\le D\). Split \(a\) into dyadic intervals and use \(d\le X/(4a)\) to get (1). For I.2 and II.3, count the parameter triples with product at most \(X\). For II.2, count triples with \(adk=(f+1)/4\le (X+1)/4\). Each such sum is \(O(X L(X)^2)\). For I.4 and II.1 it suffices to sum \(\tau(a+b)\) over \(ab\le X/4\). For each \(a\le b\) the sum over \(b\) is at most \(\sum_{h\le X/(2a)}\tau(h)\ll (X/a)L(X)\). Use symmetry and sum over \(a\).

For I.3 put \(\rho(d,f)=\#\{u\bmod f:u^2\equiv-d\bmod f\}\) for odd \(f\) coprime to \(d\), and zero otherwise. For such odd coprime arguments, division by \(2c\) shows that this bounds the number of classes. For every \(d,f\),
\[
\rho(d,f)\le \sum_{\substack{k\mid f\\ k\ {\rm odd}}}\left(\frac{-d}{k}\right).
\]
Indeed the right side is multiplicative in \(f\) and nonnegative, and for odd prime powers at which \(-d\) is a unit, the number of roots is 0 or 2. The symbols with odd composite denominator are Jacobi symbols, including value 1 at \(k=1\).

We claim \(\sum_{D\le d<2D}\sum_{f\le F}\rho(d,f)\ll DF\) for \(D,F\ge1\). Divisor switching and the floor error give, for fixed \(d\),
\[
\sum_{f\le F}\rho(d,f)
\le F\sum_{\substack{k\le F\\k\ {\rm odd}}}\frac{(-d/k)}{k}+O(F).
\]
The odd-denominator symbol, extended by zero on even integers, is the nonprincipal quadratic character of discriminant \(-4d\) (possibly imprimitive). Its partial sums are \(O(d)\) by periodicity. Thus the contribution inside the last sum for \(k>D\) is \(O(1)\) by partial summation. For odd \(k\le D\) that are not squares, the sum of \((-d/k)\) over \(D\le d<2D\) is \(O(k)\) by periodicity and zero mean. Square \(k\) contribute \(O(D)\) in total after weighting by \(1/k\). This proves the claim. Taking \(F=X/(4cD)\), summing over dyadic \(D\) and then over \(c\) proves (1) for I.3.

**Higher moments.** For every fixed positive integer \(h\) and \(\epsilon>0\), every prime \(q\), every \(Q=q^s\), \(s\ge0\), and \(M\ge1\),
\[
\sum_{\substack{m\le M\\q\nmid m}} K(Qm)^h
\ll_{h,\epsilon} Q^\epsilon M L(M)^{A_h}. \tag{2}
\]
Here and below, fixed exponents denoted by \(A\) may increase from line to line. The unrestricted estimate for \(\sum_{m\le M}K(m)^h\) follows by taking \(s=0\) and \(q>M\).

To prove (2), put \(n=Qm\). All terms are bounded by a fixed power of \(\tau(n)\) and a sum of the following divisor functions, in the precise sense
\[
K(n)\ll \tau(n)^4+\tau(n+1)^2+
\sum_{b\mid n}\tau(nb+1)+
\sum_{4ab=n}\tau(a+b). \tag{3}
\]
Indeed I.3 has at most \(2^{\omega(f)}\) roots for each admissible triple, where \(\omega(f)\) counts distinct prime factors. Also \(\tau_3(v)\le\tau(v)^2\). The other terms follow directly from the table.

The bound \(\tau(v)\ll_\delta v^\delta\) handles all \(m<Q\) on taking \(\delta\) small in terms of \(h,\epsilon\). Work on a dyadic block \(T\le m<2T\) with \(T\ge Q\), using blocks starting at \(Q\). We recall two elementary bounds used here.

* For every fixed \(j\), \(\sum_{u\le T}\tau(u)^j\ll_j T L(T)^{A_j}\). This follows from \(\tau(u)^j\le\tau_{2^j}(u)\) and divisor summation.
* For \(T\ge 2\), \(1\le v\le 10T^4\), and fixed \(j\), there is a constant \(B_j\) such that
  \[
  \tau(v)^j\ll_j\sum_{\substack{\ell\mid v\\\ell\le T^{1/4}}}\tau(\ell)^{B_j}.
  \]
  To see this, factor off the bounded number of prime factors larger than \(T^{1/8}\), counted with multiplicity. Group the rest until each product first reaches \(T^{1/8}\), leaving at most one smaller group. Each group has product at most \(T^{1/4}\), and the number of groups is bounded absolutely. Apply submultiplicativity and take the largest divisor count among the groups, including 1 if necessary.

For the third term of (3) write \(b=q^i B,\ m=BC,\ 0\le i\le s\). The polynomial inside \(\tau\) is \(q^{s+i} B^2 C+1\). For the fourth term write \(a=q^i B,\ b=q^{s-i}C,\ BC=m/4\) when \(q\) is odd. After removing \(q^{\min(i,s-i)}\) from \(a+b\), at a cost of at most \(s+1\) in the divisor bound, the remaining polynomial is \(q^u B+q^v C\) with \(\min(u,v)=0\). When \(q=2\) the fourth term is present only for \(s\ge2\), and the same argument uses \(s-2\) in place of \(s\) and \(BC=m\). If \(u\ne v\), the remaining value is coprime to \(q\) since \(q\nmid BC\).

For each fixed \(i\), the sum over these \(B,C\) of any fixed power of the divisor function of the polynomial is \(O_j(T L(T)^{A_j})\). Indeed, the polynomial is positive and at most \(10T^4\). Fix the smaller variable, say \(w\ll\sqrt T\), and count values of the larger modulo a divisor \(\ell\le T^{1/4}\). For the first polynomial the coefficients needed for inversion are units modulo \(\ell\) because the constant term is 1. For the second this follows from the preceding coprimality, or both coefficients are 1. Hence the larger variable lies in at most \(2^{\omega(\ell)+1}\) classes, using the elementary root bound for squares of units modulo prime powers, including powers of 2. The count is
\[
\ll 2^{\omega(\ell)}\left(\frac{T}{w\ell}+1\right)
\ll 2^{\omega(\ell)}\frac{T}{w\ell}.
\]
Now use the small-divisor bound, sum over \(w\), and use \(\sum_{\ell\le T}\tau(\ell)^j/\ell\ll_j L(T)^{A_j}\). The term \(\tau(n+1)\) is handled by the same argument with just the linear polynomial \(Qm+1\).

Finally, raising a sum of \(l\) nonnegative terms to the \(h\)th power costs at most \(l^{h-1}\) times the sum of their \(h\)th powers. Here \(l\ll (s+1)\tau(m)\). Any \(\tau(m)\) weight in the double sums is absorbed by Cauchy–Schwarz, using the preceding estimates with twice the exponent and \(\sum_{BC\le 2T}\tau(BC)^j\le\sum_{m\le 2T}\tau(m)^{j+1}\). Factors polynomial in \(s+1\) are \(O_{h,\epsilon}(Q^\epsilon)\). Summing the blocks proves (2).

## Bounding the loss at a new prime

Write \(P^+(d)\) for the largest prime factor, with \(P^+(1)=1\). We expose prime coordinates in increasing order. For \(q>p_0\), first suppose the distribution on previously chosen coordinates satisfies
\[
\Pr(N\equiv a\bmod m)\le C^{\omega(m)}/m\qquad (P^+(m)<q) \tag{4}
\]
for an absolute \(C\). The candidate coordinate at \(q\) has law \(\lambda_q\), either uniform on \(\mathbb Z_q^*\) or uniform on one of the two Legendre signs.

For a given prefix, let \(Z_q\) be the \(\lambda_q\)-mass of coordinates producing a hit of modulus \(q^s m\) with \(s\ge1,\ P^+(m)<q\). This is a measurable function since the excluded set is a countable union of cylinders. Each class has candidate mass at most \(3/q^s\) when the prefix matches. For two hits, the two prefix conditions are either inconsistent or give a single class modulo the least common multiple of their old parts. Expanding the square of the union bound and using (4) gives
\[
\mathbb E Z_q^2
\le 9\sum_{s,t\ge1}q^{-s-t}
\sum_{P^+(d)<q}\frac{C^{\omega(d)}}d T_{q^s}(d)T_{q^t}(d),
\qquad T_Q(d)=\sum_{m\mid d}K(Qm). \tag{5}
\]
In (5) we allowed all pairs of divisors of \(d\) after grouping by the least common multiple.

For \(Q=q^s\), (2) gives
\[
\sum_{\substack{d\le X\\ q\nmid d}} C^{2\omega(d)}T_Q(d)^4
\ll_{\epsilon,C} Q^\epsilon X L(X)^A. \tag{6}
\]
Indeed the summand is at most \(\tau(d)^B\sum_{m\mid d} K(Qm)^4\) for a fixed \(B\). Write \(d=mr\) and bound \(\tau(d)\) by \(\tau(m)\tau(r)\). For fixed \(r\), apply Cauchy–Schwarz to the \(m\)-sum with the eighth moment in (2), then sum \(\tau(r)^B/r\).

For \(q\) sufficiently large and \(D\ge1\), Rankin's bound gives
\[
\sum_{\substack{d\ge D\\P^+(d)<q}}\frac1d
\le D^{-1/\log q}\prod_{p<q}(1-p^{-1+1/\log q})^{-1}
\ll D^{-1/\log q}(\log q)^A. \tag{7}
\]
The product bound follows by taking logarithms, since \(p^{1/\log q}\le e\) and \(\sum_{p<q}1/p\ll\log\log q\). Cauchy–Schwarz on \(D\le d<2D\), followed by (6) and (7), bounds the sum of \(C^{\omega(d)}T_Q(d)^2/d\) on that smooth block by
\[
\ll_{\epsilon,C} Q^\epsilon L(D)^A D^{-1/(2\log q)}(\log q)^A.
\]
The sum over \(D=2^j\), \(j\ge0\), costs another fixed power of \(\log q\). Applying Cauchy–Schwarz to the mixed product in (5) and summing the geometric series now yields, for every \(\epsilon>0\),
\[
\mathbb E Z_q^2\ll_{\epsilon,C}q^{-2+\epsilon}. \tag{8}
\]

## Constructing a unit with prescribed signs

At each prime \(p\le p_0\) choose an independent uniform square unit. In particular at 2 use the class \(1\bmod 8\). There can be no hit supported on just these primes. Indeed a square unit modulo the displayed modulus cannot be a hit, by the square obstruction and the converse part of Elsholtz–Tao Proposition 1.9.

At \(q>p_0\), if \(Z_q\le q^{-1/4}\), sample from \(\lambda_q\) conditioned on avoiding the excluded set. Otherwise flag a failure and sample from the original \(\lambda_q\), continuing the process so that all probabilities remain defined. Conditional on any history, a single unit class modulo \(q^s\) has probability at most \(3q^{-s}/(1-q^{-1/4})\). The analogous upper bound \(8p^{-s}\) holds at the initial primes. Thus (4) follows by successive conditioning with \(C=8\) for every sufficiently large \(p_0\), independently of the choices of signs.

By (8) with \(\epsilon=1/4\) the probability of a failure at \(q\) is \(O(q^{-5/4})\). Choose \(p_0\) large enough that the sum of these bounds is at most \(1/4\). With probability at least \(3/4\) there is no failure at any prime. Every hit has a largest prime in its modulus and is excluded at that stage. Taking each \(\lambda_q\) uniform on the prescribed sign proves the first part.

## Lower bound for the measure

Now use unrestricted \(\lambda_q\) beyond \(p_0\). For the distribution of any prefix, the bound in (4) improves to \(C_0 W(m)/m\), where \(C_0\) is fixed and
\[
W(m)=\prod_{\substack{p\mid m\\p>p_0}}(1-1/p)^{-1}(1-p^{-1/4})^{-1}.
\]
This is the same successive conditioning estimate with the exact local bounds, absorbing the finitely many small primes into \(C_0\). Every fixed positive power of \(W\) has bounded average over integers. To see this, expand its product as \(\prod_{p\mid m}(1+b_p)\) with \(b_p\ge0,\ b_p=O_j(p^{-1/4})\) for the \(j\)th power. The average up to \(X\) is at most \(\prod_p(1+b_p/p)<\infty\).

A union bound over hits, now with the improved prefix estimate, gives
\[
\mathbb E\sum_{p_0<q\le y} Z_q
\ll \sum_{P^+(n)\le y}\frac{W(n)K(n)}n.
\]
For any \(\delta>0\),
\[
\sum_{n\le X} W(n) K(n)\ll_\delta X L(X)^{2+\delta}.
\]
Indeed for \(0<\theta<1/2\), write \(WK=K^{1-2\theta}(K^2)^\theta(W^{1/\theta})^\theta\), then use Hölder with (1), (2) and the bounded average above, choosing \(\theta\) sufficiently small. Also \(\sum_{n\le X}(W(n)K(n))^2\ll X L(X)^A\) by Cauchy–Schwarz and (2).

For \(n\le Y=\exp(B\log y\log\log y)\), partial summation therefore bounds the weighted harmonic sum by \(O_\delta(L(Y)^{3+\delta})\). For \(n>Y\), use Cauchy–Schwarz on dyadic blocks with (7) and the second moment of \(WK\). The tail is bounded by a constant times
\[
\sum_{j\ge0} (\log y)^A L(2^jY)^A (2^jY)^{-1/(2\log y)},
\]
which is \(O(1)\) for a sufficiently large fixed \(B\). This proves \(\mathbb E\sum_{p_0<q\le y}Z_q\ll_\eta(\log y)^{3+\eta}\), taking \(\delta<\eta\).

By Markov's inequality, with probability at least \(1/2\) there is no failure through \(y\) and the cumulative loss is at most four times this last expectation. On this event the density of the constructed law on the coordinates through \(y\), relative to their original product measure, is at most
\[
C_1\prod_{p_0<q\le y}(1-Z_q)^{-1}
\le C_1\exp\left(2\sum_{p_0<q\le y} Z_q\right),
\]
where \(C_1\) accounts only for the initial square conditions. The event lies in \(E_y\) up to null sets. Dividing its probability by the density bound proves the second part.

To impose one additional sign at \(q_*>p_0\), choose \(\lambda_{q_*}\) uniform on that sign after seeing the earlier coordinates. The upper bound in (4) and the failure estimates are unchanged. In the improved prefix bound, the candidate mass for a hit, and the final density bound, one may incur an additional factor of 2, independent of \(q_*\). Thus the same conclusion holds uniformly. For example, if a primitive quadratic character has conductor with largest prime factor \(q_*\le y\) above the initial cutoff, its local component there is the Legendre symbol. Its other local components are known by that stage, so one may force the entire character to equal \(-1\). For the finite-modulus statement take \(y\ge8\), so that the local component at 2 is visible as well.

## Sharper bound for a cutoff on the modulus

For the finite collection of all hits of modulus at most \(y\), the fraction of surviving units satisfies the stronger bound
\[
\Pr(\text{no hit of modulus at most }y)
\ \ge\ \exp(-C_2(\log y)^3)
\]
for an absolute \(C_2\) and all sufficiently large \(y\). The optional single adaptive sign condition above is still allowed.

Run the same process using only these hits. The second moment and failure bounds still hold because the upper bounds used all possible hits and apply to any prefix law satisfying (4). In the expected loss it now suffices to estimate \(\sum_{n\le y} W(n)K(n)/n\). We prove
\[
\sum_{n\le X}W(n)K(n)\ll X L(X)^2. \tag{9}
\]
Partial summation and the same change-of-measure argument then give the claimed bound.

Write \(W(n)=\sum_{D\mid n} b_D\), where \(b_D\) is supported on squarefree integers with all prime factors above \(p_0\), \(b_1=1\), and \(b_D=\prod_{p\mid D}(W(p)-1)\ll D^{-1/5}\). The last estimate follows from \(W(p)-1=O(p^{-1/4})\), absorbing a finite product over small primes into the implicit constant. For \(X/2<n\le X\), the terms \(D>X^{1/10}\) give a bounded total weight pointwise, since \(\sum_{D\mid n,\ D>X^{1/10}} b_D\ll X^{-1/50}\tau(n)\ll 1\). Their contribution follows from (1).

For squarefree odd \(D\le X^{1/10}\) we show
\[
\sum_{\substack{X/2<n\le X\\D\mid n}} K(n)
\ll \frac{X}{D} L(X)^2 \tau(D)^A L(D). \tag{10}
\]
Summing against \(b_D\) is legitimate since \(\sum_D b_D\tau(D)^A L(D)/D<\infty\). This will prove (9) by dyadic summation.

In all families except II.2 the modulus is 4 times a product of two or three variables. Assign each prime of \(D\) to one of those variables it divides, allowing overcounting. This costs at most \(3^{\omega(D)}\) assignments. In each assignment write the variables as \(D_i\) times new positive integer variables with \(\prod_i D_i=D\). In a dyadic box of the new variables with side scales \(U_i\), only boxes with \(\prod_i U_i\asymp X/D\) need to be counted. There are \(O(L(X)^{j-1})\) such boxes for \(j\) variables. For I.2 and II.3 the count of triples suffices.

* For I.1 write \(a=D_1 u,\ d=D_2 v\). In a box of side scales \(U,V\) sum \(\tau(4D_1^2D_2 u^2v+1)\) using Elsholtz–Tao Proposition 1.4. The coefficient \(4D_1^2D_2\le 4X^{1/5}\) is bounded by a fixed power of \(UV\asymp X/D\). This gives \(O(UV L(X)L(D))\) for the box.
* For I.4 and II.1 write \(a=D_1 u,\ b=D_2 v\). By symmetry take \(U\ge V\), so \(U\gg (X/D)^{1/2}\). For fixed \(v\), Elsholtz–Tao Corollary 7.4 gives
  \[
  \sum_{u\le 2U}\tau(D_1u+D_2v)
  \ll \tau(\gcd(D_1,D_2v))\, U L(U).
  \]
  Both coefficients are bounded by a fixed power of \(U\), as required. Sum over \(v\) using \(\tau(\gcd(D_1,D_2v))\le\tau(D)\).
* For I.3 write \(c=D_1 u,\ d=D_2 h,\ f=D_3 v\). Then \(\rho(d,D_3v)\le\tau(D_3)\rho(d,v)\), by the prime-power root counts. For all \(H,F\ge1\),
  \[
  \sum_{H\le h<2H}\ \sum_{v\le F}\rho(D_2 h,v)
  \ll HF L(D_2).
  \]
  To check this, repeat the Jacobi-symbol sum proving (1). For \(k\le H\) use \((-D_2h/k)=(D_2/k)(-h/k)\), so the same estimates after summation over \(h\) apply. For \(H<k\le D_2 H\) the harmonic sum is \(O(L(D_2))\), and above \(D_2 H\) the periodic partial sums \(O(D_2 h)\) give \(O(1)\) after partial summation. All ranges are truncated at \(F\). Summing also over \(u\) gives the claimed bound for the box.

Finally, in II.2 write \(n=4adk-1\) and split \(a,d,k\) into dyadic boxes of scales \(U,V,T\) with \(UVT\asymp X\). Relabel so that \(T\) is the largest scale, hence \(T\gg X^{1/3}\gg D\). For each pair in the two smaller ranges, the congruence that four times the product is \(1\bmod D\) gives either no possibility or one class modulo \(D\) for the remaining variable. There are \(O(T/D)\) choices. This proves (10) and completes the sharper estimate.

\clearpage

# The upper bound in the independent residue model

Let \(F_y\) denote avoidance of all seven families with displayed modulus at most \(y\). Put \(L=\log y\) and \(Q=L^{50}\). We prove that, for all large \(y\), even after fixing **any** unit coordinates at the primes up to \(Q\),
\[
 \Pr(F_y\mid\text{fixed coordinates})\le \exp(-c L^3)
\]
for an absolute \(c>0\). The remaining coordinates are independent uniform units. In fact only family II.2 is needed.

The use of composite moduli and the conditioning on small primes are inspired by [Trybushnyi, §§1–7](https://arxiv.org/abs/2611.14167v2). We work in a product space. This permits a short argument with pairs of events. In particular, this argument alone does not prove that paper's bound on exceptional integers.

## A family after conditioning

Write \(r\) for the fixed residues, used only modulo integers supported on primes at most \(Q\). Use parameters in the ranges
\[
 y^{.02}\le a,c\le y^{.04},\qquad
 y^{.50}\le d\le y^{.60},\qquad
 1\le h\le L,\quad h\text{ odd}.
\]
Require \((a,c)=1,\ (ac,h)=1,\ h\mid rc+a\). Keep a tuple if
\[
 m=(4acd-1)/h
\]
is integral, has every prime factor greater than \(Q\), and satisfies \(\tau(m)\le L^{10}\). The event for this tuple is \(m\mid Nc+a\). It has probability \(1/\varphi(m)\) and implies \(hm\mid Nc+a\), since \(h\) and \(m\) are coprime. Multiplication by \(4ad\) gives II.2 with \(f=hm\le y\). We have \(y^{.53}\le m\le y^{.69}\). For any divisor \(v\mid m\),
\[
 1/v\le1/\varphi(v)\le 2/v
\]
since at most \(O(L)\) primes occur and each exceeds \(Q\).

**Mass.** The sum \(\mu\) of these event probabilities is \(\gg L^3\). Work with full dyadic boxes \([A,2A)\times[C,2C)\times[D,2D)\) in the displayed ranges. For fixed \(h\), the number of eligible pairs \((a,c)\) is \(\gg AC\varphi(h)/h^2\), uniformly in \(r\). Indeed there are \(\varphi(h)\) unit pairs of residue classes. In each, Möbius inversion for the common divisor gives main term
\[
 \frac{AC}{h^2}\prod_{p\nmid h}(1-p^{-2})
\]
and error \(O((A+C)\log y/h+\min(A,C)+\max(A,C)/h^2)\), by summing the two interval counts with errors at most one up to twice the shorter side and bounding the tail of the main term. The error is uniformly of smaller order.

For each such pair the integrality condition chooses one class \(d=d_0+ht\), and \(m=m_0+4ac t\) is coprime to \(4ac\). Sieve out the primes up to \(Q\) not dividing \(4ac\), each excluding one class of \(t\). This leaves \(\gg D/(h\log Q)\) candidates. Here are details. Truncate inclusion–exclusion after an odd number \(J\) of terms in the subset size, with \(J\) the first odd integer above \(100\log\log Q\). For the main term the difference from the full product is bounded by
\[
 \sum_{j>J}\frac{(\sum_{p\le Q}1/p)^j}{j!}=o(1/\log Q)
\]
by Mertens' estimates and the factorial bound, whereas the product is \(\gg1/\log Q\). The sum of interval errors is \(O((J+1)Q^J)=y^{o(1)}\).

The sum of \(\tau(m)\) over the unsieved progression is \(O((D/h)L+y^{.35})\). Indeed count divisors up to \(\sqrt m\le y^{.35}\) and double, using at most one class of \(t\) modulo each divisor. Thus the divisor cutoff removes \(o(D/(h\log Q))\) candidates. Each surviving tuple has weight \(\gg h/(ACD)\). The mass per box is therefore
\[
 \gg\frac1{\log Q}\sum_{\substack{h\le L\\h\text{ odd}}}\frac{\varphi(h)}{h^2}\gg 1.
\]
The last sum has order \(\log L\) by expanding \(\varphi(h)/h=\sum_{k\mid h}\mu_{\rm Mob}(k)/k\) and summing over odd multiples. There are \(\gg L^3\) disjoint boxes.

## Dependence estimates

Join distinct events whenever their remaining moduli share a prime. This is a dependency graph since disjoint prime coordinates are independent. For a fixed event of modulus \(m\) we need two bounds.

1. The sum of the probabilities of **all** its neighbors is \(o(1)\), uniformly. For any \(p\mid m\), fix \(a',c',h'\) in the allowed ranges. The condition \(p\mid m'\) forces \(4a'c'd'\equiv1\pmod p\), hence at most one class. Summing \(1/d'\) over this class costs \(O(L/p+y^{-.50})\), by separating the first term and comparing the rest with a harmonic sum. Since \(1/\varphi(m')\ll h'/(a'c'd')\), summing over the other parameters and then over \(p\mid m\) gives \(O(L^6(Q^{-1}+y^{-.50}))\).

2. The sum of joint probabilities over unordered neighboring pairs is \(o(\mu)\). Order each pair by \(m\le m'\), breaking ties arbitrarily. Given the event at \(m\), put \(g=(m,m')>1\). For a compatible neighbor the conditional probability is
\[
 \frac{\varphi(m)}{\varphi(\operatorname{lcm}(m,m'))}
 =\frac{\varphi(g)}{\varphi(m')}\le 2g/m'.
\]
In particular \(g\mid ac'-a'c\). We bound the sum of conditional probabilities over later neighbors.

For distinct slopes \(a/c\ne a'/c'\), we have \(Q<g\le y^{.08}\). For fixed \(g\mid m\) and \(c'\), the determinant condition forces \(a'\) into one class modulo \(g\), since \((c,g)=1\). Thus
\[
 \sum_{a'}1/a'\ll L/g+y^{-.02}.
\]
For fixed \(a',c',h'\) with \(g\mid m'\), there is at most one possible class of \(d'\) modulo \(g\), so \(\sum_{d'}g/d'\ll L+g y^{-.50}\ll L\). Dropping the other restrictions, the contribution for this \(g\) is \(O(L^4(L/Q+y^{-.02}))\). Summing over at most \(L^{10}\) divisors still gives \(o(1)\).

For equal slopes, coprimality forces \(a'=a,c'=c\). If \(m'=m\), then \(h'm\equiv hm\equiv-1\pmod{4ac}\). As \(h,h'\le L<4ac\), this forces \(h'=h\) and then \(d'=d\), the same event. Otherwise \(m'>m\) and \(v=m'/g>1\) has all prime factors greater than \(Q\). For fixed \(g,h'\), the equation \(h'gv\equiv-1\pmod{4ac}\) gives at most one class of \(v\). Each \(v\) determines \(d'\). Summing \(2/v\) costs \(O(1/Q+L/(ac))\). Multiplication by at most \(L^{11}\) choices of \(g,h'\) still gives \(o(1)\). This proves the second bound upon weighting by the probability at \(m\) and summing.

## A short probability argument

For completeness write \(A_i\) for the events, \(p_i=\Pr(A_i)\), and \(B_S\) for avoidance of the indices in \(S\). Let \(\delta=\max_i\sum_{j\sim i}p_j=o(1)\). Uniformly for \(i\notin S\),
\[
 \Pr(A_i\mid B_S)\le 2p_i.
\]
Indeed, let \(T\) consist of the nonneighbors of \(i\) in \(S\). If \(T=S\) there is independence. Otherwise by induction on the size of the conditioning set, \(\Pr(B_S\mid B_T)\ge1-2\delta\), while \(\Pr(A_i\mid B_T)=p_i\). This also justifies positivity of the conditioning probabilities by induction, since all \(2p_i<1\).

In the other direction,
\[
 \Pr(A_i\mid B_S)\ge p_i-\sum_{j\in S\setminus T}\Pr(A_i\cap A_j\mid B_T)
 \ge p_i-2\sum_{j\in S\setminus T}\Pr(A_i\cap A_j).
\]
For the second inequality remove the neighbors of \(j\) from \(T\). What remains is independent of the pair, and restoring the removed conditions costs a factor at most \((1-2\delta)^{-1}\) by the upper bound just proved. Multiplying successive avoidance probabilities and using \(1-u\le e^{-u}\) now bounds the probability of avoiding all events by \(\exp(-\mu+o(\mu))\), as required. \(\square\)

\clearpage

# Many distinct solutions for almost every prime

**Theorem.** Fix \(A>0\). There is a constant \(c_A>0\) such that, apart from \(O_A(X/(\log X)^A)\) primes in \((X,2X]\), every prime \(p\) in that interval has at least \(c_A(\log p)^3\) different unordered solutions of
\[
 4/p=1/x+1/y_1+1/z
\]
in positive integers, with exactly two denominators divisible by \(p\).

Here the exponent 3 agrees with the scale of the Type II mean in [Elsholtz and Tao, Theorem 1.1](https://arxiv.org/abs/1107.1010). The proof uses only small congruences and a moment calculation. It does not require estimates for primes in arithmetic progressions.

## The identity and parameters

We use the construction in the preceding upper bound, with a change of scales. Choose an even integer \(r>A+2\), put
\[
 y=X^{1/(4r)},\quad L=\log y,\quad Q=L^{100r^2},\quad \alpha=1/(100r).
\]
Take \(y^\alpha\le a,c\le y^{2\alpha}\), retaining the earlier ranges for \(d,h\), coprimality and divisor restrictions. Thus \(m=(4acd-1)/h\) is integral with no prime divisor at most \(Q\), \(\tau(m)\le L^{10}\), \(h\le L\) is odd, \((ac,h)=(a,c)=1\). For now do **not** impose \(h\mid nc+a\). Call this fixed family of tuples \(\mathcal T\). Each triple \(a,c,d\) determines at most one \(h\), the part of \(4acd-1\) supported on primes at most \(Q\). In particular \(|\mathcal T|\le y\) for large \(X\).

A hit at a prime \(p\in(X,2X]\) means \(hm\mid pc+a\). Put
\[
 b=(pc+a)/(4acd-1),\qquad
 (x,y_1,z)=(dab,\,pdac,\,pdbc).
\]
Then \(4abcd=pc+a+b\) gives the stated unit fractions. Here \(a,c,d<p\) and \(a<b<p\) for all large \(X\), since \(b>p/(4ad)\), \(4a^2d<p\), and \(4acd-1\ge3acd\). Thus \(p\nmid x\) and \(y_1<z\). The unordered denominators determine the tuple. Identify \(x\) by divisibility, order the other two, recover \(a/c=px/z\) in lowest terms, and recover \(d=y_1/(pac)\). Hence different hits give different solutions.

## Centering only the large-prime conditions

For integers \(n\), set
\[
 J_t=\mathbf{1}_{h\mid nc+a},\quad I_t=\mathbf{1}_{m\mid nc+a},\quad
 Z=\sum_{t\in\mathcal T}J_t I_t,\quad
 M=\sum_{t\in\mathcal T}J_t/m,\quad T=Z-M.
\]
For prime inputs in the interval,
\[
 M\gg_r L^3. \tag{P1}
\]
Indeed the preceding dyadic mass argument applies with \(1/m\) in place of \(1/\varphi(m)\). Only the coordinates modulo \(h\) need to be units. For clarity, the two short sides still grow as fixed powers of \(y\), there are \(\gg_r L^3\) boxes, \(\sqrt m\le y^{.35}\), the sieve error is \(y^{o(1)}\), and \(\log L/\log Q=1/(100r^2)\). These are all the scale comparisons needed there.

In the next calculation let the model input have independent uniform residues at prime powers, compatible under reduction. These are **all** residues, including zero. Equivalently, take a uniform integer modulo the least common multiple of all moduli used. Condition on every small-prime coordinate through \(Q\), and keep only labels with \(J_t=1\). The remaining \(I_t\) have probabilities \(p_t=1/m_t\). For any fixed small-prime coordinates, even nonunits, \(M\ll L^4\) by summing \(1/m\ll h/(acd)\) over the three harmonic ranges and \(h\le L\) (this crude sum gives \(O(L^5)\) without using integrality). More precisely, for fixed \(a,c,h\) the eligible \(d\) lie in one class modulo \(h\), so \(\sum_d h/d\ll L+h y^{-.50}\). This gives the claimed \(O(L^4)\).

## A uniform moment bound

We prove
\[
 \mathbb E(T^r\mid\text{small coordinates})\ll_r L^{2r}. \tag{P2}
\]
Join distinct retained labels when their \(m\)'s have gcd greater than one. For the resulting graph, the preceding pair estimates give
\[
 \sum_{i\sim j}\left(p_i p_j+\mathbb E I_i I_j\right)
 \ll_r M L^{16}/Q. \tag{P3}
\]
All expectations in this paragraph and the next are conditional. To verify the scale changes, the one-coordinate neighbor estimate is \(O(L^6/Q)\) up to power-saving terms. For different slopes the shared divisor is now at most \(y^{4\alpha}\) and the first term of the harmonic progression for \(a'\) is at most \(y^{-\alpha}\). Equal slopes have \(ac\ge y^{2\alpha}\). Each negative power of \(y\) here beats any fixed power of \(L\). The ordered conditional contribution is now exactly \(g/m'\) for a compatible label. The estimates did not use the condition on the small coordinates except in the mass lower bound.

Here is the additional bound needed when several labels occur. Condition on hits \(I_i=1\) from at most \(r\) old labels with compatible congruences. Let \(D\) be the least common multiple of their rough moduli, taking \(D=1\) for the empty set. Then
\[
 \sum_t \Pr(I_t=1\mid\text{old hits, small coordinates})
 \ll_r L^{10r+5}. \tag{P4}
\]
For a new compatible label set \(g=(m,D)\). The conditional probability is \(g/m\), and \(g\mid D\) gives at most \(L^{10r}\) choices. If the new slope differs from every old slope, \(g\) divides the product of the absolute cross determinants with the old labels. Indeed each individual shared gcd divides the corresponding determinant, and their least common multiple is \(g\). Thus \(g\le y^{4\alpha r}=y^{.04}\). For fixed \(a,c,h,g\), the condition \(g\mid m\) restricts \(d\) to at most one class modulo \(g\), so \(\sum_d g/d\ll L+g y^{-.50}\ll L\). Summing the bound \(g/m\ll gh/(acd)\) over the other parameters costs \(O(L^5)\) per \(g\). If the slope matches an old slope, there are at most \(r\) possibilities for \((a,c)\). For fixed \(h,g\), the variable \(v=m/g\) satisfies \(hgv\equiv-1\pmod{4ac}\), and each \(v\) determines \(d\). Therefore \(\sum 1/v\ll1+L/(ac)\), allowing \(v=1\). Summing over \(h\le L\) proves (P4).

Expand \(T^r\) and group the positions by equality of their labels. There are boundedly many partitions for fixed \(r\). When the distinct labels have no edges, their indicators are independent. A label occurring just once makes the expectation zero. Otherwise at most \(r/2\) labels occur, and each absolute centered moment is at most \(2p_t\). These terms contribute \(O_r((1+M)^{r/2})\).

For every remaining pattern choose a pair of distinct adjacent labels, allowing a bounded overcount in an absolute bound. For every multiplicity \(j\ge1\), use \(|I_t-p_t|^j\le I_t+p_t\). Expand this product into choices of indicators and constants. For the first pair the sum of each such expectation is bounded by (P3). For each subsequent label, conditional on the indicators already selected being one, summing the indicator term costs at most (P4), while the constant term costs at most \(M\). Incompatible choices have zero weight. Equivalently one sums out the last label first, successively applying these uniform bounds. Thus the entire contribution with an edge is
\[
 \ll_r M L^{16} Q^{-1}(1+L^{10r+5})^{r-2}=o(1).
\]
This establishes (P2).

## Returning to integers

Average \(T^r\) over all integers in \((X,2X]\). Its expansion uses at most \(2^r|\mathcal T|^r\) terms with coefficients of absolute value at most one. Each is an intersection of congruences, hence either empty or a single class, with average differing from the independent residue model by \(O(1/X)\). The total difference is \(O_r(y^r/X)=o(1)\). Consequently at most \(O_r(X L^{-r})\) integers in the interval satisfy \(|T|\ge c L^3\) for any fixed \(c>0\), with the implied constant depending also on \(c\). Take \(c\) to be half the lower-bound constant in (P1). Every prime outside this exceptional set has \(Z\gg_r L^3\), which proves the theorem. \(\square\)

In particular, writing \(f(p)\) for the total number of ordered solutions, we obtain \(f(p)=(\log p)^{3+o(1)}\) on a set of relative density one among primes. For the upper half use [Elsholtz and Tao, Theorem 1.1](https://arxiv.org/abs/1107.1010), which gives \(\sum_{p\le X}f(p)\ll X\log^2X\log\log X\), followed by Markov's inequality with threshold \((\log X)^3(\log\log X)^2\) on dyadic intervals. The exceptional-set bound in the theorem above concerns the **lower** half alone.

\clearpage

# The corresponding lower bound for Type I

**Theorem.** For every fixed \(A>0\) there is a constant \(c_A>0\) such that, apart from \(O_A(X/(\log X)^A)\) primes in \((X,2X]\), every prime \(p\) in that interval has at least \(c_A(\log p)^3\) different unordered solutions of \(4/p=1/x+1/y_1+1/z\) with exactly **one** denominator divisible by \(p\).

We use family I.2 of [Elsholtz and Tao, Proposition 1.9 and §10](https://arxiv.org/abs/1107.1010) and the moment argument in the Type II section. The new points are the simultaneous treatment of three factors of the modulus and the control of coincidences between their residues.

## Labels and solutions

Choose an even integer \(r>A+2\), and take
\[
 y=X^{1/(4r)},\qquad L=\log y,\qquad Q=L^{500r^2}.
\]
Use pairwise coprime odd integers \(a,c,f\) in the ranges
\[
 y^{.02}\le a,c\le y^{.04},\qquad y^{.50}\le f\le y^{.60}.
\]
Write \(a=h_a u,\ c=h_c v,\ f=h_f w\), where the \(h_i\) contain the full powers of all primes at most \(Q\) in the respective numbers. Keep only labels with \(h_i\le L\) and with \(\tau(u),\tau(v),\tau(w)\le L^{10}\). Thus \(u,v,w\) are all greater than 1 with no prime factors at most \(Q\). A hit means
\[
 4ac\mid n+f,\qquad f\mid na+c.
\]
At a prime \(p\in(X,2X]\) put
\[
 b=(pa+c)/f,\qquad d=(p+f)/(4ac),\qquad
 (x,y_1,z)=(pabd,\,acd,\,bcd).
\]
Then \(4abcd=pa+pb+c\), proving the required identity. Here \(b>a\) since \(f<p\), and \(b<p\) since \(p(f-a)>c\). Also \(a,c,d<p\), so only \(x\) is divisible by \(p\). Identify \(y_1<z\) among the other two. The identities \(f=4y_1-p\) and \(a/c=x/(pz)\) recover the label since \((a,c)=1\).

For each label let \(m=uvw\), and put
\[
 J=\mathbf{1}_{\,4h_a h_c\mid n+f,\ h_f\mid na+c},
 \qquad
 I=\mathbf{1}_{\,uv\mid n+f,\ w\mid na+c}.
\]
As in the Type II section, define \(Z=\sum JI,\ M=\sum J/m,\ T=Z-M\) over these labels. In the uniform model on all residues, condition on the coordinates at the primes through \(Q\) and retain the labels with \(J=1\). Each \(I\) then specifies one unit class modulo \(m\) and has probability \(1/m\). The unit property follows from the pairwise coprimality of \(a,c,f\).

## Mass

Uniformly over all choices of small coordinates we have \(M\ll L^3(\log L)^3\ll L^4\). When they are units, in particular when the input is a prime in our interval, \(M\gg_r L^3\).

To verify both bounds, split \(a,c,f\) into dyadic boxes of side scales \(B,C,F\). For fixed pairwise coprime odd \(h_i\le L\) put \(U=B/h_a,\ V=C/h_c,\ W=F/h_f\). Take \(u\) at scale \(U\). The variable \(v\) lies at scale \(V\) in one specified class modulo \(h_f\) by \(h_f\mid nh_a u+h_c v\). The variable \(w\) lies at scale \(W\) in one specified class modulo \(4h_a h_c\) by the other small condition. Ignoring the large-prime restrictions gives \(O(UV W/(h_a h_c h_f))\) choices, each of weight \(O(1/(UVW))\). Summing proves the upper bound.

For the lower bound take full boxes and unit small coordinates. Choose \(u,v,w\) in this order. Each required class is a unit class since \(u\) has no prime factor at most \(Q\). In a range \([H,2H)\) with progression modulus \(k\) equal to \(1,h_f\) or \(4h_a h_c\), there are \(\gg H/(k\log Q)\) choices after sieving out primes up to \(Q\). This follows by the truncated inclusion–exclusion estimate in the upper bound section. Primes dividing \(k\) exclude nothing, and the error \(y^{o(1)}\) is negligible since \(H\ge y^{.02}/L\) and \(k\le4L^2\).

The restriction \(\tau\le L^{10}\) removes at most \(O(((H/k)L+\sqrt H)/L^{10})\) choices by summing over divisors at most \(\sqrt{2H}\) and doubling. Any such divisor that occurs is coprime to \(k\). Excluding common prime factors with previously chosen rough variables removes \(O((H/k)L/Q+L)\) choices since there are \(O(L)\) previous prime factors, all greater than \(Q\). Both losses are negligible.

Hence the mass per full box is
\[
 \gg \frac{1}{(\log Q)^3}
 \sum_{\substack{h_a,h_c,h_f\le L\ {\rm odd}\\
                  {\rm pairwise\ coprime}}}\frac1{h_a h_c h_f}\gg_r 1 .
\]
Indeed, draw three independent odd integers up to \(L\) with weights proportional to \(1/h\). Each has probability at most \(1/\ell\) of divisibility by an odd prime \(\ell\), so the probability of any common prime between a pair is at most \(3\sum_{j\ge3,\ j\ {\rm odd}}j^{-2}<1\). There are \(\gg L^3\) full boxes.

## Pair estimates

Join distinct retained labels if their rough moduli share a prime. We prove, conditionally on the small coordinates, with \(p_i=1/m_i\),
\[
 \sum_{i\sim j}(p_i p_j+\mathbb E I_i I_j)\ll M L^{96}/Q. \tag{1}
\]
Order each pair by \(m\le m'\). Fix the first label, whose hit imposes \(n\equiv n_0\bmod m\) with \(n_0\) a unit. For \(s=u,v,w\), set \(g_s=(m,s')\) and write \(s'=g_s s_1\). Put \(g=g_u g_v g_w=(m,m')>1\). There are at most \(\tau(m)^3\le L^{90}\) choices of the \(g_s\) and \(L^3\) choices of the primed small parts.

For the product \(p_i p_j\), sum the second probability \(1/(g u_1v_1w_1)\) over the remaining variables. The three harmonic sums cost \(O(L^3)\), and \(g>Q\). For the joint probability, conditional on the first hit, an incompatible second label contributes zero. A compatible one contributes \(g/m'=1/(u_1v_1w_1)\). The following cases save the factor \(1/Q\).

* If \(g_u g_v>1\) and \(w_1>1\), then \(h'_f g_w w_1\equiv-n_0\bmod g_u g_v\). The coefficient is invertible, so \(w_1\) runs through one class of modulus greater than \(Q\). Since \(w_1>Q\), its harmonic sum is \(O(L/Q)\).
* If \(g_w>1\) and either \(u_1>1\) or \(v_1>1\), use \(n_0 h'_a g_u u_1+h'_c g_v v_1\equiv0\bmod g_w\). Both coefficients are units. Sum over the variable greater than 1 in one progression, again at cost \(O(L/Q)\).
* Otherwise \(g_u g_v>1\) forces \(w_1=1\), hence \(g_w=w'>1\), forcing \(u_1=v_1=1\). If \(g_u g_v=1\), then \(g_w>1\) and \(u_1=u'>1\), already in the second case. Thus the only remaining possibility is \(m'\mid m\), so \(m'=m\).

In this last possibility \((w,w')\ge m/(uv u'v')\ge y^{.54-.16}/L^3\). Compatibility implies that \((w,w')\) divides \(ac'-a'c\), of absolute value at most \(y^{.08}\). Thus the reduced slopes coincide, so \(a=a'\) and \(c=c'\). Now \(w=w'\) and \(uv\mid f-f'=(h_f-h'_f)w\). Since \((uv,w)=1\) and \(uv>L\), the small parts agree. This is the same label, excluded from the pair sum. These bounds prove (1).

## Higher moments

Given any at most \(r\) compatible older hits, let \(D\) be the least common multiple of their rough moduli. The sum over new labels of their conditional hit probabilities is \(O_r(L^{90r+6})\). Indeed repeat the factorization above using \(g_s=(D,s')\). There are at most \(\tau(D)^3\le L^{90r}\) choices, \(L^3\) choices of small parts and three harmonic sums, now allowing the residual variables to equal 1.

Apply the centered moment expansion from the Type II section. Terms without adjacent distinct labels contribute \(O_r((1+M)^{r/2})\). For terms with an edge, sum the first adjacent pair using (1) and each additional label using the preceding conditional bound. Their total is
\[
 \ll_r M L^{96} Q^{-1}(1+L^{90r+6})^{r-2}=o(1).
\]
Consequently \(\mathbb E(T^r\mid\text{small coordinates})\ll_r L^{2r}\). There are at most \(y\) labels. Each term of the expanded moment is a constant times an intersection of residue conditions, so replacing the model by the integers in \((X,2X]\) costs \(O_r(y^r/X)=o(1)\). Markov's inequality at half the lower bound for \(M\) gives \(O_r(X L^{-r})\) exceptional integers. For primes outside this set, \(Z\gg_r L^3\), as required. \(\square\)

\clearpage

# Transferring congruence avoidance to primes

This lemma applies once bounds have been established in a product of unit residue spaces. It also indicates precisely what additional hypothesis is needed in the presence of an exceptional real zero.

## Statement

For each sufficiently large \(y\), put \(L=\log y\), \(h_q=q^{\lfloor L/\log q\rfloor}\) for primes \(q\le y\), and \(H=\prod_{q\le y}h_q\). Let \(F\) be the indicator of avoiding a collection of forbidden residue classes of moduli at most \(y\). Let \(U\) be uniform on \((\mathbb Z/H\mathbb Z)^\times\), equivalently independent and uniform in each unit group modulo \(h_q\).

Fix constants \(0<b\le B\) and put \(Q=\exp(\sqrt{\log X})\). There exists \(\kappa>0\) depending only on \(B\) such that the following holds when \(X,y\) are sufficiently large and \(L\le\kappa(\log X)^{1/10}\). Assume
\[
\exp(-B L^3)\le\mathbb P(F(U)=1)\le\exp(-b L^3).
\]
If the Landau–Page exceptional primitive real character \(\chi\) at level \(Q\) defined below exists and has conductor \(r\mid H\), assume also
\[
\mathbb P(F(U)=1,\ \chi(U)=-1)\ge\exp(-B L^3).
\]
Then
\[
\frac X{\log X}\exp(-B L^3)
\ \ll\ \#\{X<p<2X:\ p\text{ prime},\ F(p)=1\}
\ \ll\ \frac X{\log X}\exp(-b L^3).
\]
The upper counting bound uses only the upper probability bound and needs no sign assumption. The lower counting bound uses the lower probability bounds alone.

The sign hypothesis is needed here only for a possible exceptional character. If such characters occur at arbitrarily large levels, their conductors tend to infinity, since every fixed real primitive Dirichlet \(L\)-function is nonzero at 1.

## Uniform estimates for primes

The classical zero-free region and Landau–Page theorem give an absolute \(c>0\) such that all primitive Dirichlet \(L\)-functions of conductor at most \(Q\) are zero-free in
\[
\Re s>1-c/\log Q,\qquad |\Im s|\le Q,
\]
apart from at most one simple real zero \(\beta\) of one nonprincipal real primitive character \(\chi\) of conductor \(r\le Q\). Choose a nonnegative smooth function \(w\) compactly supported in \((1/2,3)\) with integral one and let \(\widehat w\) denote its Mellin transform. In the exceptional case set \(\theta=X^{\beta-1}\widehat w(\beta)\), so \(0<\theta\le1\). Otherwise omit all exceptional terms below. Uniformly for \(m\le Q\) and \((u,m)=1\) one has, for some absolute \(c_1>0\),
\[
\sum_{p\equiv u\ (m)} (\log p)w(p/X)
=\frac{X}{\varphi(m)}\left(1-\mathbf{1}_{r\mid m}\theta\chi(u)+O_w(Q^{-c_1})\right).
\tag{1}
\]
The error is measured against \(X/\varphi(m)\), even where the exceptional term almost cancels the main term.

Here are details of the estimate. The classical Montgomery zero-density theorem gives, for \(1/2\le\sigma\le1\),
\[
\sum_{d\le Q}\sum_{\xi\bmod d}^{*}N(\sigma,Q,\xi)
\ll (Q^3)^{3(1-\sigma)/(2-\sigma)}(\log Q)^{O(1)},
\]
where the star denotes primitive characters and \(N\) counts nontrivial zeros of real part at least \(\sigma\) and absolute imaginary part at most \(Q\). Any bound \(Q^{C(1-\sigma)}(\log Q)^C\) with fixed \(C\) suffices. For fixed \(m\), each inducing primitive character occurs at most once among characters modulo \(m\). The smoothed explicit formula for a primitive character has main term \(X\) for the principal character, zero otherwise, and zero terms \(-X^\rho\widehat w(\rho)\) for nontrivial zeros. The remaining terms are \(O_w(\log(2QX))\) per character, by moving the contour to \(\Re s=-1/2\) and applying the functional equation. Passing to an induced character costs \(O(\log(2m)\log X)\) per character for the missing prime powers.

The Mellin transform is \(O_{A,w}((1+|\Im s|)^{-A})\) uniformly on the critical strip. By the ordinary zero count \(O((T+1)\log(Q(T+2)))\) up to height \(T\) per character, the normalized sum of absolute zero terms at heights beyond \(Q\) is \(O_w(Q^{-2})\) after summing over all characters modulo \(m\), taking \(A=6\) and dividing by \(X\). Those at heights up to \(Q\) with real parts below \(1/2\) contribute \(O_w(Q^2\log Q/\sqrt X)\). Separate the possible exceptional zero and group the rest by
\[
\frac{c+j}{\log Q}\le 1-\Re\rho < \frac{c+j+1}{\log Q},
\qquad j=0,1,\ldots.
\]
Since \(\log X=(\log Q)^2\), the density estimate, using \(\sigma=1/2\) in the last group if necessary, bounds the remaining normalized sum by
\[
\ll_w (\log Q)^{O(1)}\sum_{j\ge0}\exp(C(c+j+1)) Q^{-c-j}\ll_w Q^{-c/2}.
\]
Character orthogonality now gives (1) for the von Mangoldt weight. Removing proper prime powers costs \(O(\sqrt X\log^2 X)\), negligible even relative to \(X/\varphi(m)\).

## The comparison distribution

Define a probability law \(V\) on units modulo \(H\) by its density relative to \(U\),
\[
1-\mathbf{1}_{r\mid H}\theta\chi(u).
\]
The exceptional term is omitted if the character does not exist. This density is nonnegative, at most 2 and has mean 1. For any \(m\mid H\), the marginal density modulo \(m\) is \(1-\mathbf{1}_{r\mid m}\theta\chi(u)\). Indeed, a character averages to zero over every fiber if it is nontrivial on the kernel of the projection to units modulo \(m\). Primitivity says it factors through that projection precisely when \(r\mid m\). By the two hypotheses we have
\[
\exp(-B L^3)\le\mathbb E F(V)\le 2\exp(-b L^3),
\]
since the density is at least one on the negative sign when \(r\mid H\).

Draw a prime \(p\) with probability proportional to \((\log p)w(p/X)\). Choose a sufficiently large constant \(K=K(B)\) and set \(k=\lceil K L^4\rceil\). The joint law of any at most \(k\) coordinates \(p\bmod h_q\) differs from the corresponding marginal of \(V\) in total variation by \(O_w(Q^{-c_1})\). Indeed, their modulus is at most \(y^k\le Q\) for sufficiently small \(\kappa\), as \(L^5\le\kappa^5\log Q\). All primes sampled exceed \(y\), and (1) divided by its case \(m=1\) gives absolute error \(O_w(Q^{-c_1}/\varphi(m))\) per atom.

## A Boolean encoding of small width

For each prime \(q\) use \(t_q=\lceil4\log_2 q\rceil\) bits per base-\(q\) digit, through level \(e_q=\lfloor L/\log q\rfloor\). The decoding of a unit modulo \(q^j\) uses only the first \(jt_q\) bits of that prime's string. Start with the empty prefix for the unique residue modulo 1. At each step, for every residue modulo \(q^{j-1}\), collect **all** strings extending one of its prefixes by \(t_q\) bits. Partition this set as evenly as possible among the unit lifts of that residue modulo \(q^j\). The number of lifts is \(q-1\) at \(j=1\) and \(q\) thereafter.

Write \(N_j(a)\) for the number of length-\(jt_q\) prefixes decoding to \(a\bmod q^j\). Then
\[
\left|\frac{\varphi(q^j)N_j(a)}{2^{jt_q}}-1\right|
\le \sum_{i=1}^j q^{-3i}\le\frac1{q^3-1}.
\]
Indeed the normalized count before rounding is exactly the preceding level's normalized count. Rounding changes it by at most \(\varphi(q^j)2^{-jt_q}\le q^{-3j}\). In particular every unit residue appears. Lift a given vector of residues to bits by choosing independently a uniform full string for each specified residue modulo \(h_q\). Relative to fair bits, the density of the lift of \(U\) is bounded by
\[
C_0=\prod_{q\ {\rm prime}}\left(1-\frac1{q^3-1}\right)^{-1}<\infty.
\]
Consequently the lift of \(V\) has density at most \(2C_0\). The lifts of the sampled prime and of \(V\) have total variation difference \(O_w(Q^{-c_1})\) on any at most \(k\) strings, since this randomization cannot increase total variation.

A class modulo \(m=\prod_{q\mid m}q^{j_q}\le y\) is decided by at most
\[
\sum_{q\mid m}j_q t_q\le5\log_2 m
\]
bits. Enumerating the assignments to these bits gives at most \(m^5\) conjunctions, each fixing at most \(5\log_2 y\) bits. There are at most \(y^2\) distinct forbidden classes. Thus the decoded avoidance indicator has the form
\[
F=\prod_{i=1}^s(1-C_i),
\]
where \(s\le y^7\) and each \(C_i\) is the indicator of a conjunction of at most \(W=\lceil5\log_2 y\rceil\) literals. This is a conjunctive normal form (CNF) of width at most \(W\). The number \(n\) of bits in all strings is \(O(yL)\).

## Width-sensitive sandwich polynomials

The usual Bazzi–Razborov bound of \(O(\log^2(s/\eta))\) on the degree needed for error \(\eta\) would suffice for a smaller range of \(y\). Here a width-sensitive argument gives degree \(O(W\log((2+s)/\eta))\). We give the derivation to specify the dependence on \(\eta\).

**Fourier tail.** For any width-\(W\) CNF \(G\) on independent fair bits, its Walsh coefficients satisfy
\[
\sum_{|S|>d}\widehat G(S)^2\le C\exp(-c_2d/W) \tag{2}
\]
for absolute positive constants \(C,c_2\). This is the usual switching-lemma argument of Linial, Mansour and Nisan. For clarity, leave each bit free independently with probability \(\lambda=1/(4C_H W)\), fixing all others independently and fairly. By Håstad's switching lemma, the probability that the restricted formula requires decision-tree depth at least \(j\) is at most \((C_H\lambda W)^j\), with \(C_H\ge 1\) the absolute constant in that lemma. A tree of depth less than \(j\) has polynomial degree less than \(j\), by summing the indicators of its accepting paths. Hence the expected squared Fourier mass at levels at least \(j\) after restriction is at most \(4^{-j}\), using Parseval on the bad restrictions. On the other hand it is exactly
\[
\sum_{S}\widehat G(S)^2\Pr(\operatorname{Bin}(|S|,\lambda)\ge j).
\]
Indeed, conditional on the set of free bits, cross terms between distinct original Walsh characters restricting to the same character average to zero over the fixed bits. Taking \(j=\lfloor\lambda d/2\rfloor\) gives (2), by the binomial lower-tail bound when \(\lambda d\) is large and by increasing \(C\) otherwise.

**Sandwich.** Take \(\eta=\exp(-(B+1)L^3)\) and assume \(s\ge1\), since constant formulas are immediate. Set \(F_i=\prod_{j<i}(1-C_j)\), so
\[
1-F=\sum_{i=1}^s C_i F_i.
\]
Using (2), truncate each \(F_i\)'s Fourier expansion to a polynomial \(p_i\) of degree \(d=O(W\log((2+s)/\eta))\) with \(\mathbb E_{\rm fair}(F_i-p_i)^2\le\eta/s^3\). Define
\[
R=1-\sum_{i=1}^s C_i p_i.
\]
Cauchy–Schwarz gives \(\mathbb E_{\rm fair}(R-F)^2\le s\sum_i\mathbb E_{\rm fair}(F_i-p_i)^2\le\eta/s\). Moreover \(R=1\) wherever \(F=1\). Therefore
\[
P_-:=R^2\left(1-\sum_i C_i\right)\le F\le R^2=:P_+.
\]
On \(F=1\) both inequalities are equalities. On \(F=0\) both absolute errors are at most \(sR^2\), so each polynomial has expected absolute error at most \(\eta\) under fair bits. After multilinearization on the Boolean cube, both degrees are at most \(2d+3W=O_B(L^4)\le k\), on choosing \(K\) large enough.

## Completing the transfer

For either \(P=P_\pm\), the expected absolute error under the lift of \(V\) is at most \(2C_0\eta\). Also \(\mathbb E_{\rm fair}|P|\le1+\eta\), so each Walsh–Fourier coefficient of \(P\) has absolute value at most 2. Their sum of absolute values is at most
\[
2(1+n)^k\le\exp(C_B L^5)
\]
for a constant \(C_B\) depending only on \(B\). Every character in the expansion involves at most \(k\) strings, so the difference in expectations of \(P\) under the two lifts is
\[
\ll_w \exp(C_B L^5)Q^{-c_1}=o(\eta)
\]
on choosing \(\kappa\) so small that \(C_B\kappa^5<c_1/2\). Applying the two inequalities pointwise to the lifted prime distribution gives
\[
|\mathbb E F(p)-\mathbb E F(V)|\le 2C_0\eta+o(\eta).
\]
The normalization for the weighted prime distribution is \(X(1+O_w(Q^{-c_1}))\) by (1) with \(m=1\). For the lower bound choose a fixed \(w\) supported in \((1,2)\), so every sampled prime is in the interval and carries weight \(O_w(\log X)\). For the upper bound choose a fixed \(w\) bounded below by a positive constant on \([1,2]\), so each prime in the interval carries weight \(\gg_w\log X\). This proves the two counting bounds.

## References

* For the classical zero-free region, Landau–Page theorem, explicit formula and zero-density estimates, see H. L. Montgomery, *Topics in Multiplicative Number Theory*, Lecture Notes in Mathematics 227 (1971), and H. Davenport, *Multiplicative Number Theory*, 3rd ed., revised by H. L. Montgomery (2000).
* For the switching lemma and Fourier concentration, see J. Håstad, *Computational Limitations of Small-Depth Circuits* (MIT Press, 1987), and N. Linial, Y. Mansour and N. Nisan, “Constant depth circuits, Fourier transform, and learnability,” *Journal of the ACM* 40 (1993), 607–620.
* L. M. J. Bazzi, [“Polylogarithmic independence can fool DNF formulas”](https://doi.org/10.1137/070691954), *SIAM Journal on Computing* 38 (2009), 2220–2272. A. A. Razborov, [“A simple proof of Bazzi’s theorem”](https://doi.org/10.1145/1490270.1490273), *ACM Transactions on Computation Theory* 1 (2009), article 3, 1–5. See also [Servedio and Tan, Theorem 3](https://arxiv.org/abs/1704.04855) for the quantitative CNF statement and [Diakonikolas et al., Lemma 3.4](https://arxiv.org/abs/0902.3757) for the sandwich formulation.

## Application to the seven families

Take the forbidden classes to be precisely the hits with displayed modulus at most \(y\). The upper estimate in the independent model follows by averaging the conditional upper bound. The sharper estimate at the end of the lower-bound argument gives the lower estimate, including on one adaptively chosen sign. If an exceptional conductor divides \(H\), its largest prime eventually exceeds \(p_0\). Indeed a primitive real conductor divides 8 times an odd squarefree number, and only finitely many such conductors have all prime factors at most \(p_0\). The component of the character at the largest prime is its Legendre symbol. Choose that sign to make the product of the local signs equal to \(-1\). This checks both lower hypotheses and proves conclusion B.

The limitation is quantitative. The comparison of prime residues only controls a bounded number of coordinates at once. It gives an error small enough for the proved range of \(y\), but extending it to \(y=4X\) would require an entirely different estimate. In particular one cannot substitute \(4X\) into the upper bound to force an empty exceptional set.