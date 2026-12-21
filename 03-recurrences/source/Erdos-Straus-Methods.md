# One continued-fraction test for both solution types

The conjecture asks for a decomposition of \(4/n\) into three positive unit fractions for every integer \(n\ge2\). A solution for a prime dividing \(n\) scales to one for \(n\). We give a criterion for individual primes, count the shifts and nonresidue primes forced by a hypothetical failure, and study limits of formulas involving several quadratic forms. The appendix supplies the elementary shift tests used in the counting argument.

**Status.** These are research drafts with internal checks. They leave the universal conjecture open. No claim of priority or external verification is made.

Let \(p\) be prime, \(p\equiv1\pmod4\). This note gives a finite characterization of a solution at \(p\). It combines the direct and inverse residue conditions from [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010) and uses the two ends of a continued fraction. It leaves the question of universal existence open.

For each \(q=4m<2p\) form the following two sets:
\[
\begin{aligned}
 S_1(q)&=\{s:0<s<q/2,\ s\equiv3\bmod4,\ s\mid a+b\text{ for some }ab=m\},\\
 S_2(q)&=\{s:0<s<q/2,\ s\equiv3\bmod4,\ s\mid qa+1\text{ for some }a\mid m\}.
\end{aligned}
\]
All parameters here and below are positive integers. Test the least positive residues
\[
  s_0=(-p)\bmod q,\qquad s_1=(-p^{-1})\bmod q.
\]
They are defined because \(4\mid q<2p\) excludes \(p\mid q\).

**Endpoint criterion.** The equation \(4/p=1/x+1/y+1/z\) has a solution if and only if for some \(q\) one of \(s_0,s_1\) belongs to \(S_1(q)\cup S_2(q)\). More precisely:

| Test | Type produced |
|---|---|
| \(s_0\in S_1(q)\) | II |
| \(s_1\in S_1(q)\) | I |
| \(s_0\in S_2(q)\) or \(s_1\in S_2(q)\) | I |

Here Type I and Type II mean exactly one and exactly two denominators divisible by \(p\), respectively, after normalizing the witnesses as described below.

## Why these are the two endpoints

Use the canonical continued fraction of \(p/q\), with final digit at least 2 and indices starting at 0. If \(s_0<q/2\), the first upper convergent is the integer \(C=\lceil p/q\rceil\) and \(s_0=Cq-p\). Indeed, this inequality is equivalent to a fractional part exceeding \(1/2\), or a digit 1 at index 1. If \(s_1<q/2\), the penultimate convergent is upper and its denominator is \(s_1\). To see this, its denominator \(v\) is strictly less than \(q/2\) by the final-digit convention and \(q\ge4\). The determinant formula gives \(pv\equiv-1\bmod q\) for an upper penultimate convergent and \(pv\equiv1\bmod q\) for a lower one. In the second case \(s_1=q-v>q/2\). This argument also applies when \(p/q<1\). Either test can be implemented directly by modular arithmetic.

## From a hit to a solution

The two parameter identities are
\[
\begin{array}{lll}
 {\rm I}:&4abcd=p(a+b)+c,&(x,y,z)=(pabd,acd,bcd),\\
 {\rm II}:&4abcd=pc+a+b,&(x,y,z)=(abd,pacd,pbcd).
\end{array}
\]
Either identity gives the required sum by clearing denominators.

* For \(s=s_0\in S_1(q)\), take \(ab=m,\ c=(a+b)/s,\ d=(p+s)/q\). This gives II.
* For \(s=s_1\in S_1(q)\), take \(ab=m,\ c=(a+b)/s,\ d=(ps+1)/q\). This gives I.
* For \(s\in S_2(q)\), choose \(a\mid m\) as in the test, and set \(d=m/a\). Take \(f=s\) in the direct case and \(f=(qa+1)/s\) in the inverse case. In both cases \(f\equiv-p\bmod q\) and \(f\mid qa+1\). Thus
  \[
   c=(p+f)/q,\qquad b=(pa+c)/f
  \]
  are integers. In fact \(q(pa+c)=p(qa+1)+f\), and \((q,f)=1\). Substitution gives I.

For II, \(p\) cannot divide \(abd\) because then all three denominators would be divisible by \(p\), with sum of reciprocals at most \(3/p\). For I with \(p\mid c\), both \(acd,bcd\) would also be divisible by \(p\), again impossible. In the \(S_1\) construction of I, \(p\nmid ab\) since \(ab=m<p\) and \(p\nmid d\) from \(qd=ps+1\). In the \(S_2\) construction, \(p\nmid ad\) since \(ad=m<p\) and \(bf=pa+c\) gives \(p\nmid b\). Thus the asserted types hold.

## From any solution back to a hit

At least one denominator is divisible by \(p\), by clearing denominators. Not all three are, by the preceding size bound. Divide the one or two such denominators by \(p\), and label the resulting three numbers in the order indicated by I or II. Remove their common gcd \(d\), leaving \(A,B,C\). They satisfy
\[
 4dABC=BC+pAC+pAB\quad\text{or}\quad
 4dABC=pBC+AC+AB.
\]
In the first case \(p\nmid BC\), and in the second \(p\nmid A\). In either case each of \(A,B,C\) divides the product of the other two. For each prime factor, the minimum of its three valuations is zero and the remaining two valuations must agree. Hence \(A=ab,\ B=ac,\ C=bc\) with pairwise coprime \(a,b,c\), giving the indicated identity after cancellation.

For II put \(s=(a+b)/c=4abd-p\), \(q=4ab\). We have \(s\equiv3\bmod4\) and \(s\le a+b\le2ab=q/2\), strictly at the last comparison since \(s\) is odd. As \(p=qd-s>q/2\), the direct \(S_1\) test succeeds.

For I exchange \(a,b\) if necessary to have \(a\le b\). Set
\[
 e=(a+b)/c,\qquad f=4acd-p,\qquad q=4ad.
\]
Indeed \(c\mid a+b\) since \(p\nmid c\), and \(bf=pa+c>0\). We have
\[
 pe+1=qb,\quad f\equiv-p\bmod q,\quad
 ef=qa+1.
\]
In particular \(e\equiv-p^{-1}\bmod q\). Also \(q=(pe+1)/b\le2p+1\), so \(q<2p\) since \(4\mid q\) and \(p\) is odd. Now \(a\le q/4\) gives \(ef\le q^2/4+1\). Both factors are odd and \(q/2\) is even, so at least one is less than \(q/2\). That factor is exactly \(s_0\) or \(s_1\) and gives an \(S_2\) hit. This proves the criterion.

## An obstruction to a symmetric descent

For \(t\equiv3\bmod4\) set \(A_t=(p+t)/4\), \(B_t=(pt+1)/4\). One way to mix the types is to choose \(u\mid A_t,\ v\mid B_t\) with \(t\mid u+v\), and set
\[
 d=B_t/v,\qquad r=(4ud+1)/t.
\]
Writing \(k=(u+v)/t\) gives \(r=4kd-p\), so \(r\) is a positive integer congruent to 3 modulo 4 and \(A_r=kd\). Moreover
\[
 B_r=u\ell,\qquad \ell=r(A_t/u)-d
\]
by expanding \(rt=4ud+1\). Thus \(r\mid d+\ell\) and the map \((t,u,v)\mapsto(r,d,\ell)\) is an involution. If \(t=r\), then \(u,d\mid A_t\) and \(4ud+1=t^2\). Writing \(X=A_t\), this gives \(D=ud\mid X^2\) with \(4D\equiv-1\bmod t\). The identity
\[
 (ty-pX)(tz-pX)=(pX)^2
\]
then produces the remaining two denominators by taking the factors to be \(p^2D\) and \(X^2/D\). Indeed each is \(-pX\bmod t\) since \(p\equiv4X\bmod t\) and \(4D\equiv-1\bmod t\).

The fixed points cannot settle the difficult case \(p\equiv1\bmod8\) with no prime divisor of \(p+1\) congruent to \(3\bmod4\). If \(t\equiv3\bmod8\), then \(A_t\) is odd but \((t^2-1)/4=ud\) is even. If \(t\equiv7\bmod8\), the number \((t-1)/2\equiv3\bmod4\) has a prime divisor \(l\equiv3\bmod4\). This prime divides \(A_t^2\), hence divides \(p+t\) and then \(p+1\), a contradiction. Consequently the involution alone does not force a hit. The endpoint criterion still requires an existence argument as \(q\) varies.

## Why retain both ends

For each of the four tests there is a prime at which that test is the only success at the **first** successful modulus in increasing order. These small witnesses can be checked by **python3 check_endpoints.py**.

| \(p\) | First \(q\) | \(s_0\) | \(s_1\) | Only success at \(q\) |
|---:|---:|---:|---:|---|
| 409 | 52 | 7 | 15 | \(s_0\in S_1\) |
| 2521 | 116 | 31 | 15 | \(s_1\in S_1\) |
| 112921 | 748 | 27 | 471 | \(s_0\in S_2\) |
| 384001 | 748 | 471 | 27 | \(s_1\in S_2\) |

Each witness gives infinitely many primes with that same first success. Take the progression of the displayed prime modulo \(\operatorname{lcm}(4,8,\ldots,q)\), primitive because the prime exceeds \(q\), and apply Dirichlet's theorem. These examples only distinguish the tests in the indicated search order.

For the last two rows, \(748=4\cdot11\cdot17\) and \(748\cdot17+1=27\cdot471\). The continued fractions are respectively \([150;1,26,1,2,2,1,2]\) and \([513;2,1,2,2,1,27]\). Interchanging the factors \(27,471\) interchanges the direct and inverse tests.

## A check of the endpoint implementation

The program **construct.py** searches in increasing order of \(q\). At a tie it checks the direct residue first, and within either residue it checks \(S_1\) first. It verifies the integer identity and the asserted divisibility pattern. Among all 78,498 primes through \(10^6\), 39,323 used the elementary cases \(2\) or \(3\bmod4\). For the rest, the numbers of first successes in the direct \(S_1\), direct \(S_2\), inverse \(S_1\), and inverse \(S_2\) branches were 32,068, 6,612, 494 and 1 respectively. The largest first modulus was 1,840, first attained at 830,041. The tests are a check of this implementation and supply no general bound on the first hit beyond the conditional criterion.

For one example of the limitations of the shift tests, consider the prime
\[
 p=23453015041=2\cdot108289^2-1,\qquad
 (p+5)/2=3\cdot1451\cdot2693891.
\]
Both factors after 3 are \(11\bmod40\). Although the complementary divisor to 1451 is \(13\bmod20\), multiplying that divisor by 3 does not give another divisor of \((p+5)/2\), since the single factor of 3 was already used. Thus this route to a \(19\bmod20\) divisor fails. The inverse \(S_1\) test nevertheless succeeds at \(q=356\), giving denominators
\[
 5929133016,\quad 527692838424,\quad 2062664679431009122564 .
\]

\clearpage

# How many rational shifts must involve the least nonresidue?

Let \(p\) be a hypothetical prime counterexample to Erdős–Straus. Write \(\chi(n)=(n/p)\) and let \(r\) be the least positive quadratic nonresidue modulo \(p\). It is prime by multiplicativity. A rational shift \(b/a\) here means the integer \(ap+b\), where \(a,b\) are positive and coprime. Define
\[
 \mathcal V=\{(a,b):1\le a,b<r,\ (a,b)=1,\ r\mid ap+b\}.
\]

**Theorem.** There are at least \((8r+7)/15\) pairs in \(\mathcal V\). For each of these pairs there is a nonresidue prime \(s\) dividing \((ap+b)/r\), and the sets of possible primes for different pairs are disjoint. Thus \(r\) shares a rational shift with at least \((8r-8)/15\) **distinct larger** nonresidue primes \(s<p\).

The exact constant here comes from the slope 5 and its reciprocal. The direct count in that case can meet equality as a function of the slope and \(r\). This makes no assertion that any counterexample exists.

## What happens to the prime factors

For each pair put \(n=(ap+b)/r\). Since \(a,b<r<p\), we have \(0<n<p\) and
\[
 \chi(n)=\chi(b)\chi(r)=-1.
\]
Some nonresidue prime \(s\ge r\) therefore divides \(n\) to odd exponent. If \(n'\) comes from a distinct pair, then
\[
 0<|an'-a'n|=|ab'-a'b|/r<r .
\]
This proves disjointness. At most one pair can use \(s=r\).

Order the pairs by increasing \(b/a\). For consecutive pairs one has the exact identities
\[
 ab'-a'b=r,\qquad an'-a'n=1,\qquad b'n-bn'=p.
\]
Indeed the lattice of all integer pairs with \(b\equiv-pa\pmod r\) has covolume \(r\). The two vectors are primitive in this lattice. The triangle they span with the origin contains no other lattice point. Such a point would reduce to a primitive direction between them, unless it was on a radial side, where primitivity already excludes it. Reduction stays in the lattice since both coordinates are positive and less than \(r\). Pick's theorem in a lattice basis gives the first equality. Substitution gives the other two.

There is also a sign constraint on repeated incidences. Regard the nonresidue primes as vertices, and the primitive labels \((a,b)\) with \(1\le a,b<r\) as the other vertices in a bipartite graph. Join a label to every nonresidue prime \(q\mid ap+b\). Reciprocity gives \((-ab/q)=-1\) at each incidence. If two different labels meet at \(q\), then \(q\mid ab'-a'b\). The cofactor has absolute value below \(r\). Consequently
\[
 \chi(ab'-a'b)=-1,
 \qquad
 \chi(b'/a'-b/a)=-1,
\]
where the last ratios are in the prime field. In particular two different labels cannot share two vertices, so there are no four-cycles. Every prime vertex on any cycle is smaller than \(r^2\). The labels \((a,b)\) and \((b,a)\) cannot meet at a nonresidue prime either. If distinct and sharing \(q\), then \(q\mid a^2-b^2\), so \(q\mid a+b\) and \(p\equiv1\pmod q\), contradicting reciprocity. These restrictions leave open longer cycles and branches that end at a prime with just one incident label.

## Restrictions on the slope

We recall the reductions used below. The elementary classes give \(p\equiv1\pmod{24}\). For example primes \(3\bmod4\) have the two-term solution based on \((p+1)/4\), with either term split in half. For \(p\equiv5\pmod8\), take \(x=(p+3)/4\) and use the denominators \(x,px/2,px\). If \(p\equiv2\pmod3\), use the divisor 3 of \(p+1\) as in the next test. The prime 2 is immediate.

For a positive integer \(j\), no divisor \(q\) of either \(p+j\) or \(jp+1\) can satisfy \(q\equiv-1\) or \(-p\pmod{4j}\). For the first congruence take \(m=(q+1)/(4j)\), choose \((a,c)=(j,1)\) or \((1,j)\), respectively, and put \(b=(pc+a)/q\). Then \(4mabc=pc+a+b\) gives denominators \(mab,pmac,pmbc\). For the second congruence take \(m=(p+q)/(4j)\), interchange the choices of \((a,c)\), and put \(b=(pa+c)/q\). Then \(4mabc=p(a+b)+c\) gives denominators \(pmab,mac,mbc\).

All prime factors of \(p+j\) and \(jp+1\) for \(j=1,2,3,4,7,8,15\) must be residues modulo \(p\). The last three cases are proved in the two-sided shift argument in the appendix. For the first four, an odd nonresidue factor \(q\) would have \((-j/q)=-1\) by reciprocity.
* For \(j=1\) this gives \(q\equiv3\pmod4\), already excluded. For \(j=4\) it gives the same congruence. Put \(h=(q+1)/4\). In the first denominator identity above take \(m=1\), with \((a,c)=(1,h)\) if \(q\mid p+4\) and \((h,1)\) if \(q\mid4p+1\). In each case \(4(pc+a)\equiv0\pmod q\).
* For \(j=2\) the factor is \(5\) or \(7\bmod8\). Both numbers are \(3\bmod8\), so either the factor or its complement is \(7\bmod8\), excluded by the first congruence test.
* For \(j=3\) the factor is \(2\bmod3\), and the ratio \(q/1\) of divisors of \((p+3)/4\) or \((3p+1)/4\) is \(-1\bmod3\). The first and third divisor constructions of the two-sided shift argument apply verbatim at modulus 3.

It follows that \(r\ge11\). In fact 2 is a residue, as is 3. If 5 were a nonresidue, \(-p\bmod5\) would be 2 or 3. If 7 were a nonresidue, \(-p\bmod7\) would be 1, 2 or 4. Each possibility contradicts the shifts just proved. Thus also \(p\equiv1\) or \(49\pmod{120}\).

Let \(t=-p\bmod r\). Then \((-t/r)=-1\). The count of \(\mathcal V\) is invariant under \(t\mapsto t^{-1}\) by exchanging the two coordinates. Neither slope can equal any of \(1,2,3,4,7,8,15\bmod r\).

Two more facts about small slopes will be useful.

* If either slope equals \(6\bmod r\), then \(r\not\equiv17,23\pmod{24}\). Indeed both \(p+6\) and \(6p+1\) are \(7\bmod{24}\), so \(r\) or the complementary factor would be \(23\bmod{24}\).
* If either equals \(5\bmod r\), then \(r\equiv11\pmod{20}\). To see this, put \(N=(p+5)/2\) or \((5p+1)/2\), as appropriate. The classes with \((-5/r)=-1\) are \(11,13,17,19\bmod20\). No divisor of \(N\) can be \(19\) or \(-p\bmod20\). When \(p\equiv49\bmod120\), the forbidden classes are 19 and 11 and \(N\equiv7\) or \(3\bmod20\). Complementary divisors exclude 13 and 17 as well. For \(p\equiv1\bmod120\) both choices give \(N\equiv3\bmod20\). A factor 17 has forbidden complement 19, and a prime factor 13 modulo 20 combines with the separate factor 3 of \(N\) to give 19 modulo 20.

In the last case count at \(t=5\). For each \(1\le a<r\), write \(b=5a-kr\) with \(1\le b<r\). The term \(k=0\) contributes only \(a=1\). For \(k=1,2,3,4\) count the integers coprime to \(k\) in \((kr/5,(k+1)r/5)\). Increasing \(r\) by 60 adds \(12+6+8+6=32\) to the count. The base values at \(r=11,31\) are 7 and 17. Since these are the only possible prime classes modulo 60, the counts are \((8r+17)/15\) and \((8r+7)/15\), respectively.

## Counting the other slopes

Write \(H=\lfloor\sqrt r\rfloor\). Mapping \(0\le a,b\le H\) to \(b-ta\pmod r\) gives a collision. Taking the difference and cancelling its common divisor gives a lattice vector with both coordinates nonzero and at most \(H\) in absolute value. Reversing signs and exchanging coordinates if needed, write it as \((c,\sigma d)\) with \(1\le d\le c\le H\), \((c,d)=1\), \(\sigma=\pm1\). Thus \(t=\sigma d/c\bmod r\) after the possible exchange.

Group the points of the open square \((0,r)^2\) by the integer
\[
 k=(cb-\sigma da)/r.
\]
Every integral point on one of these lines belongs to the lattice. On the line with \(k=0\) there is exactly one primitive point for \(\sigma=1\) and none for \(\sigma=-1\). For \(k\ne0\), choose integers \(U,V\) with \(Uc+V\sigma d=1\). The change of coordinates \((a,b)\mapsto (Ua+Vb,cb-\sigma da)\) is unimodular. The first coordinate ranges over an open interval of length \(L_k\), with its integers indexing the lattice points on the line. Primitivity is equivalent to this coordinate being coprime to \(|k|\), since the prime \(r\) cannot divide both coordinates of a point in the square.

For \(\sigma=1\), \(L_k/r\) is the number of pairs \(0\le i<c,0\le j<d\) with \(i-j=k\), divided by \(cd\). For \(\sigma=-1\) use \(i+j+1=k\) instead. Indeed, after scaling by \(r\), use \(x=da/r\). Its range is \((0,d)\) intersected with \((-k,c-k)\) in the positive case, or \((k-c,k)\) in the negative case. The lengths of these intersections are precisely the indicated pair counts. A unit step of the unimodular first coordinate changes \(x\) by \(cd/r\).

Put \(f(n)=\varphi(n)/n\) for \(n>0\), \(f(0)=0\), and \(T(n)=\sum_{k=1}^{n-1}(n-k)f(k)\) for \(n\ge0\). The sum of the expected counts \(L_k f(|k|)\) is \(rD\), where the pair counts give
\[
 D=\begin{cases}
 [T(c)-T(c-d)+T(d)]/(cd),&\sigma=1,\\
 [T(c+d)-T(c)-T(d)]/(cd),&\sigma=-1.
 \end{cases}
\]
These are deterministic estimates of lengths times densities.

For \(c\ge500\), fix \(j\) and sum over \(i\). The arguments before taking absolute values form an interval of \(c\) integers bounded in magnitude by \(2c\). For each \(m\le2c\) the number of nonzero multiples in the interval differs from \(c/m\) by at most 2. By \(f(n)=\sum_{m\mid n}\mu(m)/m\) for \(n>0\), the sum over that interval is at least
\[
 c\cdot6/\pi^2 - 2\log(2c)-3.
\]
Here the omitted tail of \(c\sum\mu(m)/m^2\) costs at most \(1/2\). On a nonzero line, counting multiples by the same inversion shows the actual primitive count differs from \(L_k f(|k|)\) by at most \(\tau(|k|)\), since an open interval of length \(L\) has an integer count within 1 of \(L\). The sum of these errors is at most \(2c(1+\log(2c))\), by divisor summation over the two signs up to \(c\) or one sign up to \(2c\). As \(r>c^2\),
\[
 |\mathcal V|/r\ge6/\pi^2-[4\log(2c)+5]/c>0.54
 \qquad(c\ge500).
\]
This suffices for the claimed bound.

## Finite verification

The accompanying **check-graph.py** uses exact rational arithmetic. For each \(1\le k<1000\) let \(E_k\) be \(f(k)\) plus the range of the prefix sums of
\[
 \mathbf{1}_{(i,k)=1}-f(k),\qquad 0\le i<k .
\]
The sum over a full period is zero, so that range bounds the discrepancy on any consecutive block of integers. The added \(f(k)\) allows for the error in the length of the open interval. Put \(E(n)=\sum_{k=1}^n E_k\). We have
\[
 |\mathcal V|\ge rD-L,\qquad
 L=\begin{cases}
 E(c-1)+E(d-1)-1,&\sigma=1,\\
 E(c+d-1),&\sigma=-1.
 \end{cases}
\]
The subtraction of 1 accounts for the primitive point at \(k=0\).

For all coprime \(1\le d\le c<500\), both signs, skip only the positive cases \(d=1,c\le5\) already addressed. The checker finds \(D>8/15\) in every remaining row. Thus only primes
\[
 c^2<r\le(L+7/15)/(D-8/15)
\]
could still need direct counts. There are 634 rows with an integer in the range, the largest upper cutoff rounded down is 2414, and 8520 cases remain after the slope exclusions and primality check. The program counts the primitive pairs directly for each such case. All pass.

## Expansion in the directed graph

There is a way to continue the search even from primes above \(r^2\). Enlarge the range of the first coordinate separately at every vertex.

Put \(H=r-1\). The vertices are the nonresidue primes \(q<p\). For every \(1\le b\le H\) take \(1\le a<q\) with \(ap+b\equiv0\pmod q\), retaining the label \((a,b)\) only if \((a,b)=1\). Draw an edge \(q\to s\) for every nonresidue prime factor \(s\) of \((ap+b)/q\), with that label. The quotient is strictly below \(p\) and a nonresidue, so every retained label produces an edge.

If two directed edges have the same two endpoints in either order, then their labels are equal. Indeed for \(q\ne s\) the determinant of the labels is divisible by \(qs\) and has absolute value less than \(\max(q,s)r\le qs\). For loops at \(q\), use divisibility by \(q^2\). The determinant therefore vanishes and primitivity forces equality.

For any edge \(q\to s\) of label \((a,b)\) with \(s>a\), the reverse edge also exists, since the same label is available at \(s\). Every nonreciprocal edge therefore strictly decreases the prime. On any directed cycle on which \(b\) is constant, the first coordinate is also constant. Indeed the next first coordinate is the least positive residue of \(a\bmod s\), hence cannot increase. This leaves mixed cycles, which can regain height along reciprocal edges.

**Two-step bound.** The number of distinct ordered triples of pairwise different vertices \((r,s,u)\) with edges \(r\to s\to u\) is at least
\[
 \frac{17}{120} r^2-O(r^{3/2}\log(2r)).
\]
The constant in the error is absolute. The count concerns paths. The final vertices need not all be different.

### A uniform count on a narrow strip

For \(0<\alpha<1\), put
\[
 W_H(\alpha)=\#\{1\le b\le H:\gcd(b,\lfloor\alpha b\rfloor)=1\}.
\]
We claim that uniformly for \(2/H\le\alpha<1\),
\[
 W_H(\alpha)\ge H/2-O(\sqrt H\log(2H)). \tag{1}
\]
To prove this, use the pigeonhole principle on the fractional parts of \(j\alpha\) for \(0\le j\le\lfloor\sqrt H\rfloor\). It gives coprime integers \(c,d\), with \(1\le d\le\sqrt H\), \(0\le c\le d\), \(|d\alpha-c|\le 1/\lfloor\sqrt H\rfloor\). Set \(V=H(d\alpha-c)\), so \(|V|\le2\sqrt H\).

Count primitive integer pairs \((b,j)\) with \(0<b\le H\) and \(0\le\alpha b-j<1\). With \(m=cb-dj\), the latter condition becomes
\[
 0\le m+V b/H<d.
\]
Extend \((c,-d)\) to a unimodular change of coordinates. A unit step along a line of fixed \(m\) changes \(b\) by \(d\) in absolute value. For \(m\ne0\), primitivity requires the other coordinate to be coprime to \(m\). As above, the count on a line differs from its length in these coordinates times \(f(|m|)\) by at most \(\tau(|m|)\). Ignore the nonnegative contribution of \(m=0\). Since \(|m|\le3\sqrt H\), divisor summation bounds the total error by \(O(\sqrt H\log(2H))\). The main term divided by \(H\) is
\[
 \frac1d\int_0^1
 \sum_{m\in\mathbb Z:\,0\le m+Vx<d} f(|m|)\,dx. \tag{2}
\]

For positive integral \(V=l\), this is the average of \(f(|i-j|)\) over \(0\le i<d,0\le j<l\). For negative integral \(V=-l\), it is the average of \(f(i+j+1)\) on the same box. These are exactly the two expressions for \(D\) used above with box sides \(d,l\), in either order. Both are at least \(1/2\), except for the difference case with \(d=l=1\). Indeed, for longer side \(C\ge200\), the interval estimate above gives at least \(6/\pi^2-(2\log(2C)+3)/C>1/2\). For smaller boxes the checker tests all 19900 pairs of side lengths, now without requiring coprimality.

For nonintegral \(|V|\), the integrand after substituting \(y=|V|x\) is constant on each open interval between successive integers. Therefore (2) lies between the averages for \(\lfloor|V|\rfloor\) and \(\lceil|V|\rceil\) when the former is positive. For \(0<|V|<1\) it is the average for 1 with the same sign. If \(V=0\), then \(d\ge2\) and the expression is the difference average with sides \(d,1\). The exceptional box cannot enter these estimates, since \(d=1\) and \(V>0\) imply \(c=0\) and \(V=H\alpha\ge2\). This proves (1).

### Counting the second steps

At each vertex \(q\), write \(A_q\) for the representative of \(-p^{-1}\bmod q\) in \([1,q)\), and \(\alpha_q=A_q/q\). The first coordinate for a given \(b\) is
\[
 a=bA_q-q\lfloor b\alpha_q\rfloor .
\]
As \(b<q\), the number of retained labels at \(q\) is exactly \(W_H(\alpha_q)\).

From the first theorem there are at least \(8H/15+1\) labels at \(r\), all with distinct second coordinates. Choose one neighbor \(s\) per label. Drop the possible loop at \(r\) and the possible label with \(b=1\). For each remaining label, the chosen neighbor \(s>r\) has the same label available in reverse. Since \(b>1\), primitivity implies \(\lfloor b\alpha_s\rfloor\ge1\) and hence \(\alpha_s\ge1/b\).

If \(\alpha_s\ge2/H\), apply (1). Otherwise each integer \(b'\in[b,H]\) has \(\lfloor b'\alpha_s\rfloor=1\), giving at least \(H-b+1\) retained labels. Thus in both cases there are at least
\[
 \min(H/2,H-b)-O(\sqrt H\log(2H))
\]
choices of a next vertex distinct from \(r,s\). Here the possible loop and the return to \(r\) cost at most two labels by uniqueness. The intermediate vertices are distinct by the first theorem. The sum of \(\min(H/2,H-b)\) over at least \(8H/15-1\) distinct choices of \(b\) is minimized by taking the largest available \(b\)'s. The last half contributes \(H^2/8-O(H)\), and the rest contributes at least \(H^2/60-O(H)\). This gives the stated bound.

## What remains open

These arguments force many distinct rational shifts and a quadratic number of directed paths. They do not imply that even one divisor along those paths meets the two required congruence tests. Equally, the descent of the first coordinate on paths of fixed second coordinate permits repeated labels in reciprocal blocks. A contradiction from those blocks or from mixed cycles is missing.

\clearpage

# A weighted refinement of the two-step count

Use the notation and directed graph in Section 2. The argument below improves the number of ordered triples of pairwise different vertices \((r,s,u)\) with \(r\to s\to u\) to
\[
 \frac{79}{400}r^2-O(r).
\]
It counts distinct paths, allowing different paths to have the same final vertex. All implicit constants are absolute.

## Counting the second edges

First the strip estimate there can be sharpened to
\[
 W_H(\alpha)\ge H/2-O(1)
 \quad (2/H\le\alpha<1).
\]
Use the same \(c,d,V\) from the strip proof. If \(\max(d,|V|)<201\), the sum of the divisor errors over \(|m|\le d+|V|\) is bounded absolutely, and the main density is at least \(1/2\) as proved there. Otherwise every box entering the interpolation has longer side at least 200. Its density is at least
\[
 6/\pi^2-(2\log(2C)+3)/C>0.53
\]
for longer side \(C\ge200\). The gap from \(1/2\) absorbs the uniform divisor error \(O(\sqrt H\log(2H))\) up to an absolute constant, since \(0.03H-C'\sqrt H\log(2H)\) is bounded below for fixed \(C'\).

Write \(w(y)=\min(1/2,1-y)\) for \(0\le y\le1\). For each initial label \((a,b)\in\mathcal V\), choose one neighbor \(s\). As before, discard at most two labels for \(s=r\) and \(b=1\). The reverse label at \(s\) gives \(\alpha_s\ge1/b\). The sharpened estimate, or the direct count for \(\alpha_s<2/H\), yields at least \(r w(b/r)-O(1)\) choices of the final vertex distinct from \(r,s\). There are fewer than \(r\) labels and different labels give different neighbors. It remains to show
\[
 \sum_{(a,b)\in\mathcal V}w(b/r)\ge(79/400)r-O(1).
\]

## Weighting the original lattice

Take a primitive lattice vector \((c,\sigma d)\) from the original pigeonhole argument, with \(c,d>0\) and \(\sigma=\pm1\). Keep the original coordinate order, so either \(c\) or \(d\) may be larger. Put \(C=\max(c,d)<\sqrt r\). On \(cb-\sigma da=kr\), the step of \(b/r\) is \(d/r\) in absolute value. For \(k\ne0\) the weighted count equals the line integral of \(w(y)\) over the allowed range of \(y=b/r\), multiplied by \((r/d) f(|k|)\), with error at most \(\tau(|k|)\). Indeed
\[
 w(y)=\int_0^{1/2}\mathbf{1}_{y<1-z}\,dz
\]
and the same interval error established for the unweighted estimate applies after each truncation. Drop the possible contribution at \(k=0\).

When \(i<cy<i+1\), the allowed values of \(k\) are \(i-j\) for \(0\le j<d\) if \(\sigma=1\), and \(i+j+1\) for \(0\le j<d\) if \(\sigma=-1\). Thus the sum is bounded below by
\[
 rJ-O(C\log(2C)),\qquad
 J=\frac1d\sum_{i=0}^{c-1}w_i\sum_{j=0}^{d-1}
 \begin{cases}
 f(|i-j|),&\sigma=1,\\
 f(i+j+1),&\sigma=-1,
 \end{cases}
 \quad
 w_i=\int_{i/c}^{(i+1)/c}w(y)\,dy.
\]
As before, \(f(0)=0\), \(f(k)=\varphi(k)/k\) for \(k\ge1\).

If \(C\ge300\) then \(J>1/5\). For \(d\ge c\), use the interval estimate on each inner sum and \(\sum_i w_i=3/8\), obtaining
\[
 J\ge\tfrac38\left(6/\pi^2-(2\log(2C)+3)/C\right).
\]
For \(c>d\), hold \(j\) fixed. Each prefix of \(h\) consecutive terms starting at \(i=0\) has sum at least \(6h/\pi^2-2\log(2C)-3\) by the same interval estimate. Partial summation against the decreasing \(w_i\), with \(w_0\le1/(2C)\), gives
\[
 J\ge \tfrac38\cdot6/\pi^2-\frac{2\log(2C)+3}{2C}>1/5.
\]
The fixed margin \(1/5-79/400=1/400\) absorbs the error up to an absolute constant since \(C<\sqrt r\).

If \(C<300\) then the error is bounded absolutely. For positive sign with one side 1 omit the cases whose larger side is \(1,2,3,4,7,8,15\), by the slope exclusions already proved. The accompanying integer checker **check-weighted.py** verifies all 109257 remaining signed coprime pairs, using the exact formula
\[
 8c^2 w_i=4c+\max(0,2i-c)^2-\max(0,2i+2-c)^2.
\]
It finds \(J\ge79/400\), with equality only at \((c,d,\sigma)=(5,1,1)\). This completes the weighted estimate. The equality concerns the box average. It does not imply equality in the path count.

\clearpage

# Joint quadratic representations and algebraic formulas

The numbered parts and references to them in this chapter are local to the chapter.

The two representations
\[
p=a^2+b^2=c^2+2d^2
\]
are simultaneously available for every prime \(p\equiv1\pmod8\). Even using all four coordinates together and allowing any sign, any ordering and an arbitrary choice of branches, finitely many algebraic formulas for the three denominators miss a positive proportion of primes in this progression. We give a more general statement including real quadratic fields. This is a limitation on a method of proof. None of the primes proved to be missed is asserted to be a counterexample to Erdős–Straus.

## Statement

Fix finitely many integral binary quadratic forms \(A_i x^2+B_i xy+C_i y^2\) with nonsquare discriminants \(\Delta_i\). A recipe may use the prime \(p\) and integral coordinates of a representation of \(p\) by any or all of the forms. It specifies each denominator by a fixed polynomial equation in that denominator, with polynomial coefficients over \(\mathbb Q\) in the inputs. The specialized equation must be a **nonzero polynomial** in the denominator. Any root is allowed. This includes rational functions wherever defined. Success requires three positive integer values satisfying
\[
\frac4p=\frac1{x_1}+\frac1{x_2}+\frac1{x_3}. \tag{1}
\]
Allow a fixed finite list of recipes, arbitrary choices of representations, and arbitrary selection of a successful recipe if one exists.

**Theorem.** In each recipe suppose that the positive discriminants used give pairwise distinct real quadratic fields. There is no restriction on repetitions among negative discriminants. For every fixed positive integer \(L\), the number of primes up to \(X\) congruent to \(1\bmod L\) missed by the entire list is \(\gg X/\log X\) as \(X\to\infty\), with the constant depending on the list and \(L\).

If all representations satisfy \(\max(|x|,|y|)\le C\sqrt p\) for a fixed \(C\), the same result holds without the distinctness requirement. This bounded version already covers all positive definite forms. Its proof ends in part 2.

The distinctness requirement can also be dropped for arbitrary representations if the formulas themselves are polynomials over \(\mathbb Q\), as shown in part 7.

A form may fail to represent some primes at all. For the two forms in the opening example, take \(L=8\). Both representations then exist by the classical binary quadratic form criteria for primes. More generally one may include standard principal norm forms of any finite family of imaginary quadratic fields. All the primes constructed below have such representations.

## 1. A common prime generator

Let \(K\) be the compositum of \(\mathbb Q(i)\) and all \(K_j=\mathbb Q(\sqrt{\Delta_j})\). Fix an integral basis identifying \(\mathcal O_K\) with \(\mathbb Z^n\), where \(n=[K:\mathbb Q]\). Let \(P(t)\) denote the absolute field norm polynomial in these coordinates. Since \(K\) is totally imaginary, the real locus
\[
U=\{t:P(t)>0\}\simeq (\mathbb C^\times)^{n/2}
\]
is connected.

For any fixed positive integer \(M\), consider prime elements \(\alpha\equiv1\bmod M\mathcal O_K\) with all complex embedding absolute values in \((R/2,R)\). Mitsui's prime number theorem gives \(\gg_M R^n/\log R\) such elements. Indeed, one can use a product of small open disks inside those annuli and the theorem for convex sets, or inclusion-exclusion of concentric product disks in Mitsui's original version. Each prime ideal has \(O_K(1)\) generators in this region, since the ratios are units with all conjugates bounded by 2. Prime ideals of residue degree at least two account for \(O_K(R^{n/2})\) ideals, and each rational prime lies under at most \(n\) prime ideals. Thus we get \(\gg_M X/\log X\) distinct rational primes
\[
p=P(\alpha)\in(X/2^n,X),\qquad X=R^n.
\]
They satisfy \(p\equiv1\bmod M\). Coordinates of \(\alpha\) have size \(O_K(R)\). The modulus \(M\) will be fixed later. All bounds on the shapes of generators and the finite lists below are independent of it.

For each field \(K_j\) set \(\pi_j=N_{K/K_j}(\alpha)\). It has rational norm \(p\), and both of its conjugates have absolute values comparable to \(\sqrt p\), with constants depending only on \(K\). Its coordinates are fixed polynomials over \(\mathbb Q\) in the coordinates of \(\alpha\).

Consider a representation by \(A x^2+Bxy+Cy^2\) of discriminant \(\Delta\). We have \(A\ne0\), and
\[
\beta=2Ax+(B+\sqrt\Delta)y\in\mathcal O_{K_j},\qquad
N_{K_j/\mathbb Q}(\beta)=4Ap.
\]
Outside finitely many ramified primes and divisors of \(4A\), exactly one of the prime ideals \((\pi_j),(\bar\pi_j)\) divides \((\beta)\). Consequently
\[
\beta=\gamma\pi_j\quad\text{or}\quad \gamma\bar\pi_j,
\qquad \gamma\in\mathcal O_{K_j},\quad N_{K_j/\mathbb Q}(\gamma)=4A. \tag{2}
\]
The coordinates \(x,y\) are recovered by fixed rational linear operations on the coordinates of \(\beta\). For bounded representations both conjugates of \(\gamma\) are bounded independently of \(p\), giving only finitely many possibilities because the ring of integers is a lattice.

## 2. Proof for bounded representations

Substitute (2) with all the finite choices and \(p=P(t)\) into each denominator equation. This gives finitely many polynomials in \(T\) over \(\mathbb Q[t]\), for \(t\) in the integral basis coordinates. A zero polynomial after substitution gives no allowable choice. Factor the other equations over \(\mathbb Q(t)\). The zeros of nonzero leading coefficients and of denominators used in the factorizations occupy \(O(R^{n-1})\) points in the coordinate box by the elementary bound for zeros of a fixed polynomial.

* Each irreducible factor of degree at least two in \(T\) has a rational root on at most \(O(R^{n-1/2}\log R)\) inputs. This is integral quantitative Hilbert irreducibility, for example Zywina [2, Theorem 1.2]. Exclude the discriminant locus first. A rational root forces the specialization group to be intransitive.
* A linear factor gives a rational function. If its reduced denominator is nonconstant, integrality occurs at \(O_\varepsilon(R^{n-1+\varepsilon})\) inputs. Write the function as \(A/B\) with coprime integral polynomials over \(\mathbb Q\) and choose a variable in which \(B\) has positive degree. The nonzero resultant with respect to this variable is a polynomial in the remaining variables. Omit its zeros and those of the leading coefficient of \(B\), costing \(O(R^{n-1})\) points. On each remaining line, \(B\) divides the resultant at integral values of \(A/B\). The resultant has absolute value \(O(R^{O(1)})\), so the divisor bound gives \(O_\varepsilon(R^\varepsilon)\) possible signed divisors. Each permits at most \(\deg B\) points on the line.
* Now group the remaining polynomial roots into triples \(F_1,F_2,F_3\in\mathbb Q[t]\). A zero denominator gives no solution. If (1) with \(p=P(t)\) is not an identity, clearing denominators bounds successes by \(O(R^{n-1})\).

For each polynomial identity, the set on which all denominators are positive is open and relatively closed in \(U\). Indeed, on that set each denominator exceeds \(P(t)/4\), so at any limit point in \(U\) all remain positive. Thus positivity at a successful input forces positivity everywhere in \(U\).

Choose \(M\) divisible by \(L\) and by all coefficient denominators of these finitely many polynomials. If \(\alpha\equiv1\bmod M\mathcal O_K\) and each \(F_i(\alpha)\) is integral, then \(F_i(1)\) is integral. These three values at the field element 1 are positive and would solve (1) with \(p=1\), an impossibility. All the exceptional sets above have size \(o(X/\log X)\). This proves the bounded case.

## 3. Arbitrary real quadratic units

Now allow unbounded representations by forms from distinct real quadratic fields within each recipe. For a fixed real quadratic order's ambient ring of integers, elements of norm \(4A\) lie in a finite union of orbits under multiplication by powers of a fixed norm-one unit \(\eta>1\). Indeed, their principal ideals divide \((4A)\), and the norm-one units are cyclic up to sign. Absorb signs into the finite list.

For each real quadratic field used by a recipe choose such a unit \(\eta_j\). Let \(d=n/2\). For different quadratic fields \(K_i\ne K_j\), the relative norm \(N_{K/K_i}(\eta_j)=1\) since both embeddings of \(K_j\) occur equally often. For \(i=j\) the relative norm is \(\eta_j^d\). By splitting exponents modulo \(d\) in (2) and reversing signs when using conjugate factors, **every allowed input** is therefore obtained from the same kind of finite polynomial substitutions as in Section 2, now evaluated at
\[
t'=D_m t,\qquad D_m:\alpha\longmapsto\delta_m\alpha,\qquad
\delta_m=\prod_j\eta_j^{m_j},\quad m_j\in\mathbb Z.
\]
Each \(D_m\) is unimodular over \(\mathbb Z\) and preserves \(P\). Different representations from the same real quadratic field would need independent exponents, which explains the distinctness hypothesis. Negative discriminants require no such restriction.

We will justify two facts in Sections 4 and 5.

1. If any exponent vector works, one works with \(\max_j|m_j|=O(\log X)\).
2. The exceptional-set bounds of Section 2 hold uniformly after precomposition by all these \(D_m\).

These facts complete the proof. There are only \(O((1+\log X)^s)\) vectors to consider when there are \(s\) such units, so all exceptions together remain \(o(X/\log X)\). Polynomial identities are handled with the same coefficient modulus as before. Indeed \(D_m\alpha\equiv\delta_m\bmod M\mathcal O_K\), and \(P(\delta_m)=1\). Integrality at \(D_m\alpha\) forces integrality at \(\delta_m\), where positivity again gives a contradiction.

## 4. Bounding the exponents

We use the number-field subspace theorem in the form stated in [3, equation (1.1)]. All heights in the argument are absolute logarithmic Weil heights unless a multiplicative height \(H\) is specified.

**Lemma.** Let \(b_1,\ldots,b_k\) be nonzero algebraic integers in a fixed number field, all of whose conjugates are bounded in absolute value by \(X^C\), with \(X\ge2\). Let \(u_i\) be units. If \(\sum_i b_i u_i=0\) with no proper nonempty zero subsum, then every \(h(u_i/u_j)=O(\log X)\), uniformly in the coefficients. Constants may depend on the field, \(k\) and \(C\).

**Proof.** Put \(z_i=b_i u_i\). It suffices to prove the analogous bound on \(h(z_i/z_j)\), since the coefficient heights are already bounded. Induct on \(k\), the case \(k=2\) being immediate. Take the vector \(z=(z_1,\ldots,z_{k-1})\), with \(z_k=-\sum_{i<k}z_i\). For each archimedean place \(v\) use the \(k-1\) independent forms obtained by omitting from these \(k\) linear forms one whose value has largest absolute value at \(v\). Only finitely many systems arise.

Use product-formula normalized absolute values and maximum norms. The product of the absolute values of the chosen forms over archimedean places is at most
\[
\frac{X^{Ck}}{\prod_{v\mid\infty}\|z\|_v}\le\frac{X^{Ck}}{H(z)}.
\]
Here units contribute 1 to the product of their archimedean absolute values and all entries of \(z\) are integral. Dividing also by \(\prod_{v\mid\infty}\|z\|_v^{k-1}\) gives the normalized product at most \(X^{Ck}H(z)^{-k}\). If \(H(z)>X^{2Ck+2}\), this is strictly smaller than \(H(z)^{-(k-1)-1/2}\). By the subspace theorem such vectors lie in finitely many fixed proper linear subspaces. In the complementary case the height bound follows at once, including ratios involving \(z_k\) by the fixed sum relation.

In a proper subspace there is a second relation \(\sum_i c_i z_i=0\) with fixed coefficients, \(c_k=0\) and some \(c_j\ne0\). We also have \(\sum_i(c_j-c_i)z_i=0\). Each of these relations involves fewer than \(k\) nonzero terms. Partition each into minimal vanishing subsums. The induction hypothesis, after clearing fixed coefficient denominators, bounds all pair ratios within each block. Join indices in the same block by edges. The graph is connected, since on each connected component both relations vanish and their sum is \(c_j\) times the original relation, which was minimal. The ratio bounds follow along paths. \(\square\)

For a solution of (1), each denominator is \(O(p^4)\). In increasing order, \(x_1\le3p/4\), the remainder after the first term is at least \(1/(px_1)\), so \(x_2\le2px_1\), and \(x_3\le p x_1 x_2\).  Only a polynomial bound is needed.

Evaluate each denominator equation at its integer output and at \(D_m t\). After clearing fixed denominators it has the form
\[
\sum_\nu b_\nu\prod_j\eta_j^{\nu_j m_j}=0, \tag{2a}
\]
where \(\nu\) ranges over a fixed finite set of integer vectors. Indeed, multiplication by \(\delta_m\) is diagonal in the embedding coordinates, with eigenvalues products of the indicated powers and their inverses. Each \(b_\nu\) is an algebraic integer with all conjugates bounded by a fixed power of \(X\), since \(t\) and the outputs have polynomial bounds.

Partition the nonzero terms into minimal vanishing subsums. Within each block the lemma bounds the height of \(\prod_j\eta_j^{(\nu_j-\mu_j)m_j}\) by \(O(\log X)\). These units have linearly independent logarithmic embedding vectors. In fact each vector is a nonzero multiple of the distinct quadratic character on \(\mathrm{Gal}(K/\mathbb Q)\) associated with \(K_j\), so the vectors are orthogonal. Thus
\[
|(\nu_j-\mu_j)m_j|=O(\log X)
\]
for all such pairs and every \(j\). For any \(|m_j|\) above a sufficiently large multiple of \(\log X\), the exponent \(\nu_j\) is constant within each block of each equation. Changing all such \(m_j\) arbitrarily preserves every zero subsum.

We must preserve nonzero specialized denominator equations as well. Choose one coefficient in each polynomial in \(T\) that was nonzero at the original input. Their product, as a Laurent polynomial in the adjustable variables \(\eta_j^{m_j}\), is nonzero. After multiplying by a monomial its degree in each variable is bounded by a fixed \(D\). Interpolation on the product of the sets \(\{1,\eta_j,\ldots,\eta_j^D\}\) gives a point where it stays nonzero. This proves the truncation claim. The replacement only needs to preserve the equations, so additional branch selection rules can be ignored when bounding the set of possible successes.

## 5. Uniform exceptional sets

For the truncated exponents the matrices \(D_m\) have entries bounded by a fixed power of \(X\). Nonzero polynomials stay nonzero after substitution, and their degrees are unchanged. A coprime numerator and denominator remain coprime, and the nonconstant denominator stays nonconstant. The resultant in the argument of Section 2 now has coefficients bounded by a fixed power of \(X\). This suffices for exactly the same divisor estimate, uniformly in \(m\).

We detail the uniform version of the nonlinear-factor estimate. Clear denominators and content to obtain a fixed irreducible \(F(t,T)\in\mathbb Q[t,T]\) of degree \(d\ge2\) in \(T\). The goal is to bound those \(t\) of size \(O(R)\) for which \(F(D_m t,T)\) has an integer root.

If \(F\) is not absolutely irreducible, a rational point on it lies on each of its conjugate absolute factors. Two distinct factors have nonzero resultant in \(T\) because the polynomial is primitive in \(T\) and separable. Their common points thus project into a proper polynomial zero set, costing \(O(R^{n-1})\) uniformly.

Otherwise restrict the base to the open set where the leading coefficient and discriminant are nonzero. The variety of roots is geometrically integral of dimension \(n\). The variety of two distinct ordered roots over that open set is finite étale over the base of degree \(d(d-1)\). It has a geometrically irreducible component defined over some fixed number field. For all sufficiently large rational primes \(\ell\) splitting completely in a Galois closure of that field, these geometric properties persist on reduction. Such primes have positive density by Chebotarev. Lang–Weil on the root variety and on that component of the paired-root variety gives
\[
\sum_t k_t=\ell^n+O(\ell^{n-1/2}),\qquad
\sum_t k_t(k_t-1)\ge\ell^n-O(\ell^{n-1/2}),
\]
where \(k_t\) counts roots over \(\mathbb F_\ell\) for points of the open base. Since \(k(k-1)\le d(k-1)\) for \(1\le k\le d\), a fixed positive fraction of the \(\ell^n\) residue classes have no root even after permitting every point outside the open base. Each \(D_m\) permutes the residue classes.

For completeness let \(S\) be the successful input set in the box and \(E(\theta)=\sum_{t\in S}\exp(2\pi i\,t\cdot\theta)\). Orthogonality and Cauchy–Schwarz on occupied classes give
\[
\sum_{0\ne a\in\mathbb F_\ell^n}|E(a/\ell)|^2\gg |S|^2.
\]
Use the above primes up to \(\sqrt R\). All resulting frequencies on the torus are distinct and separated by at least \(1/R\) in the maximum metric. The multidimensional large sieve bounds the combined sum by \(O(R^n|S|)\). One can see this directly by duality. Majorize the box by a constant times the product of weights \((1-|j|/H)_+\) with integer \(H\asymp R\) exceeding twice the box radius. Its Fourier transform is a product of Fejér kernels, each bounded by \(O(H/(1+H\|\theta\|)^2)\), where \(\|\theta\|\) is distance to the nearest integer. Separation bounds the absolute row sums of the resulting Gram matrix by \(O(R^n)\) after grouping into cubes of side \(1/H\). The operator norm obeys the same bound. Since there are \(\gg\sqrt R/\log R\) primes, we conclude
\[
|S|\ll R^{n-1/2}\log R
\]
uniformly in \(m\), as required. This finishes the proof.

## 6. Rigidity on simultaneous norm equations

There is a separate structural result for identities. It needs no restriction on repeated fields, no bounds on the inputs, and no prime distribution theorem.

**Proposition.** Let \(K_i\) be any finite collection of number fields, with repetitions allowed. In fixed rational bases let \(\xi_i\) denote generic field elements. Impose the simultaneous equations
\[
N_{K_i/\mathbb Q}(\xi_i)=c_i P,\qquad c_i\in\mathbb Q^\times,
\]
where \(P\) is a common variable. Suppose the identity
\[
\frac{k}{P}=\sum_{j=1}^s\frac1{F_j}
\]
holds on this variety, where each \(F_j\) is a polynomial with rational coefficients in all the input coordinates and \(P\). If at one real point \(P>0\) and every \(F_j>0\), then every \(F_j\) equals a polynomial in \(P\) alone on the variety. This applies in particular to any collection of the binary quadratic forms above, by the coordinate change \(\xi_i=2A_i x_i+(B_i+\sqrt{\Delta_i})y_i\) and \(c_i=4A_i\).

**Proof.** Work over a common finite Galois splitting field \(E\). The linear change to embedding coordinates \(U_{i,\sigma}=\sigma(\xi_i)\) is invertible, and the equations become
\[
\prod_\sigma U_{i,\sigma}=c_i P.
\]
Every polynomial has a unique expression as a sum of monomials in the \(U_{i,\sigma}\), with coefficients in \(E[P]\), where each exponent array \(\nu\) is nonnegative and satisfies \(\min_\sigma\nu_{i,\sigma}=0\) for every row \(i\). Existence follows by removing common powers in each row. For uniqueness, eliminate one coordinate per row using the product equation and view the rest as Laurent variables over \(E(P)\). Two arrays would give the same Laurent powers only if they differed by a constant in each row, impossible for distinct normalized arrays. This argument also shows the coordinate ring is a domain.

For a rational polynomial \(F_j\), its set of exponent arrays is stable under the Galois group, which permutes the embeddings transitively within each row. Choose integer weights \(\lambda_{i,\sigma}\) of sum zero in each row so that the dot products \(\lambda\cdot\nu\) distinguish all distinct arrays in all these expressions, including the zero array. This avoids finitely many proper hyperplanes, since the difference of distinct normalized arrays cannot be constant in every row.

The Galois average of any exponent array is constant in each row. Its dot product with \(\lambda\) is therefore zero. For a nonzero array, the individual dot products in its orbit are nonzero and average to zero, so one of them is positive. Consequently, every \(F_j\) involving any nonzero array has a unique highest-weight monomial of strictly positive weight.

Substitute \(U_{i,\sigma}=\kappa_{i,\sigma} t^{\lambda_{i,\sigma}}\) with nonzero \(\kappa_{i,\sigma}\in E(P)\) whose product within row \(i\) is \(c_iP\). These substitutions preserve all norm equations. In the rational function field \(E(P)(t)\), the reciprocal of every denominator with a nonzero array tends to zero at \(t=\infty\). The remaining denominators already lie in \(\mathbb Q[P]\) by Galois invariance. Taking the value at infinity shows that their reciprocals alone sum to \(k/P\). Subtract this identity from the original one and evaluate at the stated positive point. A nonempty sum of positive reciprocals cannot vanish, so all denominators belong to \(\mathbb Q[P]\). \(\square\)

The proposition concerns identities holding on the entire variety. A recipe may instead work only on special integral points, so the counting and unit arguments of Sections 1–5 serve a different purpose.

## 7. Unrestricted repetitions for polynomial formulas

Suppose the outputs are given by fixed polynomials over \(\mathbb Q\). For every occurrence of a real quadratic field in (2), use an independent exponent \(m_j\) of that field's fixed norm-one unit. Write \(i(j)\) for the field index associated with the occurrence. For each fixed exponent vector, the three outputs after substitution are polynomials in \(t\) of bounded degree. Their coefficient denominators have a common multiple independent of the exponents, because multiplication by a unit is an integral matrix in a fixed integral basis. Only finitely many fixed changes of coordinates occur.

At a successful input fix the three integer outputs \(x_h\). For each polynomial output formula, move this fixed value to the other side and expand the resulting zero relation as
\[
\sum_{\nu} b_{h,\nu}(t,x_h)
      \prod_j\eta_{i(j)}^{\nu_j m_j}=0.
\]
The set of possible exponent arrays is fixed because each unit appears in the two embeddings of its field with powers \(m_j\) and \(-m_j\). After clearing fixed denominators, the coefficients are algebraic integers of polynomially bounded size at all embeddings, by the bounds on \(t\) and \(x_h\) in Sections 1 and 4. Omit zero coefficients and partition the remaining terms into minimal zero subsums. The height lemma and orthogonality of the logarithmic embedding vectors now give bounds on the combinations
\[
\left|\sum_{j:\,i(j)=i}(\nu_j-\mu_j)m_j\right|\ll \log X
\]
for all pairs in a block and each distinct field \(i\). Write these combinations together as \(B m\). Only finitely many integer matrices \(B\) arise. For each, the image lattice \(B\mathbb Z^s\) has a fixed basis and one may choose fixed integral preimages of those basis vectors. Expanding \(B m\) in that basis gives a vector \(m'\) with \(B m'=B m\) and \(\|m'\|_\infty=O(\log X)\). This preserves the ratio of unit monomials within every zero subsum, hence preserves all three output values. There are no specialized nonvanishing conditions for polynomial outputs.

For the upper bound we may count the resulting triples even if replacing \(m\) by \(m'\) would yield nonintegral representation coordinates. The three denominator values are still the original integers. For every such \(m'\), a triple failing to give a rational identity contributes \(O(R^{n-1})\) successes by the uniform degree bound. A polynomial identity is ruled out by the positivity argument of Section 2 with the common coefficient modulus just described. Summing over \(O((1+\log X)^s)\) choices, where \(s\) is the number of independent exponents, proves the assertion.

## References and scope

1. T. Mitsui, *Generalized prime number theorem*, Japanese Journal of Mathematics **26** (1956), 1–42. See W. Kai, [*Notes on Mitsui’s prime number theorem with Siegel zeros*](https://arxiv.org/abs/2209.11816), Theorem 1.2.1 and Section 1.3, for the prime element estimate.
2. D. Zywina, [*Hilbert’s irreducibility theorem and the larger sieve*](https://arxiv.org/abs/1011.6465), Theorem 1.2 (Cohen–Serre).
3. J.-H. Evertse and R. G. Ferretti, [*A further improvement of the quantitative Subspace Theorem*](https://arxiv.org/abs/1008.2340), Section 1.1, equation (1.1), for the normalized number-field subspace theorem.
4. S. Lang and A. Weil, *Number of points of varieties in finite fields*, American Journal of Mathematics **76** (1954), 819–827. Section 5 also uses the Chebotarev density theorem and preservation of geometric integrality after excluding finitely many primes.

The result allows algebraic formulas of any fixed degree and arbitrary choices among output roots under the hypotheses stated above. It leaves open unbounded families of equations, arbitrary auxiliary divisors, and general algebraic formulas using multiple independently varying unit exponents from the same real quadratic field. No priority claim is intended.

\clearpage

# Height of an algebraic description at a single prime

For the full table of congruences see Appendix A of the accompanying paper *The one-third threshold in twisted Erdős–Straus tests*. The distribution corollary also uses the earlier interval estimates included in the archive.

For \(d\ge4\) define \(h_d(p)\) as the least integer \(H\ge2\) for which some solution of the Erdős–Straus equation at \(p\) has the following property. For each of its three denominators \(x\) there is a polynomial
\[
 A(T,Y)\in\mathbb Z[T,Y],\quad \deg_{\rm total}A\le d,\quad
 \max |A_{ij}|\le H,\quad A(p,Y)\ne0,\quad A(p,x)=0.
\]
The equations can depend on the prime and may have several roots. Write \(D(p)\) for the smallest displayed modulus in the seven Elsholtz–Tao families, taking the full product modulus in the simultaneous tests. Both quantities are infinite in the absence of a solution.

**Theorem.** Put
\[
 A_d=10^{10}(d+1)^{10},\qquad \lambda=1/((d+1)(d+2)).
\]
For all sufficiently large \(X\) and every prime \(X<p\le2X\) outside a set of size \(O_d(X^{1-\lambda/2})\),
\[
 D(p)^{1/(2A_d)}\le h_d(p)\le (2D(p))^{1000}.
\]
The upper bound holds for all primes. The constants are deliberately loose. The exceptional set in the lower bound handles nonlinear algebraic relations. Its size is a power saving, so the estimate also applies to sets of \(X^{1-o(1)}\) primes of exceptionally large finite search depth.

## From congruences to equations

We use the parametrizations of [Elsholtz and Tao, §§2 and 10](https://arxiv.org/abs/1107.1010v6). To avoid confusion with the degree bound, write \(s\) for their parameter \(d\). The denominators in Types I and II, respectively, are
\[
 (a b s T,acs,bcs),\qquad (a b s,acsT,bcsT),
\]
where \(a b s T\) denotes the product \(a\cdot b\cdot s\cdot T\). In the table, parameters in the modulus and congruence conditions are the fixed positive integers from that family. Evaluate the formulas at \(T=p\).

| Family | Displayed modulus | Other parameters needed |
|---|---|---|
| I.1 | \(4as\) | \(c=(T+f)/(4as),\ e=(4a^2s+1)/f,\ b=ce-a\) |
| I.2 | \(4acf\) | \(s=(T+f)/(4ac),\ b=(Ta+c)/f\) |
| I.3 | \(4csf\) | \(a=(T+f)/(4cs),\ b=(Ta+c)/f\) |
| I.4 | \(4ab\) | \(c=(a+b)/e,\ s=(Te+1)/(4ab)\) |
| II.1 | \(4ab\) | \(c=(a+b)/e,\ s=(T+e)/(4ab)\) |
| II.2 | \(f\) | \(c=(f+1)/(4as),\ b=(Tc+a)/f\) |
| II.3 | \(4ase\) | \(b=(T+e)/(4as),\ c=(a+b)/e\) |

The defining congruences ensure integrality. In I.3 use \(4cs(Ta+c)=T(T+f)+4c^2s\) and \((4cs,f)=1\). In II.2 use \(4as(Tc+a)=T(f+1)+4a^2s\) and \((4as,f)=1\). In I.1, \(4as b=Te+1\) gives positivity. The identities behind the table are \(4a b s=Te+1\) for I and \(4a b s=T+e\) for II, with \(ce=a+b\) in each. Thus substitution gives a solution. Every denominator is a polynomial of degree at most four. For a modulus \(M\), all fixed parameters are at most \((2M)^3\), using \(f\mid 4a^2s+1\) in I.1, \(e\mid a+b\) in I.4 and II.1, and \(4as\mid f+1\) in II.2. Clearing constant denominators gives equations of height at most \((2M)^{1000}\). For example, measure a polynomial fraction \(P/q\) by the larger of the coefficient sum of absolute values of \(P\) and \(|q|\). Multiplication or division by a nonzero constant fraction costs the product of the two measures and addition costs at most twice the product. In each row the measures of the parameters are at most \((2M)^{100}\) by these rules.

## A uniform exceptional set for nonlinear equations

Take \(2\le H\le X^{1/A_d}\), and put
\[
 K=(2H)^{4(d+1)^2},\qquad R=K^{10^6(d+1)^6}.
\]
Then \(R^{10}<X\) and \(K\le X^{\lambda/2}\). There are at most \(K\) polynomials of the prescribed degree and height. Each nonzero one has at most \(d\) nonconstant irreducible factors, counting multiplicities. Each primitive integral factor has height at most \(K\). Indeed substitute \(Y=T^{d+1}\), preserving all coefficients of the polynomial and of its factors. The resulting degrees are at most \(d(d+1)\), every complex root has modulus at most \(1+H\), and the leading coefficient of each integral factor has absolute value at most \(H\). Expansion by roots gives the bound.

Let \(Q\) be one such irreducible factor of degree at least two in \(Y\). Its leading coefficient in \(Y\) and its nonzero resultant with \(Q_Y\) have height at most \(K^{6d}\). For the resultant this follows by expanding a determinant of size at most \(2d\), whose entries have coefficient sums at most \(d(d+1)K\). All their zeros have modulus below \(X/4\). On the disk of radius \(X/2\) about any real point of \([X,2X]\), the roots of \(Q(T,Y)=0\) therefore give analytic branches. This uses simplicity of all roots and simple connectedness of the disk. The leading coefficient has absolute value at least one there by factoring it over the complex numbers. The root bound gives \(|Y|\le K^2 X^d\). With \(k=d+1\), Cauchy's estimate on radius \(X/3\) gives
\[
 |Y^{(k)}|/k!\le K^3/X
\]
on the real interval. A branch real at one real point stays real there by conjugation.

Split \([X,2X]\) into intervals of length at most \(X^\lambda\). For any \(k+1\) integer points on one branch in one interval the determinant with columns
\[
 1,T,\ldots,T^{k-1},Y
\]
has absolute value at most
\[
 (K^3/X)(X^\lambda)^{k(k+1)/2}=K^3 X^{-1/2}<1,
\]
by the divided-difference mean value theorem and the Vandermonde product. Hence this integer determinant vanishes. If there are at least \(k\) points, interpolation through the first \(k\) puts all of them on a rational polynomial \(Y=P(T)\) of degree at most \(d\). The nonzero polynomial \(Q(T,P(T))\) has degree at most \(d^2\), so there are at most \(d^2\) points. Summing over branches, intervals and factors costs \(O_d(K X^{1-\lambda})\) exceptional first coordinates. Taking \(H=\lfloor X^{1/A_d}\rfloor\) once makes this exclusion uniform for all smaller heights.

A factor \(A(T)Y+B(T)\) with \(A\) nonconstant cannot give an integer root at \(p\). Otherwise \(A(p)\mid B(p)\), so \(A(p)\) divides the nonzero integer resultant of \(A,B\), of absolute value at most \(K^{6d}\), whereas \(|A(p)|\ge p/2\) by dominance of the leading term. A factor in \(T\) alone cannot vanish there either. Consequently, outside the exceptional set all three denominators of any solution described at height \(H\) are values of polynomials \(P(T)/q\) with integral coefficients of absolute value at most \(K\) and \(1\le q\le K\).

## Lifting the integer parameters at one prime

For clarity the bounds in this step are given explicitly. Say an integer is represented at size \(B\) if it is the value at \(p\) of a polynomial with a common positive denominator and integral numerator of coefficient height both at most \(B\). The degrees will also be bounded. We use the two parametrizations above directly at the given prime.

Write the three denominators as \((pC,U,V)\) in Type I or \((C,pU,pV)\) in Type II, with \(U\le V\). This is always possible by clearing denominators and observing that the smallest one is at most \(3p/4\). Whenever a denominator is divisible by \(p\), its polynomial has zero constant term, since \(p>K\). Thus \(C,U,V\) are represented at size \(K\) in degree at most \(d\).

Set \(a=U/(U,V),\ b=V/(U,V)\), where \((U,V)\) is the integer gcd. Put
\[
 e=(4C-1)/p\quad\text{in I},\qquad e=4C-p\quad\text{in II}.
\]
In I the integer condition follows because \(1/U+1/V=(4C-1)/(pC)\) has reduced denominator coprime to \(p\). In both types \(e/C=1/U+1/V\) is reduced. Consequently \(C=sab\) and \((U,V)=sc\) with \(ce=a+b\), by reducing \((a+b)/((U,V)ab)\). Put \(f=4acs-p\) in I or \(f=4acs-1\) in II.

We claim that \(a,b,c,s,e,f\) are all represented at size \(R\) in degree at most \(5d\). This is a quantitative version of the polynomial gcd step in Elsholtz and Tao, §10.

* Clear the two denominators for \(U,V\) together, giving two integer polynomials of height at most \(K^2\). Divide out a primitive polynomial gcd, leaving coprime-over-\(\mathbb Q\) polynomials \(A,B\) of height at most \(K^{8(d+1)}\) by the same root bound. Choose the common sign so that both evaluations are positive. Their integer gcd at \(p\) divides the nonzero resultant, bounded by \((2d)!(K^{8(d+1)})^{2d}\). If both are constant, just use the height bound. Hence \(a,b\) are represented at size \(J=K^{64(d+1)^2}\) in degree at most \(d\). So is \(e\), using vanishing of the numerator's constant term for division by \(p\) in I.
* Each of \(s=C/(ab)\) and \(c=(a+b)/e\) is the value of a rational function with integral numerator and denominator of degree at most \(2d\) and height at most \(J^6\). Canceling a primitive polynomial gcd leaves heights at most \(B_0=J^{64(d+1)}\). A nonconstant remaining denominator has absolute value at least \(p/2\) at \(p\), yet integrality would force this value to divide a nonzero resultant of absolute value at most \((4d)!B_0^{4d}<p/2\). Thus both are represented at size \(B_0\). The formula for \(f\) now gives size at most \(B_0^6\le R\) and degree at most \(5d\).

Call a represented positive integer small when it is at most \(R\). Otherwise it is at least \(p/(2R)\), by the leading term. If in addition it is at most \(2p\), its representing polynomial must be linear in the latter case.

## Recovering a small modulus

In Type I we have
\[
 4a b s=pe+1,\qquad ef=4a^2s+1,\qquad bf=ap+c,
 \qquad f\mid p^2+4c^2s.
\]
These follow by substitution, the last from \(p\equiv4acs\bmod f\) and \(ef=4a^2s+1\). Since \(ce=a+b\le2b\) and \(ef\ge5\), we have \(c\le2bf/5\), hence \(bf\le5ap/3\). Thus \(f\le5p/3\) and \(acs=(p+f)/4\le p\). At least two among \(a,c,s\) are small.

* If \(a,s\) are small use I.1.
* If \(a,c\) are small and \(f\) is small use I.2, since \(f\mid ap+c\). If \(f\) is large, \(b=(ap+c)/f\le4R^2\), and I.4 applies.
* If \(c,s\) are small and \(f\) is small use I.3. If \(f\) were large we would have \(f=(A p+B)/q\) with \(0<|A|,q\le R\), \(|B|\le R\). Then \(f\mid B^2+4A^2 c^2s\), impossible since this positive integer is at most \(5R^5<p/(2R)\).

In Type II, \(4a b s=p+e\) and \(e\le2b\) give \(a b s\le p/2\), hence \(acse=as(a+b)\le p\). At least three among \(a,c,s,e\) are small. If \(c,e\) are small then \(a+b=ce\le R^2\), giving II.1. If \(a,c,s\) are small use II.2 with \(ef=p+4a^2s\). If \(a,s,e\) are small use II.3 with \(4ase\mid p+4a^2s+e\).

All necessary coprimalities follow from the displayed identities and the fact that the resulting moduli are smaller than \(p\). For example a common prime divisor of \(4ac\) and \(f\) in I.2 would divide \(p\), since \(4ac\mid p+f\). In each case \(D(p)\le R^6\le H^{A_d}\). Finally, if \(h_d(p)>X^{1/A_d}\), the elementary bound \(D(p)\le4p\) for solvable primes follows directly from I.1 or II.1 and the size bounds just proved for \(acs\) or \(a b s\). Thus \(D(p)\le h_d(p)^{2A_d}\) for large \(X\) in this remaining case as well. \(\square\)


## How often a large height is necessary

**Corollary.** Write \(V=(\log X)^{1/4}\). For positive constants \(b_d,B_d,\kappa_d\) and all sufficiently large \(X,L\) satisfying \(L\le\kappa_d V\),
\[
 \frac{X}{\log X}e^{-B_d L^3}
 \ll_d \#\{X<p<2X:\ p\text{ prime},\ e^L<h_d(p)<\infty\}
 \ll_d \frac{X}{\log X}e^{-b_d L^3}.
\]
The lower bound still holds if we require \(p\equiv1\bmod840\) and at least \(c V^3\) distinct solutions of each type given by moduli at most \(e^V\), for an absolute \(c>0\).

Indeed Section 6 of *Erdős–Straus solutions in arbitrary intervals*, conclusion B, gives the corresponding upper and lower estimates for \(D(p)>e^t\), including infinity, with absolute constants \(b,B,\kappa\) and \(t\le\kappa V\). Its lower bound allows \(p\equiv1\bmod840\). For the upper estimate here use \(t=L/2000\), since \(D(p)\le e^t\) implies \(h_d(p)\le (2e^t)^{1000}\le e^L\) for large \(L\).

For the lower estimate take \(t=2A_d L\). Outside the exceptional set in the theorem, \(D(p)>e^t\) implies \(h_d(p)>e^L\). By Section 3 of the same paper the requested solution counts fail for at most \(O(X\exp(-\delta V^3))\) primes, for some absolute \(\delta>0\). Choose \(\kappa_d>0\) with \(2A_d\kappa_d\le\kappa\) and \(B(2A_d\kappa_d)^3<\delta/2\). Then both this loss and \(O_d(X^{1-\lambda/2})\) are negligible against the lower estimate from B, uniformly in the stated range. The remaining primes have finite height by the solution counts. \(\square\)

In particular, along infinitely many solvable primes no relations of bounded degree and height bounded by a fixed power of \(\log p\) suffice to describe a solution, even allowing the relations to be chosen separately at each prime.

## A limitation for general integer inputs

Extend \(h_d(n)\) by the same definition, and let \(D(n)\) be the smallest displayed modulus \(M\) of a hit in the seven families with \((n,M)=1\), taking infinity if necessary. Then no pointwise bound for \(D(n)\) in terms of \(h_d(n)\) alone is possible, even among composite inputs having solutions.

Fix any positive integer \(B\). Let \(Q=\operatorname{lcm}(1,\ldots,B)\), take a positive \(t>1\) with \(t\equiv-1\bmod 4Q\), and put \(n=2t^2-1\). Each modulus \(M\le B\) sees \(n\equiv1\bmod M\), so the square obstruction of Elsholtz and Tao excludes all hits there. On the other hand, II.1 with \(a=1,\ b=2t,\ e=2t+1\) is a unit hit since \(n+e=2t(t+1)\) is divisible by \(8t\) and \((8t,e)=1\). Thus \(B<D(n)\le8t\). To ensure compositeness, first choose any \(t_0>1\) in the progression, then take \(t=t_0+4Qk(2t_0^2-1)\) with \(k\ge1\). The resulting \(n\) is divisible by the smaller number \(2t_0^2-1>1\).

The corresponding denominators
\[
 x=t(t+1)/2,\qquad y=n(t+1)/4,\qquad z=nx
\]
are positive integers and \(4x=n+2t+1\) verifies the equation. Fixed relations in the variables \(T,Y\) for these three denominators, in order, are
\[
 \begin{aligned}
 (4Y-T-1)^2-2(T+1)&=0,\\
 2(4Y-T)^2-T^2(T+1)&=0,\\
 (4Y-T(T+1))^2-2T^2(T+1)&=0.
 \end{aligned}
\]
Hence \(h_d(n)\le32\) for every \(d\ge4\). This proves the need for exceptions on general integer inputs. It makes no assertion about the existence of primes in these quadratic sequences.

\clearpage

# Appendix. Forced residues at shifts 7, 8 and 15

This argument is reproduced from Section 3 of the earlier companion paper on pointwise methods.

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