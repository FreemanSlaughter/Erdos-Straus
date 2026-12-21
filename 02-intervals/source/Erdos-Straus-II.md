# Results and scope

The Erdős–Straus conjecture asks whether
\[
 \frac4n=\frac1x+\frac1y+\frac1z,\qquad x,y,z\in\mathbb Z_{>0},
\]
for every integer \(n\ge2\). A solution for a prime divisor of \(n\) scales to one for \(n\). Clearing denominators shows that for prime input \(p\) some denominator is a multiple of \(p\). At least one is at most \(3p/4\), so there are two possibilities. In **Type I** exactly one denominator is divisible by \(p\). In **Type II** exactly two are.

**Status.** These are research arguments for partial results. The universal conjecture remains unresolved by this work. No claim of priority is made. The arguments have been checked within this investigation and have not been independently refereed or formally verified.

## The main conclusions

**A. Many solutions.** For each fixed \(A>0\), all but \(O_A(X/(\log X)^A)\) primes in \((X,2X]\) have at least \(c_A (\log p)^3\) distinct unordered solutions of each type, for some \(c_A>0\). In particular the total number of solutions has order \((\log p)^{3+o(1)}\) on a set of primes of relative density one, using the mean upper bound of Elsholtz and Tao. In addition, in **any interval of length** \(X\), all but
\[
 O\big(X\exp(-c(\log X)^{3/4})\big)
\]
positive integers \(n\) have at least \(c'(\log X)^{3/4}\) solutions in each of the two divisibility patterns, with no coprimality requirement on the other denominators. Section 4 gives a uniform generalization to \(K/n\) up to \(K=c_0(\log X)^3\).

**B. A limitation on small congruences.** For a prime \(p\), let \(D(p)\) be the smallest displayed modulus of any hit in the seven families in the next section, or infinity if there is no hit. This convention is essential. The bound concerns the moduli displayed in that table. For some absolute \(b,B,\kappa>0\), if \(X,y\) are sufficiently large and \(\log y\le\kappa(\log X)^{1/4}\), then
\[
 \frac X{\log X}\exp(-B(\log y)^3)
 \ll \#\{X<p<2X:\ p\text{ prime},\ D(p)>y\}
 \ll \frac X{\log X}\exp(-b(\log y)^3).
\]
For example, **no fixed power of** \(\log p\) **can bound** \(D(p)\) **for all primes**. The proof first gives both bounds for independent residues. To reach primes it combines a result on random restrictions of Boolean formulas with estimates for primes in progressions.

**C. Quadratic characters.** Outside a fixed finite set of small primes, one may prescribe any pattern of quadratic residue and nonresidue signs and still find a compatible system of local units avoiding every family. This system need not come from an ordinary integer. For any finite subset of the prescribed signs and any finite list of hits, arbitrarily large primes realize those signs while avoiding the listed hits.

**D. Tame solutions.** A prime \(p\equiv1\bmod24\) is wild if there is no solution with \(x\le y,z\) and \(y,z\mid px\). In any interval of length \(X\), the number of wild primes is \(O(X\exp(-c(\log X)^{2/3}))\). On a set of relative density one in this progression the number of unordered tame solutions is \((\log p)^{2+o(1)}\).

## Why the bounds leave room for exceptional primes

A lower bound for the number of solutions on most primes is compatible with a single counterexample. Section 3 makes the cost of increasing the moment order explicit. In B, the lower bound counts primes for which **larger moduli may work**. It gives no counterexample. The upper bound is still much larger than one throughout the proved range.

There is a concrete gap between the two scales. In fact the conjecture would follow if \(D(p)\le4p\) for every prime. Conversely any solution at \(p\) gives this bound. For Type I use the positive parameters of [Elsholtz and Tao, Proposition 2.2](https://arxiv.org/abs/1107.1010) with \(a\le b\). Then \(p=(4abd-1)c/(a+b)\ge3ad/2\) and \(f=4acd-p\mid4a^2d+1\), giving I.1. For Type II their Proposition 2.6 gives \(p=4abd-e\) with \(e\mid a+b\), hence \(p\ge2ab\). For odd \(p\) this makes \((p,4ab)=1\), hence \((e,4ab)=1\), giving II.1. The prime 2 has the solution \((1,2,2)\) and a hit in II.2 with \(f=3,a=d=1\). A direct derivation of the two parametrizations is also given in the companion note on finite verification.

## Literature checked

* [Elsholtz and Tao, 1107.1010v6](https://arxiv.org/abs/1107.1010v6) give the mean bounds, the two parametrizations and a classification of polynomially solvable primitive progressions. Their Theorem 1.8 gives a density-one lower exponent of \((\log 3)/2\) for prime inputs. Their Remark 1.2 describes a heuristic for the exponent 3.
* [Elsholtz and Planitzer, 1805.02945](https://arxiv.org/abs/1805.02945) give large lower bounds at infinitely many primes in each fixed reduced progression. Their quantifier is important when comparing this result with A.
* [Mihnea and Dumitru, 2509.00128](https://arxiv.org/abs/2509.00128) report verification through \(10^{18}\). [Bushko](https://github.com/tonal-architect/erdos-straus-1e19) reports a later Type II check for primes below \(10^{19}\), and a [separate project](https://github.com/Attitude-Adjuster/erdos-strauss) reports an all-types check just below \(2^{64}\). These are reported computations. We did not reproduce them.
* [Dahan, 2611.08717](https://arxiv.org/abs/2611.08717) and [Trybushnyi, 2611.14167v2](https://arxiv.org/abs/2611.14167v2) treat the exceptional set using composite moduli. The latter preprint reports an upper bound \(X\exp(-c(\log X)^{3/4})\) for inputs with **no** solution, together with Lean verification. We did not run its formalization. Our interval estimate concerns the number of solutions in each pattern. The proof uses a different approach to the same exceptional-set exponent.
* [Murakami, 2612.01937](https://hexagonmath.org/2612.01937), especially §§5, 8, 9 and Appendix A, establishes the order of the density of avoidance for II.2 in the product model, the relevant Fourier approximation bounds and an independent subfamily. His Theorem 8.3 assumes the generalized Riemann hypothesis for a relative prime asymptotic. We use his methods with [Thorner and Zaman, 2208.11123v4](https://arxiv.org/abs/2208.11123v4) to obtain two-sided exponential bounds without that assumption.
* Related work on finer local obstructions includes [Kastoris](https://doi.org/10.5281/zenodo.24733276) on prescribed nonsquares with the other coordinates fixed at 1. [Liu](https://doi.org/10.5281/zenodo.24885113) reports an interval bound for exceptional polynomial indices. These two references were checked at abstract level.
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

Section 2 supplies the list of congruences, conclusion C and a lower bound for avoidance. Section 3 proves the estimates for primes. It can be read independently of Section 2. Section 4 extends the argument to variable numerators and composite inputs. Sections 5 and 6 prove B and explain the remaining quantitative gap. Section 7 proves D and gives the analogue of B for tame solutions. Constants and auxiliary variables are local to each argument.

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

# A uniform lower tail for the number of solutions

Here we strengthen the results for typical primes and allow intervals far from the origin. Write \(f_i(p)\) for the number of **unordered** positive solutions of type \(i\), where \(i\) is I or II. All logarithms are natural.

**Theorem.** There are positive absolute constants \(c,C,L_0\) such that for every sufficiently large \(X\), every interval of length \(X\), and every
\[
 L_0\le L\le c\log X,\qquad y=e^L,
\]
the following holds. Write \(k\) for any even integer with \(2\le k\le \min\{cL^3,c\log X/L\}\). With at most
\[
 O\left(X\left(\frac{C k}{L^3}\right)^{k/2}+X^{1/2}\right) \tag{T}
\]
exceptions, each prime \(p\) in the interval has \(f_{\rm I}(p),f_{\rm II}(p)\ge cL^3\). The solutions counted arise from witnesses with displayed modulus at most \(y\). The assertion for an empty range of \(k\) is vacuous.

The idea is to give each test one large prime coordinate \(q\). Conditional on the remaining coordinates, the active tests at the same \(q\) are disjoint. This construction for Type II is due to [Murakami, §9, Theorem 9.1](https://hexagonmath.org/2612.01937). We adapt the construction to Type I and use **growing centered moments over ordinary intervals**. We give the estimates for both types to make the uniformity in the interval explicit.

## Two families with the same prime coordinate

Choose positive integers \(a,c,s\) and a prime \(q\) with
\[
 y^{.04}\le a,c<y^{.06},\qquad 1\le s\le y^{.01},\qquad
 y^{.60}\le q<y^{.70},\qquad (a,c)=(s,4ac)=1.
\]
A label \(t=(a,c,s,q)\) imposes the common condition \(qs\mid nc+a\). For Type II require \(qs\equiv-1\pmod{4ac}\), a restriction on the label. For Type I instead require \(qs\equiv-n\pmod{4ac}\), a condition on the input. The respective moduli are \(qs\) in II.2 and \(4acqs\) in I.2 after interchanging \(a,c\). Both are below \(y\) for large \(y\).

For any prime \(p>y\) at a hit put \(b=(pc+a)/(qs)\).

* In Type II put \(d=(qs+1)/(4ac)\). Then \(4abcd=pc+a+b\), giving denominators \(dab,pdac,pdbc\).
* In Type I put \(d=(p+qs)/(4ac)\). Then \(4abcd=pc+pb+a\), giving denominators \(pcbd,cad,bad\).

The ranges give \(a,c,d<p\) and \(\max(a,c)<b<p\) in both cases. Different labels give different unordered solutions within each type. In Type II identify the unique denominator \(x=dab\) prime to \(p\) and the larger multiple \(z=pdbc\). The reduced ratio \(px/z=a/c\) determines \(a,c\), and the other multiple gives \(d\). In Type I identify the multiple \(x=pcbd\) and the larger nonmultiple \(z=bad\). Now \(x/(pz)=c/a\), and the remaining denominator gives \(d\). In either case \(qs\) is recovered and has a unique prime factor in the indicated range.

## Conditional sums

For each type separately, let \(I_t(n)=\mathbf{1}_{q\mid nc+a}\). Put \(J_t(n)=\mathbf{1}_{s\mid nc+a}\) in Type II, and include also the condition \(4ac\mid n+qs\) in \(J_t\) in Type I. Set
\[
 Z=\sum_t J_t I_t,\qquad M=\sum_t J_t/q,\qquad
 T=Z-M=\sum_t J_t(I_t-1/q).
\]
Use an auxiliary model in which \(n\) is uniform among **all** residue classes modulo the least common multiple of all positive integers through \(\lfloor y\rfloor\). Condition on all prime coordinates other than the selected primes \(q\). Denote these fixed coordinates by \(z\). All \(J_t\) are now constants.

For each fixed \(q\) two compatible active labels must have \(ac'-a'c\equiv0\pmod q\), hence \(a=a',c=c'\) by size and coprimality. In either type, \(s\) is determined modulo \(4ac\) by \(q\) and the fixed coordinates. Since \(s<4ac\), it too is determined. Thus \(Z\) is a sum of conditionally independent Bernoulli variables, one per prime \(q\), of total mean \(M(z)\).

We need
\[
 M(z)\ll L^3\quad\text{for all }z,\qquad
 M(z)\gg L^3\quad\text{when all small coordinates are units}. \tag{M}
\]
It suffices to prove both estimates on units. If \(z\) is not a unit at a prime \(\ell\), no active label has \(\ell\mid s\) since \((s,a)=1\). In Type I no active label can have \(\ell\mid4ac\) either, since \(qs\) is invertible there. Changing each nonunit coordinate to 1 therefore preserves every previously active label. This proves the uniform upper estimate from the unit case.

## Verifying the mass

For each \(a,c,s\) with \(zc+a\equiv0\pmod s\) the selected \(q\)'s lie in a single reduced class modulo \(4ac\). Its representative is \(-1/s\) or \(-z/s\). This is the only difference between the two prime sums on unit coordinates. Define
\[
 E_m=\max_{(u,m)=1}\left|
 \sum_{\substack{y^{.60}\le q<y^{.70}\\q\ {\rm prime},\ q\equiv u\bmod m}}\frac1q
 -\frac{\log(7/6)}{\varphi(m)}\right|.
\]
The Bombieri–Vinogradov theorem in maximal form and partial summation give
\(\sum_{m\le4y^{.12}}E_m\ll_D L^{-D}\) for each fixed \(D>0\). Indeed \(4y^{.12}\) is below the square root of the lower endpoint by a fixed power of \(y\), and integrating the prime-count discrepancy against \(t^{-2}\) loses at most one logarithm. Trivially \(E_m\ll L/m\) in this range.

For fixed \(a,c\), let \(J(a,c)\) count compatible \(s\), including the coprimality conditions. Uniformly in \(z\),
\[
 \sum_{a,c}\frac{J(a,c)^2}{ac}\ll L^5 .
\]
For fixed \(s,s',c\) the variable \(a\) lies in one class modulo \([s,s']\), the least common multiple. Its harmonic sum is \(O(L/[s,s'])\) since \([s,s']\le y^{.02}\). Sum over \(c\) and use
\(\sum_{s,s'\le y^{.01}}1/[s,s']\ll L^3\) by extracting \((s,s')\). Twice applying Cauchy–Schwarz, as in Murakami's Theorem 9.1, bounds the total error by
\[
 \sum_{a,c}J(a,c)E_{4ac}
 \le \left(\sum_m E_m\right)^{1/4}
      \left(\sum_m\tau(m)^2 E_m\right)^{1/4}
      \left(\sum_{a,c} J(a,c)^2 E_{4ac}\right)^{1/2}
 =o(1).
\]
Here the \(m\) sums are restricted to the stated range, and the second and third sums are \(O(L^5)\) and \(O(L^6)\) by \(\tau^2\le\tau_4\) and the preceding bounds.

It remains to show \(\sum_{a,c}J(a,c)/\varphi(4ac)\asymp L^3\). One may use the compatible harmonic sum evaluated in the same theorem. Here is a direct order-of-magnitude argument. Work on full dyadic boxes \(a\asymp A,c\asymp C\) inside the two ranges, using enlarged boxes for the upper bound. For each odd \(s\le y^{.01}\) there are \(\varphi(s)\) pairs of unit classes satisfying the congruence. In each pair the number of coprime choices is
\[
 \frac{AC}{s^2}\prod_{\ell\nmid s}(1-\ell^{-2})
 +O\left(\frac{A+C}{s}L+\min(A,C)+\frac{\max(A,C)}{s^2}\right)
\]
where the product is over primes. This follows by Möbius inversion for \((a,c)\), counting multiples in each progression up to twice the shorter scale. The error is uniformly smaller than the main term. The lower bound per box follows from \(1/\varphi(4ac)\ge1/(4ac)\) and \(\sum_{s\le y^{.01},\,s\ {\rm odd}}\varphi(s)/s^2\gg L\).

For the upper bound, in any unit class \(u\bmod s\),
\[
 \sum_{\substack{a\asymp A\\a\equiv u\bmod s}}a/\varphi(a)
 \le \sum_{j\le2A}\frac{\mu_{\rm Mob}^2(j)}{\varphi(j)}
                 \left(\frac A{js}+1\right)\ll A/s .
\]
Only divisors \(j\) coprime to \(s\) occur before the inequality. Use the analogous bound for \(c\) and \(1/\varphi(4ac)\ll(a/\varphi(a))(c/\varphi(c))/(AC)\). The contribution is \(O(L)\) per box, and there are order \(L^2\) boxes. This proves (M).

## From the model to each interval

The centered sum satisfies, for even \(2\le k\le L^3\),
\[
 \mathbb E|T|^k\le (C_1 k L^3)^{k/2}
\]
with an absolute constant. Indeed the conditional moment generating function is at most \(\exp(M(e^t-1-t))\). For \(|t|\le1\) this is at most \(\exp(C_2 L^3t^2)\). Use \(t=\pm\sqrt{k/L^3}\) and \(u^k\le k! e^u\) for \(u\ge0\), then average over the fixed coordinates.

There are fewer than \(y\) labels for large \(y\), by the ranges alone. Each of the at most \((2y)^k\) summands in the expanded moment is a coefficient of absolute value at most one times an intersection of congruences. Each intersection is empty or one residue class. Its count on any interval of length \(X\) differs from its model probability times \(X\) by at most two. Take \(c\) sufficiently small that \((2y)^k\le X^{1/2}\). Thus the same moment bound times \(X\), plus \(O(X^{1/2})\), bounds the sum of \(|T|^k\) on the interval. At a prime \(p>y\) all small coordinates are units, so \(Z<cL^3\) implies \(|T|\gg L^3\). Division by this threshold to the \(k\)th power gives (T), absorbing the at most \(y\) smaller primes into the error. A union bound covers both types. \(\square\)

## Consequences

* Taking \(L=(\log X)^{1/4}\) and \(k\) an even integer close to a sufficiently small constant times \(L^3\) gives at least \(c'(\log X)^{3/4}\) solutions **of each type**, except for \(O(X\exp(-c'(\log X)^{3/4}))\) primes in any interval of length \(X\).
* Taking \(L=(\log X)^\alpha\) for fixed \(1/4<\alpha<1\) gives at least \(c'(\log X)^{3\alpha}\) solutions of each type except for \(O_\alpha(X\exp(-c_\alpha(\log X)^{1-\alpha}\log\log X))\) primes. Use \(k\) close to a small constant times \(\log X/L\).
* Taking any fixed sufficiently large even \(k\) and \(L=c\log X/(2k)\) gives at least \(c_k(\log X)^3\) solutions of each type outside \(O_k(X/(\log X)^{3k/2})\) exceptions. With the mean bound of Elsholtz and Tao this recovers the typical exponent 3. No assertion here makes \(k\) arbitrarily large with \(L\) fixed.

In particular, writing \(f(p)\) for the total number of ordered solutions, we obtain \(f(p)=(\log p)^{3+o(1)}\) on a set of relative density one among primes. For the upper half use [Elsholtz and Tao, Theorem 1.1](https://arxiv.org/abs/1107.1010), which gives \(\sum_{p\le X}f(p)\ll X\log^2X\log\log X\), followed by Markov's inequality with threshold \((\log X)^3(\log\log X)^2\) on dyadic intervals. The exceptional-set bound in the theorem above concerns the **lower** half alone.

\clearpage

# Variable numerators and composite inputs

## Uniform estimates

The same proof works for \(K/n\), uniformly for \(4\le K\le L^3\). Replace \(4ac\) by \(Kac\) and \(4abcd\) by \(Kabcd\) throughout the two tests and their reconstructions. The labels are auxiliary and no classification of polynomial solutions for \(K\) is needed. Keep \((s,Kac)=1\). Put \(\lambda=L^3/K\). We claim
\[
 M(z)\ll\lambda\quad\text{for all }z,\qquad
 M(z)\gg\lambda\quad\text{for unit coordinates}.
\]
The disjointness proof at \(q\) is unchanged, since \(q>K\) and \(Kac>s\). The same replacement of nonunit coordinates works. In the mean estimate the moduli are now at most \(L^3 y^{.12}\), so the Bombieri–Vinogradov error remains \(o(1)\), uniformly. The second moment estimate for \(J(a,c)\) only improves when extra \(s\)'s are excluded.

On the same boxes the bounds
\[
 \frac{1}{\varphi(K)ac}\le\frac1{\varphi(Kac)}
 \le\frac1{\varphi(K)\varphi(a)\varphi(c)}
\]
hold by the Euler product. The count of coprime pairs in the specified classes and the weighted upper bound per class hold for all \(s\) coprime to \(K\), including even \(s\) when allowed. The box contribution is therefore comparable to
\[
 \frac1{\varphi(K)}\sum_{\substack{s\le y^{.01}\\(s,K)=1}}\frac{\varphi(s)}{s^2}
 \asymp \frac{L}{K}.
\]
To see the last comparison, put \(Y=y^{.01}\) and \(A(Y)=\sum_{j\le Y,\,(j,K)=1}1/j\). By stripping the prime factors dividing \(K\) from all integers up to \(Y\), the full harmonic sum is at most \(A(Y)K/\varphi(K)\). Conversely Möbius inversion gives \(A(Y)=(\varphi(K)/K)\log Y+O(\tau(K)\log(2K))\), with error \(o((\varphi(K)/K)L)\) uniformly for \(K\le L^3\), by the elementary divisor bound and \(K/\varphi(K)\le\tau(K)\). Finally
\[
 \sum_{\substack{s\le Y\\(s,K)=1}}\frac{\varphi(s)}{s^2}
 \ge A(Y)-\sum_{\ell\ {\rm prime},\,\ell\nmid K}\frac{A(Y/\ell)}{\ell^2}
 \ge \left(1-\sum_{j\ge2}j^{-2}\right)A(Y).
\]
This proves the claimed uniform estimates.

Consequently for even \(2\le k\le\lambda\) the moment argument gives the following inequality on any interval \(I\) of length \(H\), for each type, with absolute constants \(C_1,C_2\):
\[
 \sum_{n\in I\cap\mathbb Z}|T(n)|^k
 \le H(C_1 k\lambda)^{k/2}+C_2(2y)^k . \tag{U}
\]
For integer \(n>1\) all of whose prime factors exceed \(y\), recovery of the labels still holds. In both types \(qs b=nc+a\) shows \((b,n)=1\). In Type II \(d<y\), and in Type I \(Kacd=n+qs\) gives \((d,n)=1\). The designated nonmultiples are therefore coprime to \(n\).

## All positive integer inputs in arbitrary intervals

The preceding independent-coordinate argument extends to all positive integers. The uniformity in \(K\) requires keeping track of the density of integers with no small prime factors.

**Theorem.** There are absolute positive constants \(c_0,c_1,c_2\) such that for every sufficiently large \(X\), every interval of length \(X\), and each integer
\[
4\le K\le c_0(\log X)^3,\qquad
R=\left(\frac{(\log X)^3}{K}\right)^{1/4},
\]
all but \(O(X e^{-c_1 R})\) positive integers \(n\) in the interval have at least \(c_2 R\) distinct unordered representations of \(K/n\) as a sum of three positive unit fractions **for each of two patterns**. In the first pattern exactly one denominator is a multiple of \(n\), and in the second exactly two are. We impose no coprimality condition on the other denominators. The exceptional set may depend on \(K\).

Write
\[
L=(K\log X)^{1/4},\quad y=e^L,\quad R=\lambda=L^3/K=(\log X)/L.
\]
Choose \(c_0\) sufficiently small that \(R\) exceeds a large absolute constant to be specified below. In particular \(L\le .01\log X\). Also \(K\le L^3\), so \(K<y\) for large \(X\). Write \(n=u v\), where \(u\) contains the full powers of the primes at most \(y\) in \(n\). First take \(u\le\sqrt X\), so for fixed \(u\) the remaining variable \(v\) lies in an interval of length \(H=X/u\ge\sqrt X\). Unless \(v=1\), it exceeds \(y\) and is coprime to every prime through \(y\).

For each pattern, use the preceding count \(Z(v)\) with numerator \(K\). The reconstruction at the end of the uniform estimate applies to these \(v>1\). Multiplying every denominator by \(u\) preserves distinctness and converts divisibility by \(v\) exactly to divisibility by \(n\).

### A weight for the rough input

A direct sum of the moment bounds over \(u\) would lose a factor of order \(L\). We remove it before summing. Let \(z_0=y^{.1}\), let \(\mu_{\rm Mob}\) be the Möbius function, and put
\[
G_{z_0}=\sum_{j\le z_0}\frac{\mu_{\rm Mob}^2(j)}{\varphi(j)},\qquad
r_j=\frac{\mu_{\rm Mob}(j)}{\varphi(j)G_{z_0}},\qquad
\xi_d=d\sum_{\substack{j\le z_0\\d\mid j}}\mu_{\rm Mob}(j/d)r_j\quad(d\le z_0).
\]
We have \(G_{z_0}\gg\log z_0\), since it dominates the harmonic sum over squarefree integers. For example, every positive integer has a unique decomposition as a square times a squarefree integer, so that sum is at least \(\sum_{j\le z_0}1/j\) divided by \(\sum_{j\ge1}1/j^2\). Also \(\xi_1=1\), \(|\xi_d|\le d\), and Möbius inversion gives \(\sum_{d\le z_0,\ j\mid d}\xi_d/d=r_j\).

The nonnegative weight
\[
W(v)=\left(\sum_{\substack{d\le z_0\\d\mid v}}\xi_d\right)^2
\]
equals one on every \(v\) under consideration. In the uniform model on all residues, enlarged to include these moduli if necessary, it has mean
\[
\mathbb E W
=\sum_{d,e\le z_0}\frac{\xi_d\xi_e}{[d,e]}
=\sum_{j\le z_0}\varphi(j)r_j^2
=G_{z_0}^{-1}\ll 1/L .
\]
Here \([d,e]\) denotes the least common multiple and the middle equality uses \((d,e)=\sum_{j\mid d,\,j\mid e}\varphi(j)\), with \((d,e)\) the greatest common divisor. Crucially, the weight is fixed by the coordinates outside the selected primes \(q\ge y^{.60}\).

### Counting the exceptions with small \(u\)

For either pattern put \(T=Z-M\), using the conditional mean \(M\) of the preceding argument. We use precisely its estimates \(M\le C R\) for every assignment of the other coordinates and \(M\ge cR\) on units, with absolute constants. Conditional independence and the centered moment generating function give, for even \(2\le k\le R\),
\[
\mathbb E(W|T|^k)\ll L^{-1}(C' k R)^{k/2}
\]
with an absolute \(C'\). Indeed, the conditional centered moment generating function is bounded by \(\exp(C''Rt^2)\) for \(|t|\le1\). Taking \(t=\pm\sqrt{k/R}\) gives the moment estimate before multiplying by the fixed weight and averaging.

Choose a sufficiently small absolute \(\gamma>0\) and an even \(k\) in \([\gamma R/2,\gamma R]\), possible by decreasing \(c_0\). The expanded moment \(T^k\) is a sum of at most \((2y)^k\) terms of absolute coefficient at most one, each an intersection of congruences. Including the weight increases the sum of absolute coefficients by at most
\((\sum_{d\le z_0}|\xi_d|)^2\le z_0^4\).
Every intersection is empty or one residue class, so its interval count differs from its model probability times \(H\) by at most two. Hence the total discrepancy in the weighted moment sum is
\[
O((2y)^k z_0^4)=O(X^{1/10})
\]
on taking \(\gamma\le .01\), since \(RL=\log X\) and \(L\le .01\log X\). The estimate is uniform in the position of the interval.

For any relevant \(v>1\) with \(Z(v)<cR/2\), we have \(W(v)=1\) and \(|T(v)|\ge cR/2\). Taking \(c_0\) small enough that \(cR/2\ge1\), the count of these \(v\) is at most
\[
\ll \frac{H}{L}\left(\frac{4 C' k}{c^2 R}\right)^{k/2}+X^{1/10}
\ll \frac{H}{L}e^{-c_3 R}+X^{1/10}
\]
for some absolute \(c_3>0\), choosing \(\gamma\) sufficiently small in terms of \(C',c\). Sum over the allowed \(u\le\sqrt X\), also allowing one exception for \(v=1\) per \(u\). By Mertens' product bound,
\[
\sum_{\substack{u\le\sqrt X\\\ell\mid u\ \Rightarrow\ \ell\le y}}\frac1u
\le \prod_{\ell\le y}(1-1/\ell)^{-1}\ll L,
\]
where here and below \(\ell\) ranges over primes. The total is \(O(Xe^{-c_3R}+X^{3/5})\).

### The large smooth part

We bound the remaining \(n\) without any logarithmic loss. Put \(\alpha=1/L\), and define a nonnegative multiplicative function \(g\) by
\[
g(1)=1,\qquad g(\ell^j)=\ell^{j\alpha}-\ell^{(j-1)\alpha}\quad(j\ge1).
\]
Thus \(\sum_{d\mid w}g(d)=w^\alpha\). If \(u>\sqrt X\), multiply its prime factors successively, with multiplicities, stopping when the product \(w\) first exceeds \(\sqrt X\). Then \(w\le y\sqrt X<X\), so
\[
\sum_{\substack{d\mid n,\ d\le X\\\ell\mid d\ \Rightarrow\ \ell\le y}}g(d)
\ge w^\alpha> e^{R/2}.
\]
Each \(d\le X\) divides at most \(X/d+1\le2X/d\) positive integers in the interval. Consequently the number with \(u>\sqrt X\) is at most
\[
2Xe^{-R/2}\prod_{\ell\le y}
\frac{1-1/\ell}{1-\ell^{-1+\alpha}}\ll Xe^{-R/2}.
\]
The logarithm of the product is \(O(\sum_{\ell\le y}(\ell^\alpha-1)/\ell)=O(1)\), since \(\alpha\log\ell\le1\) and \(\sum_{\ell\le y}(\log\ell)/\ell\ll\log y\). This explains the use of the divisor differences in \(g\).

Combining the ranges and taking the union of the two exceptional sets proves the theorem, since \(R\ll(\log X)^{3/4}\). \(\square\)

\clearpage

# Approximating the full avoidance indicator

Let \(y\) be large, \(H=\operatorname{lcm}(1,\ldots,\lfloor y\rfloor)\), \(L=\log y\), and \(G=(\mathbb Z/H\mathbb Z)^\times\). Write \(U\) for uniform measure on \(G\). Let \(F\) be the indicator of avoiding any collection of residue classes of moduli at most \(y\).

**Approximation lemma.** For \(0<\eta<1/2\) there are real \(P_-\le F\le P_+\) with \(\mathbb E_U|P_\pm-F|\le\eta\). Their multiplicative Fourier coefficients vanish on characters whose primitive conductor exceeds
\[
 \exp\!\big(C L(L+\log(1/\eta))\big).
\]
In particular \(\eta=\exp(-(B+1)L^3)\) costs at most \(\exp(K L^4)\) in conductor, for \(K\) depending only on \(B\).

This statement follows from [Murakami, Lemmas A.1, A.2 and 8.1](https://hexagonmath.org/2612.01937). The application there uses the Type II family \(4acd-1\mid nc+a\). The same lemmas apply to all seven families because there are at most \(y^2\) distinct residue conditions. We give a proof using a random binary tree for each prime power to account directly for the conductor. The switching argument is the unequal-probability version in Murakami's Appendix A of the classical method of Håstad and Linial, Mansour and Nisan.

## Weighted restrictions

Consider a Boolean formula that is the disjunction of conjunctions of literals (bits or their negations). Each conjunction has total bit cost at most \(L\), with bit costs \(w_i>0\). Omit unused bits. A random restriction leaves bit \(i\) free with probability \(p_i=w_i/(100L)\) and otherwise fixes it fairly, independently. The probability that the following decision tree reaches depth \(t\ge1\) is at most \(2^{-t}\). Stop when constant. Otherwise take the first conjunction not contradicted, query all its free bits and repeat in a fixed order.

Here are details of the encoding bound. For a restriction reaching depth \(t\), choose one such path deterministically, ending at the end of the first block of queries reaching depth \(t\). Fix the queried bits to satisfy their respective conjunctions. Save the query subsets and path answers, block by block. This is injective. In the modified restriction the first chosen conjunction is still the first one not contradicted. Earlier ones were already contradicted by fixed bits. After reading the recorded subset and restoring its path answers, this reasoning repeats. At the end, freeing all recorded bits recovers the original restriction.

For a queried bit the ratio of the original probability to that of the modified restriction is \(2p_i/(1-p_i)\). Mark each such bit with a factor of 2 as well, and allow both path answers. At any decoding step the total marked weight, summed over all nonempty query subsets of the identified conjunction \(C\), is at most
\[
 \prod_{i\in C}(1+8p_i/(1-p_i))-1\le e^{8/99}-1<1/2 .
\]
Summing over all positive numbers of blocks gives total marked weight at most one per modified restriction. Removing at least \(t\) marks proves the probability bound.

For the formula or its complement \(g\), write \(\widehat g(S)\) for the coefficients in the orthonormal basis of bit parities. A decision tree of depth below \(t\) has no coefficients of degree at least \(t\), by expanding its leaves. After random restriction the expected squared mass at these degrees is
\[
 \sum_S|\widehat g(S)|^2\Pr(|S\cap J|\ge t)\le 2^{-t},
\]
where \(J\) is the free set. Cross terms vanish upon averaging the fixed bits, and on deep restrictions Parseval bounds the mass by one. If \(\sum_{i\in S}w_i>400L(t+1)\), the retained count has mean greater than \(4(t+1)\) and variance at most its mean. Its probability of reaching \(t\) is at least \(1/2\). Thus the squared mass above this cost is at most \(2^{1-t}\).

## Detecting the conductor with a random tree

For each prime \(q\le y\), give one Boolean bit of cost \(\log q\) to each digit position \(1,\dots,E_q\), where \(E_q=\lfloor L/\log q\rfloor\). Construct a full binary tree of depth \(E_q\). Independently label each edge by a uniform base-\(q\) digit, restricted to nonzero digits at depth one. Following the corresponding bit string from the root and reading the digits from least to most significant gives a unit modulo \(q^{E_q}\). Independent trees over all primes give a random map \(R\) from the Boolean cube to \(G\). For fixed bits its image is uniform. For fixed trees, a test modulo \(q^j\) uses only the first \(j\) bits, so each class modulo \(m\le y\) is a disjunction of conjunctions of cost at most \(\log m\). The preceding bound applies to \(F\circ R\), and to every partial avoidance indicator.

For a local character \(\chi\) of conductor \(q^e\), the expected squared Walsh coefficient of \(\chi\circ R_q\) is \(2^{-e}\) at each subset of the first \(e\) positions and zero elsewhere. Coefficients of different characters are orthogonal in expectation at each fixed subset. To see both assertions, fix two bit strings sharing their first \(j\) bits before they diverge, allowing \(j=E_q\) for equal strings. The outputs are independent uniform lifts of their common residue modulo \(q^j\) conditional on that residue. Averaging a character on such lifts gives zero unless it factors modulo \(q^j\). Orthogonality on the common residue therefore gives expected product of the first character with the complex conjugate of the second equal to
\[
 \mathbf{1}_{\chi=\chi'}\mathbf{1}_{j\ge e}.
\]
Averaging this identity against the two bit parities for the same subset gives the assertion, since the first \(e\) bits must agree and the later bits are unconstrained.

By independence over primes, the expected squared Walsh mass from a global character is spread uniformly over subsets of a set of cost exactly the logarithm of its conductor. Distinct characters have no cross terms in expectation. At least half the subsets of a set of cost greater than \(800L(t+1)\) have cost greater than \(400L(t+1)\), by pairing complements. Consequently any avoidance indicator \(G_0\) under consideration satisfies
\[
 \sum_{\log\operatorname{cond}(\chi)>800L(t+1)}
       |\widehat G_0(\chi)|^2\le 2^{2-t}.
\]

## Two pointwise bounds

Write \(F=\prod_{i=1}^s(1-C_i)\) with distinct class indicators \(C_i\), where \(s\le y^2\). The case \(s=0\) is immediate. Let \(F_i=\prod_{j<i}(1-C_j)\). Truncate each \(F_i\) at log conductor \(D=O(L(L+\log(1/\eta)))\) to get real \(A_i\) with \(\mathbb E_U|A_i-F_i|^2\le\eta/s^3\). This follows from the preceding tail since conjugate characters have equal conductor. Put \(B_0=1-\sum C_i A_i\). From \(1-F=\sum C_i F_i\) and Cauchy–Schwarz,
\[
 \mathbb E_U(B_0-F)^2\le\eta/s .
\]
On \(F=1\) we have \(B_0=1\). Hence
\[
 P_-=B_0^2(1-\sum C_i)\le F\le P_+=B_0^2.
\]
Both errors vanish on \(F=1\) and are at most \(sB_0^2\) on \(F=0\). Each \(C_i\) has log conductor at most \(L\), and a product of characters has conductor dividing the least common multiple of the conductors. The resulting maximum log conductor is at most \(2D+3L\). This proves the lemma. \(\square\)

\clearpage

# Passing from the product model to primes by conductor

Let \(L=\log y\), \(H=\operatorname{lcm}(1,\ldots,\lfloor y\rfloor)\), \(G=(\mathbb Z/H\mathbb Z)^\times\) and \(U\) the uniform law on \(G\). Fourier characters in this section are multiplicative characters of \(G\). Each is induced by a unique primitive Dirichlet character, and its **conductor** is the modulus of that primitive character.

**Transfer lemma.** Fix \(0<b\le B\) and \(K>0\). Take \(Q=X^\delta\) with a sufficiently small absolute constant \(\delta>0\) specified in the proof. Assume \(X,y\) are sufficiently large and \(L\le\kappa(\log X)^{1/4}\), where \(\kappa>0\) is sufficiently small in terms of \(K\). Let \(F:G\to\{0,1\}\) have mean \(\mu=\mathbb E_U F\) satisfying
\[
e^{-B L^3}\le\mu\le e^{-b L^3}.
\]
If the exceptional primitive character \(\chi_*\) at level \(Q\) defined below exists and its conductor divides \(H\), assume also
\[
\Pr_U(F=1,\ \chi_*=-1)\ge e^{-B L^3}.
\]
Suppose there are real functions \(P_-\le F\le P_+\) on \(G\), with \(\mathbb E_U|P_\pm-F|\le\eta=e^{-(B+1)L^3}\), whose Fourier coefficients vanish at all characters of conductor greater than \(\exp(KL^4)\). Then
\[
\frac{X}{\log X}e^{-B L^3}
\ll\#\{X<p<2X:\ p\text{ prime},\ F(p)=1\}
\ll\frac{X}{\log X}e^{-b L^3}.
\]
The upper bound uses only the upper probability estimate and the upper sandwich. In the Fourier hypothesis it suffices that each sandwich be a linear combination of functions depending on \(n\bmod m\) with \(m\mid H\) and \(m\le\exp(KL^4)\). Indeed, each such function is invariant under the kernel of reduction to units modulo \(m\), so any character with a nonzero Fourier coefficient factors through this reduction.

## An estimate summed over primitive characters

Choose a nonnegative smooth function \(w\) compactly supported in \((1/2,3)\) with integral one. Write \(\widehat w(s)=\int_0^\infty w(t)t^{s-1}\,dt\). We use just two fixed choices of \(w\) at the end. For a primitive character \(\xi\) of conductor at most \(Q\), including the principal character of conductor one, put
\[
S(\xi)=X^{-1}\sum_{p\ {\rm prime}}(\log p)\,w(p/X)\xi(p).
\]
By [Thorner and Zaman, Theorem 2.6 and Corollary 6.1](https://arxiv.org/abs/2208.11123v4), there are absolute constants \(c>0,C>0\) with the following properties.

* Among the nontrivial zeros of all primitive Dirichlet \(L\)-functions of conductors at most \(Q\) and heights \(|\Im \rho|\le Q\), at most one lies in \(\Re\rho>1-c/\log Q\). If present, this exceptional zero \(\beta\) is real and simple and belongs to one nonprincipal real primitive character \(\chi_*\).
* Put \(\Delta=\min\{1,(1-\beta)\log Q\}\) if there is an exceptional zero, and \(\Delta=1\) otherwise. For \(0\le\sigma\le1\) the number of other zeros in the family with \(\Re\rho>\sigma\) and \(|\Im\rho|\le Q\), counted with multiplicity, is
\[
\ll \Delta Q^{C(1-\sigma)}.
\]
Here we use the estimate for \(N^*\) in the exceptional case and that for \(N\) otherwise. This is the log-free density bound including zero repulsion. In the exceptional case Theorem 2.6 also gives \(\Delta\gg Q^{-1}\) for all sufficiently large \(Q\).

In the exceptional case write \(\theta=X^{\beta-1}\widehat w(\beta)\). In the absence of that zero put \(\theta=0\) and omit every term involving \(\chi_*\). For any fixed small \(\varepsilon_0>0\), by choosing \(\delta>0\) sufficiently small we obtain
\[
\sum_{\xi\ {\rm primitive},\ \operatorname{cond}\xi\le Q}
\left|S(\xi)-\mathbf{1}_{\xi=1}+\theta\mathbf{1}_{\xi=\chi_*}\right|
\le \varepsilon_0\Delta . \tag{A1}
\]
To prove it use the smoothed explicit formula
\[
S(\xi)=\mathbf{1}_{\xi=1}-
\sum_\rho X^{\rho-1}\widehat w(\rho)
+O_w(X^{-1/2}\log^2 X).
\]
Here \(\rho\) runs over nontrivial zeros of \(L(s,\xi)\). The formula follows by shifting the Mellin integral of \(-L'/L\) from \(\Re s=2\) to \(\Re s=-1/2\). The functional equation and rapid vertical decay control the new line and the possible pole at 0 costs \(O_w(X^{-1})\) after normalization. Removing proper prime powers costs \(O_w(X^{-1/2}\log^2 X)\). There are \(O(Q^2)\) characters, so the summed error is \(o(\Delta)\) for \(\delta<1/10\). The tail at \(|\Im\rho|>Q\) is \(O_w(Q^{-3})\) in total, by \(\widehat w(s)\ll_w(1+|\Im s|)^{-8}\) on the critical strip and the ordinary zero count \(O((T+1)\log(Q(T+2)))\) up to height \(T\) per character.

Remove the exceptional zero. In the remaining sum group zeros by
\[
c+j\le (1-\Re\rho)\log Q<c+j+1,\qquad j=0,1,\ldots.
\]
Use the density bound at \(\sigma=\max(0,1-(c+j+1)/\log Q)\). The summed absolute contribution is at most
\[
O_w\left(\Delta\sum_{j\ge0}
\exp\left(C(c+j+1)-(c+j)/\delta\right)\right).
\]
The series tends to zero as \(\delta\) decreases, proving (A1).

## Applying the estimate

Fix \(\varepsilon_0=1/100\) and choose \(\delta\) so that (A1) holds for both weights. Take \(K\kappa^4\le\delta\), so the Fourier coefficients of the sandwiches are supported on conductors at most \(Q\). For either sandwich \(P\), every coefficient is bounded by
\[
|\widehat P(\chi)|\le\mathbb E_U|P|\le\mu+\eta.
\]
As \(p>X/2>y\) throughout the support of the weight, characters of \(G\) evaluated at \(p\) agree with their inducing primitive characters. Different characters of \(G\) induce different primitive characters. Thus Fourier expansion and (A1) give
\[
\left|
X^{-1}\sum_p(\log p)w(p/X)P(p)-\mathbb E_U(PD)
\right|\le \varepsilon_0\Delta(\mu+\eta),
\]
where \(D(u)=1-\theta\chi_*(u)\) if the exceptional character exists and its conductor divides \(H\), and \(D=1\) otherwise. No factor for the number of coefficients is needed because (A1) already sums over the whole family.

We have \(0\le D\le2\). In fact \(D\ge\Delta/2\). In the exceptional case,
\[
0\le\theta=\int w(t)(Xt)^{\beta-1}\,dt
\le \exp(-(1-\beta)\log Q),
\]
since \(Xt\ge X/2\ge Q\), and \(1-e^{-u}\ge\frac12\min(1,u)\) for \(u\ge0\). Hence
\[
\max\{\Delta\mu/2,\ e^{-B L^3}\}
\le \mathbb E_U(FD)\le 2\mu.
\]
The exponential lower bound uses \(D\ge1\) on the negative sign when the character occurs, and the unconditional mean otherwise. Sandwiching the sampled values of \(F\) gives
\[
\left|
X^{-1}\sum_p(\log p)w(p/X)F(p)-\mathbb E_U(FD)
\right|\le 2\eta+\varepsilon_0\Delta(\mu+\eta).
\]
This error is at most half the main term for large \(y\), even if the exceptional zero is very close to one. The upper estimate also follows directly from the right-hand inequality using only \(\mu\le e^{-b L^3}\).

For the lower bound use a fixed \(w\) supported in \((1,2)\), so each prime with nonzero weight lies in the desired interval and contributes \(O_w(\log X)\) before normalization. For the upper bound use a fixed \(w\) bounded below by a positive constant on \([1,2]\), so each prime in the interval contributes \(\gg_w\log X\). This proves the lemma. \(\square\)

## Application to the seven families

Take the forbidden classes to be all hits with displayed modulus at most \(y\). The sharp lower bound in Section 2 gives \(\mu\ge\exp(-BL^3)\), allowing one adaptively chosen sign. The upper bound follows from the conditional calculation (M) in Section 3. In the uniform **unit** model each of its Type II tests has conditional probability \(1/(q-1)\) when active, instead of \(1/q\). The disjointness at each \(q\) persists. Thus conditionally the probability of zero hits is at most \(\exp(-M(z))\le \exp(-bL^3)\).

When the exceptional conductor divides \(H\), its largest prime eventually exceeds \(p_0\). Indeed a primitive real conductor divides 8 times an odd squarefree number, so there are only finitely many candidates supported on the primes through \(p_0\). Each fixed nonprincipal real primitive \(L\)-function is nonzero at 1. The exceptional zero approaches 1 as \(Q\) increases, so no such fixed conductor can keep occurring. The character at its largest prime factor is the Legendre symbol. Choosing that sign to make the product of the local signs negative checks the second lower hypothesis. Section 5 gives the pointwise approximations. The transfer lemma now proves conclusion B.

The same argument works for any subcollection containing II.2 and permits requiring \(p\equiv1\pmod{840}\) for the lower bound. For this last assertion, increase \(p_0\) beyond 7 and start the construction in Section 2 with the specified classes modulo \(8,3,5,7\) at those primes. These classes consist of square units. The fixed constant in (4) can be increased before selecting \(p_0\), so the proof still works. Encode the extra condition by forbidding the other classes modulo 840. In particular this gives the exponential order at the quarter-power scale without assuming the generalized Riemann hypothesis. It does not give the asymptotic equivalent in Murakami's conditional Theorem 8.3.

## Soluble primes requiring larger moduli

There are absolute \(0<\kappa_1<\kappa_2\) and \(b_1,B_1,c_1>0\) with the following property. Write \(V=(\log X)^{1/4}\). For all sufficiently large \(X\), at least
\[
 (X/\log X)\exp(-B_1 V^3)
\]
primes \(X<p<2X\) have no hit at modulus at most \(e^{\kappa_1 V}\), yet have at least \(c_1 V^3\) distinct solutions **of each type** supplied by moduli at most \(e^{\kappa_2 V}\). There are at most \((X/\log X)\exp(-b_1 V^3)\) primes in this interval with that property.

Indeed take \(\kappa_2=1\). Section 3 bounds the exceptions to the solution count by \(O(Xe^{-dV^3})\) for some \(d>0\). Choose \(\kappa_1\) so small that the transfer lemma applies and \(B\kappa_1^3<d/2\). Subtracting the exceptions from conclusion B gives the lower bound after adjusting the constant. The upper bound follows from B alone. Thus large first moduli can occur even with many solutions.

## Why this does not force a solution at a specified prime

The moment argument spends about \(kL\) in the logarithm of its error bound. Taking \(k\) proportional to the mean \(L^3\) thus reaches \(L\) of order \((\log X)^{1/4}\). At this point the estimate \(X\exp(-cL^3)\) still grows without bound. Raising the order at fixed \(X\) loses control of the discrepancy. The constants in the conditional independence calculation also require a growing range of moduli.

For the reverse inequality there is a proven limitation on one method. [Murakami, Theorem 1.2](https://hexagonmath.org/2612.01937) shows that even a positive-mean pointwise minorant of the II.2 avoidance indicator must use a character with log conductor at least \(cL^4\). A minorant for all seven is also a minorant for II.2. This rules out extending the same small-conductor lower-bound argument arbitrarily far. It places no restriction on a different proof of existence. In particular it does not imply that an ordinary prime can avoid all seven families indefinitely.

\clearpage

# A smaller family and the fourteen wild primes

For primes \(p\equiv1\bmod24\), [Xu, §1](https://arxiv.org/abs/2605.23601) calls a solution with \(x\le y,z\) **tame** if both \(y,z\) divide \(px\). A prime in this progression with no such solution is **wild**. [Cao and Xu, §4](https://arxiv.org/abs/2610.32302) describe Howerton's conjecture that exactly fourteen such primes are wild. We obtain a bound on their frequency. It still allows infinitely many.

## Identifying the family

Tameness for these primes is equivalent to
\[
 p=4abd-a-b,\qquad a,b,d\in\mathbb Z_{>0}.                 \tag{W}
\]
Indeed set \(a=px/y,\ b=px/z\). Then \(a,b\le p\), \(a+b=4x-p\), and \(x\le 3p/4\). If \(a=p\) then \(b=4x-2p\) is even, so \(b<p\) and \(b\mid x\). Thus \(b\mid 2p\), forcing \(b=2\) and \(x=(p+1)/2\), which is odd. This contradicts \(b\mid x\). Likewise \(b\ne p\), so both \(a,b\mid x\). Since \((x,4x-p)=1\), we have \((a,b)=1\), hence \(x=dab\). Conversely (W) implies \(p\ge 2ab\), so \(x=dab,y=pdb,z=pda\) give a tame solution. The parameters are recovered from the solution up to interchanging \(a,b\). This also identifies the hyperbolic family in [Dahan, §§3 and 5](https://arxiv.org/abs/2608.24035v2) with the tame family for these primes. In comparing the separate divisibilities with product divisibility the crucial detail is the coprimality proved above.

Let \(D_{\rm t}(p)\) be the least \(m=4ad-1\) with \(m\mid p+a\), or infinity in the absence of a hit. This is exactly the family II.2 with \(4ad=m+1\) since \(4a^2d\equiv a\bmod m\). In this case \(b=(p+a)/m\). In particular \(D_{\rm t}(p)\) is finite exactly in the tame case.

## Lower tail and typical size

**Theorem.** For some \(c,c'>0\), in every interval of length \(X\), all but
\[
 O\!\left(X\exp(-c(\log X)^{2/3})\right)
\]
primes \(p\equiv1\bmod24\) have at least \(c'(\log X)^{2/3}\) distinct unordered tame solutions, witnessed by moduli at most \(\exp((\log X)^{1/3})\). In particular the same exceptional bound holds for the number of wild primes. For each fixed \(A>0\), the threshold can instead be taken to be \(c_A(\log X)^2\) at a cost of \(O_A(X/(\log X)^A)\) exceptions, allowing larger moduli. In \((X,2X]\) the number of tame solutions is \((\log p)^{2+o(1)}\) on a set of relative density one in this progression.

**Proof.** Use the Type II labels of Section 3 with \(c=1\), retaining the indicated ranges for \(a,s,q\). At fixed \(q\), active labels give distinct residue classes since \(a<q\) and \(s<4a\) is determined by \(qs\equiv-1\bmod4a\). The recovery of the label from the solution still holds, since \(b>a\) for the primes \(p>y\) in question.

With \(L=\log y\) the conditional mean \(M\) is now \(\asymp L^2\) on units and \(O(L^2)\) everywhere. As before, changing nonunits to 1 preserves active labels. For fixed unit coordinates \(z\), let \(J(a)\) count eligible \(s\) dividing \(z+a\). The congruence for two values \(s,s'\) gives a single class for \(a\) modulo \([s,s']\), so
\[
 \sum_a\frac{J(a)^2}a\ll L\sum_{s,s'\le y^{.01}}\frac1{[s,s']}\ll L^4.
\]
With \(E_m\) from Section 3, Cauchy–Schwarz gives
\[
 \sum_a J(a) E_{4a}
 \le \left(\sum_a E_{4a}\right)^{1/2}
 \left(\sum_a J(a)^2 E_{4a}\right)^{1/2}=o(1).
\]
For each odd \(s\) the allowed \(a\)'s lie in the single unit class \(-z\bmod s\). Their \(1/\varphi(4a)\) sum is \(\asymp L/s\), by counting in dyadic intervals for the lower bound and the weighted progression estimate in Section 3 for the upper bound. Summing over \(s\) gives the stated mass.

The centered moment argument gives (T) with \(L^2\) in place of \(L^3\) everywhere, including the restriction on \(k\). Use \(L=(\log X)^{1/3}\) and \(k\) even near a sufficiently small multiple of \(L^2\) for the first assertion. For the second take \(k>A\) fixed and even, with \(L\) a sufficiently small fixed multiple of \((\log X)/k\).

For the upper bound on the mean, (W) implies \(p/4<abd\le p/2\). Of \(a,b,d\), select the largest. The product \(h\) of the other two is \(O(X^{2/3})\). For each fixed ordered pair of those two, \(p\) lies in one progression of modulus \(4h\) or \(4h-1\) and determines the largest variable uniquely. The class must be reduced since the modulus is below \(p\). The Brun–Titchmarsh inequality bounds the number of primes in it by \(O(X/(\varphi(m)\log X))\), with \(m\) the modulus. We have
\[
 \sum_{h\le T}\tau(h)
 \left(\frac1{\varphi(4h)}+\frac1{\varphi(4h-1)}\right)\ll (\log(2T))^2.
\]
For \(4h\), sum over \(h=uv\) using \(\varphi(4uv)\ge\varphi(u)\varphi(v)\) and \(\sum_{u\le T}1/\varphi(u)\ll\log(2T)\), which follows from the divisor expansion in Section 3. For \(4h-1\) use the weighted first moment proved just below, by partial summation, since \(m/\varphi(m)\ll W(m)\). Thus the sum of the counts over primes is \(O(X\log X)\). Markov's inequality, the prime number theorem in this fixed progression and the lower bound prove the density-one assertion. \(\square\)

## Primes requiring large tame moduli

For sufficiently large \(X,y\), write \(L=\log y\). There are absolute \(b,B,\kappa>0\) such that if \(L\le\kappa(\log X)^{1/3}\), then
\[
 \frac{X}{\log X} e^{-B L^2}\ll
 \#\{X<p<2X:\ p\text{ prime},\ p\equiv1\bmod24,\ D_{\rm t}(p)>y\}
 \ll \frac{X}{\log X} e^{-b L^2}.
\]
By reducing \(\kappa\) if necessary the bounds hold even if only **tame** primes are counted.

To see this first work on the unit group. The conditional bound on \(M\) gives the upper probability \(e^{-bL^2}\) just as in Section 6. For the other direction let \(K_{\rm t}(m)=\tau((m+1)/4)\) if \(m\equiv3\bmod4\), zero otherwise. This counts the tame classes with multiplicity. All higher moment bounds from Section 2 hold by inclusion. With the weight \(W\) defined there we have the stronger first moment
\[
 \sum_{m\le T}W(m)K_{\rm t}(m)\ll T\log(2T).
\]
Indeed the unweighted estimate counts pairs \(ad\le(T+1)/4\). As in the proof of (9), the terms \(D>T^{1/10}\) in the expansion of \(W\) contribute bounded weight pointwise. For each remaining \(D\), on \(T/2<m\le T\) put \(m=4ad-1\). Fix the smaller variable \(u\ll\sqrt T\). The other is in at most one class modulo \(D\) and has \(O(T/(Du))\) possibilities. Summing over \(u\), then against \(b_D\), then over dyadic ranges, proves the estimate.

The construction in Section 2 now has expected total loss \(O(L^2)\) by partial summation. Choosing square units at 2 and 3 enforces \(1\bmod24\), and the optional adaptive sign is still available. Hence the two lower probability hypotheses in Section 6 hold with \(L^2\) replacing \(L^3\). Include the progression by forbidding the other residues modulo 24. Taking \(\eta=e^{-(B+1)L^2}\) in Section 5 gives log conductor \(O(L^3)\). The proof of the transfer lemma therefore applies with \(K\kappa^3\le\delta\) and gives the two bounds. Finally choose \(B\kappa^2<c/2\) and subtract the earlier upper bound on wild primes. This proves the assertion for tame primes as well.

\clearpage

## Individual checks

The script `wild.py` checks the fourteen primes in Cao and Xu's list individually. It tries \(a\le b\) by symmetry, so \(a\le\sqrt{p/2}\) and \(d\le(p+2a)/(4a^2)\). The latter bound follows from \(p+a=(4ad-1)b\ge(4ad-1)a\). Testing the divisibility condition in these ranges exhausts (W). Each listed prime is wild, yet the script exhibits a Type II solution for every one. For example
\[
 \frac4{409}=\frac1{117}+\frac1{818}+\frac1{95706}.
\]
This calculation verifies those cases individually. The larger search reported in the literature was not repeated.


The complete list of individual certificates follows. Each row satisfies \(4xyz=p(xy+xz+yz)\).

| Prime \(p\) | \(x\) | \(y\) | \(z\) |
|---:|---:|---:|---:|
| 409 | 117 | 818 | 95706 |
| 577 | 165 | 1154 | 190410 |
| 5569 | 1428 | 55690 | 39762660 |
| 9601 | 2505 | 57606 | 16033670 |
| 23929 | 6837 | 47858 | 327205146 |
| 83449 | 21216 | 1251735 | 2950756640 |
| 102001 | 26609 | 612006 | 16284867654 |
| 329617 | 87898 | 1318468 | 57945350132 |
| 712321 | 185823 | 4273926 | 264731250366 |
| 1134241 | 324069 | 2268482 | 735144693258 |
| 1724209 | 442105 | 17242090 | 1524562839890 |
| 1726201 | 433356 | 103572060 | 1870148901390 |
| 5212561 | 1318119 | 114676342 | 13741551385518 |
| 8813281 | 2223170 | 246771868 | 274307906890780 |