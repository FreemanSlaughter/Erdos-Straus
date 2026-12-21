# Prime witnesses for almost every twist

The Erdős–Straus conjecture asks whether \(4/n\) is a sum of three positive unit fractions for every \(n\ge2\). Congruence tests on a prime \(p\) can supply a solution. Here we change all inputs by a **single** random multiplier \(u\) on compatible systems of residues. We study how large a modulus is needed for the first hit in these modified tests. The multiplier is chosen once for the entire sequence of primes. A statement for almost every multiplier can still leave out \(u=1\).

**Status.** These are research drafts with internal checks. They leave the universal conjecture open. No claim of priority or external verification is made.

Let \(G=\widehat{\mathbb Z}^{\,*}\) with Haar probability, and let \(H\) be either \(G\) or its subgroup of elements congruent to 1 modulo 840, with its own Haar probability. Take primes \(p\) unrestricted in the former case and restricted to \(1\bmod840\) in the latter. For \(u\in H\), consider the congruences in the seven-family table of Appendix A, evaluated at \(up\). Write \(D_u(p)\) for the first modulus giving a hit, taking infinity if there is none. This definition uses only residues of \(up\) at the modulus in question.

**Theorem.** There are absolute \(c,C>0\) such that for almost every \(u\in H\),
\[
 c\le\limsup_{p\to\infty}
 \frac{\log D_u(p)}{(\log p)^{1/3}}\le C.                     \tag{M1}
\]
The bounds hold simultaneously for the full table and for every subcollection containing family II.2. More precisely one may take \(c_0>0\) so that for almost every \(u\), for infinitely many dyadic \(X\), at least \(X^{0.9}\) of the specified primes in \((X,2X]\) avoid the whole table through \(y=\exp(c_0(\log X)^{1/3})\).

For II.2, [Murakami, §7, Theorem 7.1](https://hexagonmath.org/2612.01937) proves the double-logarithmic exponent \(1/3\) assuming Dirichlet GRH for the lower direction. The upper direction is unconditional. His Theorem 7.2 gives a stronger relative asymptotic under GRH. Our proof of (M1) does not assume GRH and does not give that relative asymptotic. The exceptional null set could contain the particular twist \(u=1\) of interest in Erdős–Straus. The lower direction concerns avoiding **small** moduli and does not give a counterexample.

The upper bound follows from the II.2 product probability upper bound \(\exp(-b(\log y)^3)\) of Murakami, Theorem 5.3. The same estimate up to a fixed factor holds on \(H\). For each specified \(p>y\), multiplication by \(p\) preserves the uniform distribution on the image of \(H\) modulo the least common multiple of the tested moduli. To identify the notation of the cited paper, write \(m=4adk-1\). Then \(N\equiv-4a^2d\bmod m\) is equivalent to \(Nk+a\equiv0\bmod m\). Taking \(y=\exp(C(\log X)^{1/3})\) with \(bC^3>2\), summing over at most \(2X\) primes and using Borel–Cantelli on dyadic \(X\) proves the assertion.

## Strategy for the lower bound

Choose \(L=\kappa(\log X)^{1/3}\), \(y=e^L\), with \(\kappa>0\) sufficiently small. We give each prime a random weight and expose the independent prime coordinates of the twist in increasing order. At a coordinate \(q\), remove primes matching a forbidden class and divide each surviving weight by its own conditional probability of survival. This keeps the total weight a martingale. Some tests and some exceptional paths are put aside and charged to the final loss. The key is to control the fluctuation of the total weight. Even though the weights change with every step, only a few coordinates can remove a large part of any **fixed** distribution of bounded density. We control the cost of changing that distribution using its expected total variation.

We use the following estimates proved in the appendices. Write \(K(m)\) for the number of tested unit classes at modulus \(m\), including multiplicity. Suppose a law on local units has conditional probabilities at each new prime \(q\) bounded by \(8/q^j\) on any one unit class modulo \(q^j\), given earlier coordinates. This implies the prefix bound (4) in Appendix A. For any subcollection of classes, let \(Z_q\) be the fraction, under a fresh uniform unit coordinate, excluded by the tests having largest prime \(q\) for a given prefix. Then
\[
 \mathbb E Z_q^2\ll q^{-2+1/8}.                                 \tag{M2}
\]
This is (8) there, with an absolute constant. If above a fixed \(q_0\) the conditional law is uniform or uniform conditioned on losing at most \(q^{-1/3}\) of the mass, then the probability of any one class modulo \(m\) is at most \(C(q_0) W(m)/m\) with \(W\) from Appendix A, taking \(p_0=q_0\) there. With this law, for \(R\ge q_0\),
\[
 \mathbb E\sum_{q_0<q\le R} Z_q
 \ll_{q_0}\sum_{P^+(m)\le R} W(m)K(m)/m
 \ll_{q_0} (\log(2R))^3.                                      \tag{M3}
\]
The first inequality uses a union bound with a fresh coordinate at the largest prime. The last one is the smooth estimate of Appendix B.

## Restricting the tests at one scale

Take \(q_0\) a large fixed power of 2. Split the primes above \(q_0\) into dyadic blocks \(R<q\le2R\), and put \(v=\log R\). In a block retain only tests at \(m\le y\) with \(P^+(m)=q\) and
\[
 m\le\exp(v^{1.1}),\qquad K(m)\le R^{.01},\qquad
 m_{\rm sm}:=\prod_{\ell^j\parallel m,\,\ell\le e^{\sqrt v}}\ell^j
 \le R^{.01}.                                                   \tag{M4}
\]
Here \(\ell\) is prime. All other tests in this block are called discarded. Under **any** law with the \(8/q^j\) bound above, the probability of any discarded hit, summed over all blocks, tends to zero as \(q_0\to\infty\), independently of \(y\).

Indeed put \(J(m)=8^{\omega(m)}K(m)\). By (2) in Appendix A and the usual divisor moment estimates, \(\sum_{m\le T}J(m)^2\ll T(\log(2T))^A\) for some absolute \(A\). Bound the discarded probability by the sum of \(J(m)/m\). For \(m>\exp(v^{1.1})\) with \(P^+(m)\le2R\), use Cauchy–Schwarz on each dyadic interval with the smooth-number bound (7) in Appendix A, or the same Euler product with all primes through \(2R\). This gives \(O(v^{A'}e^{-c v^{.1}})\) after summation. Up to \(\exp(v^{1.1})\), terms with \(K(m)>R^{.01}\) contribute \(O(R^{-.01}v^{A'})\) by the second moment. For the remaining exclusion, the harmonic sum over \(P^+(m)\le2R\) with \(m_{\rm sm}>R^{.01}\) is at most
\[
 e^{-.01\sqrt v}
 \prod_{\ell\le e^{\sqrt v}}(1-\ell^{-1+1/\sqrt v})^{-1}
 \prod_{e^{\sqrt v}<\ell\le2R}(1-\ell^{-1})^{-1}
 \ll v^{A'}e^{-.01\sqrt v}.
\]
Use Cauchy–Schwarz again with the harmonic second moment up to \(\exp(v^{1.1})\). All three bounds are summable over \(v=j\log 2\). This justifies postponing the discarded hits.

## A deterministic bound for heavily occupied lists

Let \(\mathcal P_X\) be the specified primes in \((X,2X]\), of cardinality \(N\asymp X/\log X\). At each \(q\) in one block we allow a list of at most \(K(m)\) arbitrary unit classes for each \(m\) as in (M4) with \(P^+(m)=q\). A prime hits the list if it lies in at least one class. The choices can differ for different \(q\).

Suppose
\[
 1\le t\le C_1 v^3,\qquad t L\le .4\log X .                     \tag{M5}
\]
For any \(t\) distinct coordinates in this block and a list for each, the fraction of \(\mathcal P_X\) hitting all the lists is at most
\[
 \exp(-.9 t v)                                                  \tag{M6}
\]
for \(v\) sufficiently large in terms of \(C_1\). To see this, choose one class for each coordinate in increasing order of \(q\). The final intersection, if nonempty, is a single unit class modulo the least common multiple \(D\) of the chosen moduli. Since \(D\le e^{tL}\), Brun–Titchmarsh bounds the fraction by \(O(1/\varphi(D))\). Here \(D/\varphi(D)\ll\log(2D)\ll_{C_1}v^5\) by (M4).

Consider the successive factors of \(1/D\). Given the preceding least common multiple \(D_0\), put \(g=(m,D_0)\). There are at most \(R^{.02}\) possible \(g\). Its part on the primes through \(e^{\sqrt v}\) has at most \(R^{.01}\) possibilities by (M4). The remaining part has at most \(v^{.6}\) prime factors with multiplicity chosen from at most \(O_{C_1}(v^5)\) primes dividing \(D_0\). The number of choices is \(\exp(O_{C_1}(v^{.6}\log v))\le R^{.01}\). The new prime \(q\) cannot divide \(D_0\). Thus for each \(g\), \(q\mid m/g\), and the sum of the extra factors \(g/m\) for this \(g\) is at most \(q^{-1}(1+v^{1.1})\). Including the class counts costs at most \(R^{.01}\). Multiplying the successive bounds gives (M6), absorbing the polynomial factor from \(D/\varphi(D)\).

Now give the primes nonnegative weights \(w_p\) satisfying
\[
 \sum_p w_p\le2,\qquad w_p\le e^{tv/2}/N .                      \tag{M7}
\]
Call \(q\) heavy if **some** list at \(q\) hits weight at least \(a=R^{-.02}\). There are at most \(4t/a\) heavy coordinates. Otherwise choose one such list for each of the \(n>4t/a\) coordinates. Give \(p\) probability \(w_p/2\), assigning the remaining probability to a dummy outcome hitting nothing. The number \(Z\) of lists hit has mean at least \(na/2>2t\). Convexity gives
\[
 \mathbb E\binom Zt\ge \mathbb E (Z-t+1)_+^t/t!
 \ge (na/4)^t/t!.
\]
On the other hand (M6) and (M7) bound this by \(n^t e^{-.4tv}/t!\), a contradiction. In particular the lists may be chosen after inspecting the fixed weights.

## The weighting procedure for a single input

In this paragraph take a single Haar input \(n\in H\), with coordinates independent except for the fixed local congruence conditions defining \(H\). Start with weight \(W_0\) equal to the indicator that all coordinates through \(q_0\) are square units, divided by the probability of this event. This event has positive probability depending only on \(q_0\). On the event, tests supported on those primes are automatically avoided by the square obstruction. The initial law after weighting has independent local coordinates with class probabilities bounded by \(8/q^j\). For example at 2 square units are \(1\bmod8\), and the extra fixed classes at \(3,5,7\) in the restricted version are square classes.

Process successively the \(q_0<q\le y\). Compute \(Z_q\) for the retained tests at \(q\) using the preceding coordinates. If the path was already stopped, keep its weight unchanged. Otherwise stop it, without changing the weight, if either
\[
 Z_q>q^{-1/3}\qquad\text{or}\qquad
 \sum_{q_0<r\le q} Z_r > B\,h(v),\qquad
 h(v)=\min(v^4,v L^2),                                         \tag{M8}
\]
where \(q\) is in the block with \(\log R=v\) and \(B\ge1\) is a fixed large constant. If neither occurs multiply the weight by
\[
 \frac{\mathbf{1}_{\text{no retained hit at }q}}{1-Z_q}.
\]
The stop decision is known before the new coordinate is drawn. Every factor has conditional expectation one. The final weight \(W_{\rm fin}\) has mean one. The law with density \(W_{\rm fin}\) is precisely the initial square law followed by uniform sampling conditioned to avoid the retained hits at each active coordinate, and uniform sampling after stopping. This follows by integrating out the later mean-one factors. All bounds (M2) and (M3) apply under this law.

For \(q_0\) sufficiently large and then \(B\) sufficiently large, this final law assigns probability at most \(1/100\) to the union of stops and discarded hits. Indeed the discarded probability was estimated above, independently of \(B\). The first stop condition costs at most
\(\sum_{q>q_0} O(q^{2/3-2+1/8})=o_{q_0\to\infty}(1)\) by (M2). For the second condition group the values \(v\) into intervals \([V,2V)\) where \(V\) ranges over powers of two starting at the one containing \(\log q_0\). In each such interval the expected cumulative sum through the last prime is \(O_{q_0}(V^3)\) by (M3). The probability of a violation there is at most
\[
 \frac{C(q_0)}{B}\max(1/V,V^2/L^2).
\]
These quantities have bounded sum times \(C(q_0)/B\) over \(V\le L\), uniformly in \(L\). This proves the claim. At every stage up to the end of a block, including stopped paths, the weight is bounded by
\[
 C_0 \exp(2B h(v)),                                             \tag{M9}
\]
where \(C_0\) bounds \(W_0\). This uses monotonicity of \(h\) and \(-\log(1-z)\le2z\) for \(0\le z\le1/2\).

## The same twist for all primes

Apply the procedure to \(n=up\) for every \(p\in\mathcal P_X\), with a **single** random \(u\in H\). Only coordinates through \(y\) are used and \(p>y\). The weights for different primes can be highly correlated. At each step divide each individual weight by \(N\), calling the result \(w_p\). Let \(S=\sum_p w_p\). Each active prime has the correct conditional survival probability given the previous twist coordinates because \(u_qp\) is uniform. Consequently \(S\) is a martingale after initialization. We must show it is unlikely to lose most of its mass.

For a later measure argument, allow conditioning from the outset on any fixed positive-measure cylinder \(E\) of \(H\), specified by residues modulo a fixed integer \(m_0\). Choose a sufficiently large fixed dyadic \(R_*\) containing all prime divisors of \(m_0\), to be increased below. The following two facts hold as \(X\to\infty\) with this cylinder and \(R_*\) fixed.

1. After processing the primes through \(R_*\) one has \(S=1+o(1)\), uniformly in the given prefix of \(u\). Indeed all retained tests at those primes have bounded moduli by (M4), independent of \(X\). So do the square conditions. The weights are bounded in terms of \(R_*,B,q_0\) and depend only on residues of \(up\) modulo a fixed integer. The prime number theorem in fixed arithmetic progressions gives the uniform distribution on the image of \(H\), up to \(o(1)\). The Haar mean of the weight at this stage is one.
2. The expected total final weight on stopped paths and paths with discarded hits, conditional on \(E\), is at most \((1+o(1))/100\). To see this, take \(p\) uniform on \(\mathcal P_X\) independently of the conditional twist. Modulo \(m_0\), \(up\) is uniform on the image of \(H\) up to a multiplicative \(1+o(1)\) by the same prime number theorem. Given the residue of \(u\) there and \(p\), all higher digits and other tested coordinates of \(up\) are uniform lifts in \(H\). The primes \(p\) are units at every tested coordinate and at every prime dividing \(m_0\) for large \(X\). Thus the law on the whole tested system is bounded above by \(1+o(1)\) times its Haar law, even though the tested system grows. Integrate the nonnegative single-input final weight times the bad-path indicator and apply the preceding estimate.

For the variance argument only, freeze the whole process on the first step after \(R_*\) at which \(S\) leaves \([1/2,2]\), including the increment that caused the exit. This global stopping is separate from the individual stops (M8). Denote the resulting process by the same letters until the end of the variance argument. At steps after freezing all increments are zero.

## Controlling fluctuations

In a block starting at \(R\ge R_*\), take
\[
 t=\lceil 10 B\min(v^3,L^2)\rceil .
\]
By taking \(R_*\) large and \(\kappa\) small, (M5) holds with \(C_1=11B\), since \(t L\le 11B L^3\) and \(L^3=\kappa^3\log X\). Moreover (M9) implies (M7) at every step before a global exit. The choice of \(\kappa\) depends only on \(B\), independently of the cylinder.

Let \(V_q=\sum_p|\Delta w_p|\) be the total variation of the weights in one step, and let \(V_R^{\rm tot}\) denote the sum of these quantities in the block. With respect to the conditional twist law,
\[
 \mathbb E(V_R^{\rm tot}\mid E)\ll_{q_0} v^3                     \tag{M10}
\]
for \(X\) sufficiently large in terms of \(E\). Indeed while active the expected absolute change in a single weight given the prefix is \(2w_p Z_q(p)\). The global freeze can only omit increments in a coupling with the unfrozen process. For that process average over \(p\) and use the distribution comparison in fact 2 at the end of the block, with the weight prior to each step. The expected sum equals at most \(2(1+o(1))\) times the expected sum of the \(Z_q\)'s under the single-input tilted law, by integration of subsequent factors. Estimate (M3) gives (M10).

Call a step large if, for the weights **before** that step, some list allowed at \(q\) hits mass at least \(2a\), where \(a=R^{-.02}\). This is determined by the earlier coordinates. Only consider steps up through a possible global exit. Partition these steps into consecutive stretches, starting a new stretch whenever the accumulated variation since the start of the current one first reaches \(a\), with the crossing increment included in the old stretch. There are at most \(1+V_R^{\rm tot}/a\) stretches. At every pre-step point in a stretch the weights differ in sum of absolute differences by at most \(a\) from its starting weights. Every large step therefore corresponds to a heavy coordinate for those fixed starting weights. By (M6)–(M7), the number of large steps in the block is bounded pathwise by
\[
 (4t/a)(1+V_R^{\rm tot}/a).                                    \tag{M11}
\]

At any step the total possible upward change in the weights is at most \(4R^{-1/3}\), by the first cap in (M8) and \(S\le2\) before the step. On a step that is not large, the total removed mass is below \(2a\). Indeed, for a fixed realization of the twist the retained hits in \(up\) are among the union of the corresponding classes for \(p\), obtained by multiplying by the inverse twist at each tested modulus. The definition of a list allows all these classes. Thus on these steps
\[
 (\Delta S)^2\le (2a+4R^{-1/3}) V_q .
\]
On a large step \(|\Delta S|\le 3\), and the conditional expectation of \(V_q\) is at most \(4R^{-1/3}\). Since largeness is determined before the step, (M10) and (M11) give
\[
 \mathbb E\left(\sum_{R<q\le2R}(\Delta S)^2\ \middle|\ E\right)
 \ll_{q_0,B} a v^3+R^{-1/3}(t/a)(1+v^3/a).
\]
The bound is summable over dyadic blocks, uniformly in \(X\), since \(t\ll_B v^3\). Take \(R_*\) sufficiently large that the sum after \(R_*\) is at most \(1/100\). The increments are orthogonal under the conditional measure because the cylinder constrains only earlier coordinates. Their sum therefore has second moment at most \(1/100\). By fact 1 the initial mass at \(R_*\) is within \(1/10\) of one. Any global exit gives a total change of magnitude at least \(2/5\) in the frozen process. Its probability is at most \(1/16\).

## Returning to unweighted primes

Return to the process without global stopping. On no global exit it has final mass at least \(1/2\). By fact 2 and Markov's inequality, with conditional probability at least \(1/2\) both this event holds and the mass on bad paths is at most \(1/4\), for every sufficiently large \(X\). On every remaining path of positive weight all tests up to \(y\) were avoided. Their number is at least
\[
 N/(4C_0\exp(2B L^3))\ge X^{0.9}
\]
by (M9) and a final decrease of \(\kappa\). This proves a lower bound \(1/2\) on the conditional probability of success, with the same \(\kappa\) for every fixed cylinder.

The event of infinitely many dyadic successes thus has conditional probability at least \(1/2\) in every such cylinder, by taking unions of tails. It has probability one. Indeed the conditional probabilities on successively finer finite residue systems converge almost surely to the indicator of this event by the martingale convergence theorem, as those systems generate the Borel sigma algebra. This proves the lower bound, and the upper bound was established at the start. \(\square\)

\clearpage

# The threshold for the tame subfamily

Retain just the tests
\[
 m=4ad-1,\qquad up\equiv-a\bmod m .
\]
Write \(D_{{\rm t},u}(p)\) for the first such modulus, with the same convention as before. For the ordinary twist \(u=1\) and primes \(1\bmod24\), these are the tests for tame solutions, where the larger two denominators divide the product of \(p\) with the smallest one. Section 7 of *Erdős–Straus solutions in arbitrary intervals*, included in the archive, proves this identification and the product probability estimate used below.

**Theorem.** With either choice of \(H\) and its associated primes in Section 1, for almost every \(u\in H\) we have
\[
 0<\limsup_{p\to\infty}
 \frac{\log D_{{\rm t},u}(p)}{(\log p)^{1/2}}<\infty.
\]
As in Section 1 the bounds on this limsup may be taken absolute, and the lower bound is witnessed by at least \(X^{0.9}\) primes in infinitely many dyadic intervals.

**Proof.** The product probability of no tame hit through \(y\) is at most \(\exp(-b(\log y)^2)\) by the conditional mean estimate in the cited Section 7. Restricting to \(H\) costs at most a fixed factor. This gives the upper bound by the same dyadic sum as before.

For the lower bound let \(K_{\rm t}(m)=\tau((m+1)/4)\) if \(m\equiv3\bmod4\) and zero otherwise. Since this family is contained in II.2, the second moment, discarded-test estimates and list bound apply without change. In (M3) the exponent drops from three to two. Here are the details. In \(T/2<m\le T\), the unweighted sum of \(K_{\rm t}\) restricted by \(D\mid m\), for \(D\le T^{.1}\), is \(O(T\log(2T)/D)\). Fix the smaller of \(a,d\) and sum over the longer in at most one progression modulo \(D\). As in (9) of Appendix A this gives a first moment \(O(T\log(2T))\) even with the weight \(W^2\). Also for \(T>R^{100}\), applying (B4) of Appendix B to \(m\) itself and using this same unweighted progression count gives
\[
 \sum_{\substack{T/2<m\le T\\P^+(m)\le R}}K_{\rm t}(m)
 \ll T\log(2T)\exp(-.04\log T/\log R).
\]
Taking Cauchy–Schwarz and summing over dyadic blocks as there proves the required \(O((\log(2R))^2)\) bound on the smooth harmonic sum.

Take \(L=\kappa(\log X)^{1/2}\). In (M8) and in the choice of moment order use
\[
 h(v)=\min(v^3,vL),\qquad
 t=\lceil10B\min(v^2,L)\rceil .
\]
On the scales \([V,2V)\) the probabilities of the cumulative stopping event now sum to at most
\[
 \frac{C(q_0)}B\sum_{V\le L,\ V\ {\rm dyadic}}\max(1/V,V/L)
 \ll \frac{C(q_0)}B .
\]
Indeed the expected cumulative loss through the end of each scale is \(O_{q_0}(V^2)\). The bound (M9) still implies (M7) at large scales, and \(tL\le11B L^2\) gives (M5) for sufficiently small fixed \(\kappa\). The variation in (M10) is \(O_{q_0}(v^2)\), so the same summable variance bound applies. Finally \(h(v)\le L^2\) gives a lower count \(N/(4C_0\exp(2B L^2))\ge X^{0.9}\) on the success event. The conditional cylinder argument of Section 1 proves the result. \(\square\)

\clearpage

# Why the metric martingale cannot simply be run at a fixed twist

This is a limitation of a class of arguments. The constructed inputs are units modulo a large integer. They are not the primes themselves and need not arise from one common twist. The construction isolates a role for information about the simultaneous residues of the actual primes.

Take \(1/4<\alpha<1/3\), \(L=(\log X)^\alpha\), \(y=e^L\),
\(H=\operatorname{lcm}(1,\ldots,\lfloor y\rfloor)\), and \(G=(\mathbb Z/H\mathbb Z)^\times\).
Let \(\mathcal P\) be the primes in \((X,2X]\), \(N=|\mathcal P|\).
Use the full group version of the weighting procedure in the metric proof, with the same fixed initial cutoff and cap constants chosen to make the single-path loss at most \(1/100\). Denote the successive weights of an input \(x\in G\) by \(W_i(x)\), with \(W_0\) the initial square-condition weight. A bad path means an individually stopped path or one having a discarded hit. All references to (M) estimates below concern that proof.

**Proposition.** Fix any \(A>1\). Let \(M\mid H\), \(M\le X^{1/10}\), include every prime power through \(y\) based at a prime at most \(z=(\log X)^{1-\alpha}\). Such \(M\) exist since these prime powers have least common multiple with logarithm at most \(\pi(z)L=o(\log X)\). For all sufficiently large \(X\) there is a deterministic population of points \(x_p\in G\), one for each \(p\in\mathcal P\), with the following properties.

1. \(x_p\equiv p\bmod M\), and every \(x_p\) has a Type II.2 hit through \(y\).
2. For every \(d\mid H\), \(d\le X^{.4}\), each class modulo \(d\) occurs at most \(O(N/\varphi(d))\) times. For every character \(\chi\) of conductor at most \(X^A\) not dividing \(M\), one has
   \[
   \left|\sum_{p\in\mathcal P}\chi(x_p)\right|\ll_A \sqrt{N\log X}.
   \]
   Characters of conductor dividing \(M\) have exactly their sums on the actual primes.
3. Put \(S_i=N^{-1}\sum_p W_i(x_p)\), without global stopping. For any fixed \(\varepsilon>0\), choose a sufficiently large fixed dyadic \(R_*\). Writing \(i_*\) for the step through \(R_*\), this population can also satisfy
   \[
   S_{i_*}=1+o(1),\qquad S_{\rm fin}\le 1/4,\qquad
   \sum_{i>i_*}(S_i-S_{i-1})^2<\varepsilon .
   \]
   The averaged sum of absolute individual weight changes in every dyadic block \(R<q\le2R\) is \(O((\log R)^3)\).

Thus the population can have tiny accumulated squared increments, ordinary progression upper bounds and exactly the actual prime data on a growing collection of early coordinates, while losing most of its mass. In particular, the signed sum of cross products of increments cannot be neglected. This conclusion also holds if the population is frozen at its first global exit from \([1/2,2]\) after \(i_*\).

## Proof

By [Murakami, Theorem 1.2](https://hexagonmath.org/2612.01937) there is a law \(\nu\le 2U\) on \(G\), with \(U\) uniform, supported on inputs having a Type II.2 hit through \(y\). Its marginal modulo every \(d\mid H\) with \(\log d<cL^4\) is exactly uniform on units, by the character identity in that theorem. In particular this applies to every \(\operatorname{lcm}(d,M)\) with \(d\le X^A\), since \(L^4/\log X\to\infty\).

Independently for each \(p\), draw \(x_p\) from \(\nu\) conditioned on \(x_p\equiv p\bmod M\). This gives property 1. Modulo \(d\le X^A\) dividing \(H\), the conditional law is uniform among the classes agreeing with \(p\) modulo \(g=(d,M)\). Thus each character in property 2 that does not factor modulo \(M\) has mean zero for each draw. Apply Hoeffding's inequality to real and imaginary parts and take a union bound over \(O(X^{2A})\) characters to obtain the sum bound with probability tending to one. For each unit class \(a\bmod d\), the expected population count is
\[
\frac{\varphi(g)}{\varphi(d)}
\#\{p\in\mathcal P:p\equiv a\bmod g\}\ll\frac{N}{\varphi(d)}
\]
by Brun–Titchmarsh, since \(g\le M\le X^{1/10}\). For \(d\le X^{.4}\), \(N/\varphi(d)\gg X^{.6}/\log X\), so a Chernoff bound and union bound over all these classes give the claimed simultaneous upper bounds with probability tending to one.

The average of the \(N\) sampling laws is bounded by \(6U\). Indeed, by Brun–Titchmarsh and the prime number theorem each class modulo \(M\) has at most \(3N/\varphi(M)\) actual primes for large \(X\), whereas the corresponding \(\nu\)-probability is \(1/\varphi(M)\). Thus the average law is at most \(3\nu\le6U\). This comparison works for every nonnegative test of the entire path. All positive final weights must belong to bad paths, by property 1 and the definition of the weighting procedure. Consequently \(\mathbb E S_{\rm fin}\le 6/100\). Beyond the initial step, put
\[
V_i=\frac1N\sum_p|W_i(x_p)-W_{i-1}(x_p)|.
\]
For a single uniform input the expected absolute weight change at prime \(q\) is at most \(2q^{-1/3}\), by (M8) and the mean-one property. Its sum in a block is \(O((\log R)^3)\) by (M3) and the one-path calculation of (M10). Hence \(\mathbb E V_i\le 12q^{-1/3}\), with block sums of expectations \(O((\log R)^3)\).

By (M9), each individual weight is bounded by \(C_0\exp(2B L^3)=X^{o(1)}\). Applying Hoeffding again to the independent draws shows that, with probability tending to one, all \(V_i\) and \(S_{\rm fin}\) are within \(X^{-1/5}\) of their expectations. There are only \(X^{o(1)}\) steps. Thus on this event the block variations satisfy the stated bounds and the maximum \(V_i\) in each block is \(O(R^{-1/3})\). In particular,
\[
\sum_{i>i_*}(S_i-S_{i-1})^2\le\sum_{i>i_*}V_i^2
\ll\sum_{\substack{R\ge R_*\\R\ {\rm dyadic}}}R^{-1/3}(\log R)^3.
\]
Taking \(R_*\) sufficiently large makes this less than \(\varepsilon\). The value \(S_{i_*}\) is exactly the corresponding value for the actual primes once \(z\ge R_*\). It tends to one by the prime number theorem for fixed progressions, since (M4) bounds all moduli used in the finitely many initial blocks independently of \(X\). The assertions hold simultaneously with positive probability, proving existence. After a global freeze the squared sum only decreases and the change from \(S_{i_*}\) to the frozen value has magnitude at least \(1/2-o(1)\). \(\square\)

\clearpage

# Appendix A. Counting and avoiding seven congruence families

This appendix reproduces the auxiliary estimates of Section 2 of *Erdős–Straus solutions in arbitrary intervals* to make the argument in Section 1 self-contained. Appendix B sharpens the estimate on smooth moduli.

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

# Appendix B. A sharp smooth-modulus estimate

In the notation of Appendix A, we prove
\[
 \sum_{P^+(m)\le R}\frac{K(m)W(m)}m\ll (\log(2R))^3 .           \tag{B1}
\]
The constant may depend on the fixed initial cutoff. This also sharpens the smooth-modulus avoidance probability in Appendix A to at least \(\exp(-C(\log R)^3)\), by its same change-of-measure argument.

The proof of (9) applies verbatim with \(W^2\) instead of \(W\), since the new local increments are still \(O(p^{-1/4})\). Thus \(\sum_{m\le T}W(m)^2K(m)\ll T(\log(2T))^2\). It suffices by Cauchy–Schwarz on dyadic blocks to prove
\[
 \sum_{\substack{T/2<m\le T\\P^+(m)\le R}} K(m)
 \ll T(\log(2T))^2 \exp(-c\log T/\log R).                       \tag{B2}
\]
Indeed, after division by the scale \(T\) and halving the exponent, summation over \(T=2^j\) gives (B1).

Assume \(R\) sufficiently large, since the left side of (B1) is increasing in \(R\). We need only consider \(T>R^{100}\) in (B2), by (1) in Appendix A. Put \(\alpha=1/\log R\), and take the multiplicative function \(g(1)=1\), \(g(\ell^j)=\ell^{j\alpha}-\ell^{(j-1)\alpha}\) for primes \(\ell\) and \(j\ge1\). For any fixed \(A>0\),
\[
 \sum_{P^+(D)\le R}\frac{g(D)\tau(D)^A}{D}\ll_A1.               \tag{B3}
\]
For the first powers use \(\sum_{\ell\le R}(\ell^\alpha-1)/\ell\ll\alpha\sum_{\ell\le R}(\log\ell)/\ell\ll1\). The remaining Euler factors are controlled by the convergent sum of higher powers for \(\alpha\le 1/4\).

For an integer \(w>T^{.04}\) supported on primes through \(R\), take an initial product of its prime factors, with repetitions, stopping as soon as it exceeds \(T^{.04}\). The product \(w_0\) is at most \(T^{.05}\). Thus
\[
 \sum_{\substack{D\mid w\\D\le T^{.05}\\P^+(D)\le R}}g(D)
 \ge \sum_{D\mid w_0}g(D)=w_0^\alpha>T^{.04\alpha}.              \tag{B4}
\]
We use this inequality on just one sufficiently long variable of the modulus, or on the entire modulus in II.2. The choice avoids logarithmic losses from coefficients in an auxiliary quadratic polynomial.

## Estimates in boxes

For the families with modulus four times a product of \(j=2,3\) variables, divide them into dyadic boxes of side scales \(U_i\) with \(\prod_i U_i\asymp T\). There are \(O((\log(2T))^{j-1})\) such boxes. In each case we specify a variable \(w\) of scale at least \(T^{.19}\). Every smooth modulus makes it \(R\)-smooth. For any \(D\le T^{.05}\) the contribution in the box subject only to \(D\mid w\) will be
\[
 \ll (T/D)\tau(D)^A (\log(2T))^{3-j}.                          \tag{B5}
\]
Here \(A\) is an absolute constant. Multiplication by \(g(D)\), summation by (B3) and (B4), and summation over the boxes give (B2).

* In I.2 and II.3 choose the longest variable. Counting triples proves (B5).
* In I.4 and II.1 choose the longer of \(a,b\), say \(a\). Write \(a=Du\) and for each \(b\) sum \(\tau(Du+b)\) by [Elsholtz and Tao, Corollary 7.4](https://arxiv.org/abs/1107.1010). The coefficients are bounded by a fixed power of the summation length, and \(\tau((D,b))\le\tau(D)\). This gives (B5).
* In I.1 the summand is \(\tau(4a^2d+1)\). If the scale of \(d\) is at least \(T^{.2}\), choose \(w=d\), write \(d=Du\) and use the same linear estimate at each \(a\). Otherwise choose \(w=a\) and write \(a=Du\). Let \(U\) bound the new variable \(u\) and let \(V\) be the original scale of \(d\), with \(UV\asymp T/D\). Here \(U\gg T^{.75}\). For fixed \(d\) apply Elsholtz and Tao, Theorem 7.1, to \(4D^2du^2+1\). Its coefficients are bounded by a fixed power of \(U\), and the number of roots modulo each prime power is at most two. Its number of roots modulo \(k\) is bounded by \(\rho(d,k)\) of Appendix A. Indeed there are no roots unless \((2Dd,k)=1\), and then replacing \(u\) by \(2Ddu\) gives the square congruence with right-hand side \(-d\). Consequently the box sum is
  \[
    \ll U\sum_{V\le d<2V}\sum_{k\le U}\frac{\rho(d,k)}{k}
    \ll UV\log(2U),
  \]
  by the unshifted rectangle estimate in Appendix A and partial summation. Crucially, \(D\) has disappeared from the root bound.
* In I.3 use the root count \(\rho(d,f)\) in Appendix A. If \(c\) has scale at least \(T^{.2}\), choose \(w=c\) and use the rectangle estimate in \(d,f\). Otherwise if \(f\) has scale at least \(T^{.2}\), choose \(w=f\) and use \(\rho(d,Du)\le\tau(D)\rho(d,u)\) and that same estimate. When both scales are below \(T^{.2}\), the \(d\) scale \(V\) is \(\gg T^{.6}\). Choose \(w=d\). For fixed odd \(f\) the sum of \(\rho(Du,f)\) over \(Du\in[V,2V)\) vanishes if \((D,f)>1\). Otherwise each of the at most \(f\) possible roots specifies one class of \(u\bmod f\), giving \(O(V/D+f)=O(V/D)\). Even \(f\) gives zero by definition. Summing over \(c,f\) gives (B5).

Finally in II.2 write \(m=4adk-1\) and take \(w=m\) in (B4). In each of \(O((\log(2T))^2)\) boxes the longest variable has scale \(\gg T^{1/3}\). For fixed other variables, \(D\mid m\) specifies at most one residue modulo \(D\) for the longest variable. Hence the count is \(O(T/D)\) per box. Equations (B3) and (B4) finish (B2) and the proof. \(\square\)