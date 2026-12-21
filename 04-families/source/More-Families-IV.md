# Fibonacci and Leonardo numbers

Write \(F_0=0,\ F_1=1,\ L_0=2,\ L_1=1\). Each sequence continues by adding the two preceding terms. Thus \(F\) denotes the Fibonacci sequence and \(L\) the Lucas sequence.

**Theorem.** For every \(m\ge3\), each of the two inputs
\[
 \boxed{n=F_m\qquad\text{and}\qquad n=2F_m-1}
\]
has a solution of \(4/n=1/x+1/y+1/z\) in positive integers. The construction depends on the index and does not require factoring \(n\).

These are results for infinite families. The general Erdős–Straus conjecture remains open in this work. The proofs are research drafts, checked internally. No claim of priority is intended.


## How to read this collection

Section 1 gives an elementary proof for the Fibonacci and Leonardo numbers and a prime certificate outside the earlier recurrence family. Section 2 covers all integral quotients above one formed from Fibonacci and Lucas numbers, including mixed quotients. Sections 3 and 4 give binary constructions. Sections 5 through 10 investigate extensions of the earlier Chebyshev result and related recurrences. Each section defines its own notation. Earlier work and the limits of our literature search are discussed in the final section.

The identities converting divisors into fractions have precedents in the literature. The main question here is how to produce a suitable divisor at every index of a given sequence. Computational checks are illustrative except where a finite calculation forms part of a proof. In those places we give the calculation or a reproducible verification procedure.

## Three elementary tools

A solution for a divisor \(v\ge2\) of \(n\) scales to one for \(n\) by multiplying each denominator by \(n/v\). For a number \(v\equiv3\bmod4\), take \(a=(v+1)/4\) and the denominators \(a,2va,2va\). For \(v=2,5\) take \(1,2,2\) and \(2,4,20\), respectively.

If \(q\equiv3\bmod4\) divides \(n+1\), write \(b=(n+1)/q,\ d=(q+1)/4\). Then
\[
 (x,y,z)=(bd,nd,nbd)
\]
works because \(4bd=n+1+b\). In particular this handles every \(n\equiv2\bmod3\), by taking \(q=3\).

If \(x=(n+3)/4\) is integral and some positive divisor \(q\mid x\) satisfies \(q\equiv2\bmod3\), use
\[
 \left(x,\ \frac{nx(q+1)}{3},\ \frac{nx(q+1)}{3q}\right). \tag{F}
\]
The last two reciprocals sum to \(3/(nx)\).

## Fibonacci and Lucas identities

For integers \(j,k\) we have
\[
 F_k L_j=F_{k+j}+(-1)^j F_{k-j},\qquad
 L_k L_j=L_{k+j}+(-1)^j L_{k-j}.
\]
These follow by multiplying the usual Binet formulas with roots \((1\pm\sqrt5)/2\). In particular \(F_{-1}=1\) and \(F_{-m}=F_m\) for odd \(m\).

If \(j>0\) is even, write \(d\) for the largest power of two dividing \(j\). Then
\[
 L_d\mid L_j,\qquad L_d\equiv3\bmod4,\qquad
 L_d\equiv2\bmod3\quad\text{if }d\ge8.
\]
Indeed \(L_{id}\), as a sequence in \(i\), starts with \(2,L_d\) and continues by multiplying the previous term by \(L_d\) and subtracting the one before it. Thus every odd \(i\) gives a multiple of \(L_d\). Starting at \(L_2=3\), the doubling rule \(L_{2d}=L_d^2-2\) gives \(L_4=7,\ L_8=47\) and the stated congruences.

## First input

If \(m\) is odd, take the even member \(j\) of \((m-1)/2,(m+1)/2\), and let \(k\) be the other member. Then \(F_m+1=F_kL_j\), so the divisor \(L_d\) above works.

If \(4\mid m\), the divisor \(F_4=3\) divides \(F_m\), as can be seen by the recurrence modulo 3. Otherwise an even \(m\) is \(2\bmod4\). Take \(j=m/2-1,\ k=m/2+1\). Again \(j\) is even and positive and \(F_m+1=F_kL_j\), now since \(F_2=1\). This proves the first assertion.

## Second input

Put \(n=2F_m-1\). If \(F_m\) is even, then \(n\equiv3\bmod4\). If \(F_m\equiv3\bmod4\), use the divisor \(F_m\) of \(n+1\). If \(F_m\not\equiv1\bmod3\), then \(n\) is divisible by 3 or congruent to 2 modulo 3. Thus it suffices to treat \(F_m\equiv1\bmod12\).

The first 24 Fibonacci residues modulo 12, starting at zero, are
\[
 0,1,1,2,3,5,8,1,9,10,7,5,\quad 0,5,5,10,3,1,4,5,9,2,11,1 .
\]
The next pair is \(0,1\), so only \(m\equiv1,2,7,17,23\bmod24\) remain. Take \(j,k\) exactly as for the first input. In every remaining case \(4\mid j\), and
\[
 x=\frac{n+3}{4}=\frac{F_m+1}{2}=\frac{F_k L_j}{2}.
\]

* If \(8\mid j\), use (F) with \(q=L_d\), which is odd and \(2\bmod3\).
* If \(j\equiv4\bmod8\) and \(3\nmid k\), use (F) with \(q=F_k\). Indeed \(k\equiv3,5\) or \(6\bmod8\), so \(F_k\equiv2\bmod3\) by the period-eight recurrence. This number is odd since \(3\nmid k\).

For even \(m\equiv2\bmod24\) we always have \(k\equiv2\bmod12\). For odd \(m\), combining \(j\equiv4\bmod8\) with \(3\mid k\) leaves only \(m\equiv\pm7\bmod48\). To see this directly, \(k=j-1\) gives \(j\equiv4\bmod24\) and \(k=j+1\) gives \(j\equiv20\bmod24\).

## Five remaining classes

Choose \(h=m\) or \(h=-m\) so that \(h\equiv7\bmod48\). Then \(F_h=F_m\). The following table gives the necessary congruences for \(n=2F_h-1\).

| \(h\bmod240\) | Congruence for \(n\) | Construction |
|---|---|---|
| 7 | \(0\bmod5\) | Scale from 5 |
| 55 | \(-11\bmod615\) | \(a=11,\ c=1,\ q=615\) |
| 103 | \(-2\bmod15\) | \(a=2,\ c=1,\ q=15\) |
| 151 | \(7\bmod15\) | \(a=1,\ c=2,\ q=15\) |
| 199 | \(22\bmod31,\ -3\bmod28\) | \(a=1,\ c=7,\ q=31\) |

These are small finite computations. Modulo \(5,615,15,31,28\) the Fibonacci pair returns to \((0,1)\) after \(20,40,40,30,48\) steps, respectively, each dividing 240. The recurrence is invertible, so this includes negative indices. The script **fibonacci.py** checks the periods and all five rows. A direct way to check each entry and its period is to start from \((A,B)=(0,1)\), repeat \((A,B)\gets(B,(A+B)\bmod M)\) for the indicated modulus \(M\), and read \(2A-1\bmod M\) at the specified index.

In rows two through four take \(b=(cn+a)/q,\ M=(q+1)/(4ac)\). These are integers by the table, and
\[
 (x,y,z)=(abM,acMn,bcMn)
\]
works since \(4abcM=cn+a+b\). In the last row put \(b=(7n+1)/31,\ M=(n+31)/28\). The denominators
\[
 (7bnM,\ 7M,\ bM)
\]
work because \(28bM=bn+7n+1\). This finishes the proof. \(\square\)

For example, \(F_{17}=1597\) gives \(n=3193\). Here \(j=8,\ k=9,\ x=799\), and the working divisor of \(x\) is \(L_8=47\).

There is a useful limitation of fixed congruences here. The Fibonacci update is invertible modulo any positive integer \(M\). Taking \(m\) congruent to 1 modulo its period gives arbitrarily large indices with both inputs \(1\bmod M\). Thus no finite selection of the seven standard congruence tests can prove either theorem, by the square obstruction of [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010v6). The varying divisor in the proof is essential to this particular argument.

## Inputs outside the earlier recurrence family

The second sequence consists of the **Leonardo numbers**, indexed here as \(2F_m-1\). In the indexing of [Dijkstra, EWD797, page 3, equation (7)](https://www.cs.utexas.edu/users/EWD/ewd07xx/EWD797.PDF) and [OEIS A001595](https://oeis.org/A001595), it is the term of index \(m-1\). Dijkstra’s identity identifies the sequence. The unit fraction argument is given above.

There are infinitely many of these inputs in the difficult residue class \(1\bmod840\) that are outside the earlier theorem on \(T_m(u)-T_r(u)+1\) with \(u\equiv3\bmod4\) and \(r\) a power of three. For that theorem an even index \(m\) gives an input \(3\bmod4\). For every odd \(m\), \(T_m(u)\equiv u\bmod32\). Indeed \(T_3(u)-u=4u(u^2-1)\) is divisible by 32, and the recurrence on odd indices has coefficient \(2T_2(u)=4u^2-2\equiv2\bmod32\). It follows by induction that every odd-index input of that theorem is \(1\bmod32\).

In contrast, the Fibonacci recurrence modulo 1680 gives
\[
 (F_{240},F_{241})\equiv(0,1),\qquad F_{79}\equiv1261.
\]
Thus for every \(m=79+240j,\ j\ge0\), we get \(2F_m-1\equiv2521\bmod3360\). This is \(1\bmod840\) but \(25\bmod32\). The first member is the prime
\[
 p=28\,944\,668\,049\,352\,441.
\]
One can check primality without a probable-prime assumption. We have
\[
 p-1=2^3\cdot3\cdot5\cdot7\cdot11\cdot41\cdot79\cdot521\cdot859\cdot2161.
\]
The factors are prime by trial division. Modular exponentiation gives \(23^{p-1}\equiv1\bmod p\) and \(23^{(p-1)/l}\not\equiv1\bmod p\) for every prime \(l\) on this list. Thus 23 has order \(p-1\), forcing primality since a composite \(p\) has fewer than \(p-1\) units. At this input (F) uses \(q=L_8=47\). If \(x=(p+3)/4\), the denominators are \(x,16px,16px/47\).

**Computational checks.** The script **fibonacci.py** verifies the displayed residues and the order certificate. It also compares a doubling implementation with the linear recurrence and checks all 11,996 triples for the two families through index 6,000. The proof above covers unbounded indices. We make no assertion that infinitely many of the inputs are prime.

\clearpage

# Quotients of Fibonacci and Lucas numbers

For \(\sigma\in\{-1,1\}\), define
\[
 H_0=0,\qquad H_1=1,\qquad H_{j+2}=tH_{j+1}+\sigma H_j.
\]
**Main consequence.** Take any two positive numbers from the union of the Fibonacci and Lucas sequences. If their quotient is an integer greater than one, then it satisfies the conjecture. We prove this by treating two more general sequences, first separately and then together.

**Theorem.** For every odd integer \(t\ge3\), either sign, and every \(m\ge3\), the number \(n=H_m\) has a three-term decomposition of \(4/n\). The plus sign also allows \(t=1\). The lower index matters because \(H_2=t\) ranges over all odd integers at least 3.

Decompositions for divisors scale by multiplying all denominators by the quotient. For \(n\) even use \((n/2,n,n)\). For \(n\equiv3\pmod4\) put \(a=(n+1)/4\) and use \((a,2na,2na)\). Finally if \(q\equiv3\pmod4\) divides \(n+1\), then with \(b=(n+1)/q,\ d=(q+1)/4\), the denominators \((bd,nd,nbd)\) work because \(4bd=n+1+b\).

## Minus sign

Write \(B_j=H_j\), \(w=(t+\sqrt{t^2-4})/2\), and
\[
 B_j=\frac{w^j-w^{-j}}{w-w^{-1}},\qquad C_j=w^j+w^{-j}.
\]
Thus \(C_0=2,C_1=t\) with the same recurrence. We have \(B_a\mid B_{a k}\), since \(B_{a k}/B_a\) obeys the recurrence with trace \(C_a\) in \(k\), starting from 0 and 1. For \(j>0\) let \(d=2^{\nu_2(j)}\). Then \(C_d\mid C_j\), since \(C_j\) is an odd polynomial with integral coefficients in \(C_d\) when \(j/d\) is odd. For \(d\ge2\), the doubling rule \(C_{2d}=C_d^2-2\) starting with \(C_2=t^2-2\) gives \(C_d\equiv3\pmod4\).

First take odd \(m\). Modulo 4 the repeating block of \(B\) is \(0,1,t,0,-t,-1\), as \(t^2\equiv1\pmod4\). Thus \(m\equiv3,5\pmod6\) gives an even number or a number congruent to 3 modulo 4. If \(m\equiv1\pmod6\), put \(j=(m-1)/2\) and \(k=j+1\). The root formulas give
\[
 B_m+1=B_k C_j.
\]
For even \(j\), take \(q=C_d\) with \(d\) as above. For odd \(j\), take \(q=C_1=t\) when \(t\equiv3\pmod4\). If \(j\) is odd and \(t\equiv1\pmod4\), then \(3\mid j\) implies \(k\equiv4\pmod6\), so \(q=B_k\equiv-t\equiv3\pmod4\). Each choice supplies the required divisor of \(B_m+1\).

For \(4\mid m\) the divisor \(t^2-2\equiv3\pmod4\) of \(B_4=t(t^2-2)\) divides \(B_m\). In the remaining even case \(m/2\ge3\) is odd, and \(B_{m/2}\mid B_m\), so the odd-index proof applies to that divisor.

## Plus sign

Write \(G_j=H_j\). With \(\alpha,\beta\) the two roots of \(X^2-tX-1\), let
\[
 G_j=\frac{\alpha^j-\beta^j}{\alpha-\beta},\qquad
 L_j=\alpha^j+\beta^j.
\]
Here \(G_{-1}=1\). For odd \(m\) let \(j\) be the even member of \((m-1)/2,(m+1)/2\) and \(k\) the other. Since \(\alpha\beta=-1\),
\[
 G_k L_j=G_{k+j}+(-1)^jG_{k-j}=G_m+1.
\]
With \(d=2^{\nu_2(j)}\ge2\), we have \(L_d\mid L_j\) by the same odd-polynomial argument, since \(\alpha^d\beta^d=1\). The first such value is \(L_2=t^2+2\equiv3\pmod4\), and \(L_{2d}=L_d^2-2\) preserves the residue 3. Thus \(q=L_d\) works.

For even \(m\) the root formulas give
\[
 G_m=t B_{m/2}(t^2+2),
\]
where the right side uses the minus recurrence of the preceding case with odd trace \(t^2+2\). For \(m\ge6\) the theorem for the minus sign applies immediately to this factor. At \(m=4\) the factor is \(B_2(t^2+2)=t^2+2\equiv3\pmod4\). This proves the theorem. \(\square\)

For fixed \(t\) and either sign the update matrix is invertible modulo every modulus. Hence the inputs recur at 1 modulo any prescribed modulus, since \(H_1=1\).

## Quotients at multiples of an index

**Corollary.** For every sequence \(H\) in the theorem, every \(r\ge1\) and every \(m\ge3\), the construction extends to
\[
 n=H_{rm}/H_r.
\]

Let \(\alpha,\beta\) now denote the roots for either sign, and put \(\varepsilon=\alpha\beta=-\sigma\), \(V_r=\alpha^r+\beta^r\). The ratio has initial values 0 and 1 as a sequence in \(m\), and its roots are \(\alpha^r,\beta^r\). Thus it is integral, with trace \(V_r\) and recurrence sign \(-\varepsilon^r\). Both sequences \(V,H\) modulo 2 repeat the block \(0,1,1\) starting at index zero.

If \(3\nmid r\), the trace \(V_r\) is odd and the theorem applies directly. The only possible trace 1 occurs for the plus sign with \(t=r=1\). Indeed, for the minus sign the trace grows from \(V_1=t\ge3\), and for the plus sign \(V_2=t^2+2\ge3\) and subsequent traces increase.

If \(3\mid r\) and \(3\nmid m\), write \(r=3^a s\) with \(3\nmid s\). We have
\[
 \gcd(H_{sm},H_r)=H_s,\qquad
 \frac{H_{sm}}{H_s}\ \Bigm|\ \frac{H_{rm}}{H_r}.
\]
The second assertion follows by taking the least common multiple of \(H_{sm}\) and \(H_r\), both divisors of \(H_{rm}\). For the first, consecutive terms are coprime by the recurrence, and
\[
 H_{u+v}=H_{u+1}H_v+\sigma H_uH_{v-1}\qquad (u,v\ge1).
\]
The identity follows by induction on \(v\). It gives \(\gcd(H_u,H_{u+v})=\gcd(H_u,H_v)\), proving strong divisibility by the Euclidean algorithm. The divisor \(H_{sm}/H_s\) is solved by the previous case.

Finally if \(3\mid r\) and \(3\mid m\), use the divisor
\[
 v=H_{3r}/H_r=V_r^2-\varepsilon^r.
\]
Here \(V_r\) is even. If \(\varepsilon^r=1\), then \(v\equiv3\pmod4\). Otherwise the sign is plus and \(r\) is odd. The root identity \(V_r^2+4=(t^2+4)H_r^2\) gives
\[
 x=\frac{v+3}{4}=(t^2+4)(H_r/2)^2 .
\]
There is a divisor \(q\equiv2\pmod3\) of \(x\). For \(3\nmid t\), use \(q=t^2+4\). For \(3\mid t\), use \(q=H_3/2=(t^2+1)/2\), since \(H_3\mid H_r\). The denominators
\[
 x,\quad \frac{vx(q+1)}{3},\quad \frac{vx(q+1)}{3q}
\]
give a solution for \(v\) because the last two reciprocals sum to \(3/(vx)\). Scale by \(n/v\). \(\square\)

## The index multiplier two

For either sign and all the allowed odd traces the construction extends to \(m=2\) whenever \(r\ge2\). Here
\[
 n=H_{2r}/H_r=V_r.
\]
If \(r\) is even then \(V_d\equiv3\pmod4\) divides \(V_r\) for \(d=2^{\nu_2(r)}\), by the doubling and odd-polynomial arguments above. If \(3\mid r\), then \(V_r\) is even.

For the remaining odd \(r\), let \(v=V_r/t\). This is an integer since \(V_j\) is divisible by \(t\) at every odd index, by the recurrence modulo \(t\). Also \(v>1\). We construct a solution for \(v\) and scale by \(t\).

For the minus sign, let \(j\) be the even member of \((r-1)/2,(r+1)/2\), and \(k\) the other member. Then
\[
 V_r+t=V_j V_k.
\]
Thus \(v+1=V_j(V_k/t)\) has a divisor \(V_{2^{\nu_2(j)}}\equiv3\pmod4\). For the plus sign this proof also works when \(r\equiv1\pmod4\), since then \(j=(r-1)/2\) is even and \(k=j+1\), giving the very same product identity.

For the plus sign the repeating blocks of \(H_j,V_j\) modulo 4 are respectively
\[
 (0,1,t,2,-t,1),\qquad (2,t,3,0,3,-t).
\]
If \(r\equiv5\pmod6\), then \(v\equiv-1\pmod4\), giving an immediate solution. This leaves \(r\equiv7\pmod{12}\). Put \(j=(r+1)/2,\ k=(r-1)/2\), so \(j\equiv4\pmod6\) and \(k\) is odd. Multiplying the root formulas gives
\[
 V_r+t=(t^2+4)H_j H_k .
\]
Here \(t=H_2\mid H_j\) and \(H_j\equiv-t\pmod4\), so \(q=H_j/t\equiv3\pmod4\) divides \(v+1\). This finishes the proof.

For \(t\ge3\) the sequence \(H_j\) is strictly increasing from index 1. If \(H_b/H_a>1\) is integral with \(a,b\ge1\), strong divisibility forces \(a\mid b\). Consequently the results cover **every integral quotient greater than 1**, apart from \(H_2/H_1=t\), which already ranges over all odd integers at least 3.

## All integral Fibonacci quotients above one

Taking the plus sign with \(t=1\), every integral quotient \(F_b/F_a>1\) with \(a,b\ge1\) satisfies the equation. Indeed if \(a=1,2\) this is a Fibonacci number. If \(a\ge3\) the equality \(\gcd(F_a,F_b)=F_{\gcd(a,b)}=F_a\) forces \(a\mid b\), and all index multipliers at least two were covered above. In particular the result applies to every Lucas number \(L_r=F_{2r}/F_r\) with \(r\ge2\). \(\square\)

## Quotients of companion sequences

Keep the notation of the preceding Lucas recurrence theorem. For either sign, any allowed odd trace \(t\), and \(V_j=\alpha^j+\beta^j\), we have the following additional result.

**Theorem.** Every integral quotient \(V_b/V_a>1\) with \(a,b\ge0\) satisfies the Erdős–Straus equation. In particular this holds for every nonunit integral quotient of ordinary Lucas numbers.

### Index zero

If \(b=0\), the numerator is 2, so the only integral quotient greater than 1 is 2. If \(a=0\) and \(b>0\), then \(V_b/2\) is integral only when \(3\mid b\). For even \(b\) take \(d=2^{\nu_2(b)}\). Then \(V_d\equiv3\pmod4\) is an odd divisor of \(V_b\) and hence divides \(V_b/2\). For odd \(b\), the divisor \(V_3/2=t(t^2-3\varepsilon)/2\) divides \(V_b/2\), since \(b/3\) is odd. If \(\varepsilon=-1\), then \((t^2+3)/2\) is even. If \(\varepsilon=1\), the divisor \((t^2-3)/2\equiv3\pmod4\) gives a solution. This handles all zero indices. Below both indices are positive.

### Divisibility

If \(h\) is odd, then \(V_d\mid V_{dh}\) by the factorization of a sum of odd powers. For \(d=\gcd(a,b)\) we also have
\[
 \gcd(V_a,V_b)=V_d\quad\text{if }a/d,b/d\text{ are odd},
 \qquad
 \gcd(V_a,V_b)\mid2\quad\text{otherwise}.
\]
Indeed, write \(g=\gcd(V_a,V_b)\) and work in \(\mathbb Z[\alpha]\) modulo \(g\). The roots \(\alpha,\beta\) are units since their product \(\varepsilon\) is \(\pm1\). For \(z=\alpha/\beta\) we have \(z^a=z^b=-1\). If both reduced indices are odd, Bézout coefficients for \(a,b\) giving \(d\) have odd sum. Thus \(z^d=-1\) and \(g\mid V_d\). Divisibility here holds over the ordinary integers, since a rational algebraic integer is integral. Otherwise the two evaluations of \(z^{ab/d}\) give opposite signs, forcing \(g\mid2\).

The sequence increases strictly for positive indices. Its only value below 3 is \(V_1=1\) in the Fibonacci case. Consequently any quotient as in the theorem has \(b=am\) with odd \(m\ge3\), except possibly when \(V_a=1\). The latter case is already covered by the preceding result for ordinary Lucas numbers.

### Construction

Write the quotient as \(V_{rm}/V_r\), with \(m\ge3\) odd.

* If \(3\nmid r\), then \(T=V_r\) is odd. Taking \(\alpha^r,\beta^r\) as the new roots gives an allowed recurrence with trace \(T\) and root product \(\varepsilon^r\). The desired ratio is its companion at odd index \(m\) divided by its trace. The preceding proof for index multiplier two already constructs a solution for precisely this reduced input when \(3\nmid m\). If \(3\mid m\) the ratio is even.
* If \(3\mid r\) and \(3\nmid m\), write \(r=3^a s\) with \(3\nmid s\). Then both \(V_{sm}\) and \(V_r\) divide \(V_{rm}\), and their greatest common divisor is \(V_s\). Hence \(V_{sm}/V_s\mid V_{rm}/V_r\). Scale from this divisor, which is solved by the first case.
* If \(3\mid r,m\), use the divisor
  \[
  v=\frac{V_{3r}}{V_r}=V_r^2-3\varepsilon^r.
  \]
  Here \(V_r\) is even, so \(\varepsilon^r=-1\) gives \(v\equiv3\pmod4\). Suppose \(\varepsilon^r=1\). Again write \(r=3^a s\) with \(3\nmid s\), and let \(y=V_s\). Then \(\varepsilon^s=1\) and \(y\ge3\) is odd. We have
  \[
  y(y^2-3)=V_{3s}\mid V_r.
  \]
  If \(3\mid y\), then \(3\mid v\). Otherwise \(q=(y^2-3)/2\) satisfies \(q\equiv2\pmod3\) and divides \(V_r/2\), hence also \(x=(v+3)/4=(V_r/2)^2\). The denominators
  \[
  x,\quad \frac{vx(q+1)}3,\quad \frac{vx(q+1)}{3q}
  \]
  give a solution for \(v\). Scale to the full quotient.

This exhausts the cases. \(\square\)

## Quotients between the two sequences

The preceding results also give the following consequence for each allowed trace and sign. Let \(a,b\) be positive indices. Every integer greater than 1 of either form
\[
 \frac{H_b}{V_a},\qquad \frac{V_b}{H_a}
\]
is solved, apart from the trace \(t\) itself. Hence for the ordinary Fibonacci and Lucas sequences **all four types of integral quotients greater than 1** are covered when both indices are positive.

We use \(H_{2d}=H_d V_d\) and
\[
 V_d=tH_d+2\sigma H_{d-1}.
\]
The second identity gives \(\gcd(H_d,V_d)\mid2\) by coprimality of adjacent terms. It also gives \(V_d>H_d\), except at \(d=t=1\) for the plus sign. For the minus sign use \(t\ge3\) and \(H_{d-1}<H_d\).

**First quotient.** If \(V_a=1\) we have an ordinary Fibonacci number. Otherwise, since \(V_a\mid H_b\), strong divisibility gives
\[
 V_a\mid\gcd(H_b,H_{2a})=H_{\gcd(b,2a)}.
\]
Every proper divisor of \(2a\) is at most \(a\), so \(V_a>H_a\) forces \(2a\mid b\). If \(b>2a\), scale from the solved divisor \(H_b/H_{2a}\). If \(b=2a\), the quotient is \(H_a\) itself.

**Second quotient.** If \(H_a=1\) this is a companion value, covered for \(b\ge2\). If \(H_a=2\), the sequence is Fibonacci and \(a=3\). Now \(V_b=L_b\) is even, so \(3\mid b\). For odd \(b\), \(L_3=4\mid L_b\) and \(L_b/2\) is even. For even \(b\), \(L_{2^{\nu_2(b)}}\) is an odd divisor of \(L_b\) congruent to 3 modulo 4, hence divides \(L_b/2\).

Suppose \(H_a>2\). Since \(H_a\mid V_b\mid H_{2b}\), strong divisibility implies \(a\mid2b\). But \(a\nmid b\), since otherwise \(H_a\mid\gcd(H_b,V_b)\mid2\). Thus \(a=2d\) with \(d\mid b\) and \(b/d\) odd. In particular
\[
 H_d\mid \gcd(H_b,V_b)\mid2.
\]
If \(H_d=1\), then \(H_a=V_d\), reducing to a companion quotient. If \(H_d=2\), the sequence is Fibonacci, \(d=3\) and \(H_a=F_6=8\). But \(b\) is an odd multiple of 3. For such indices \(L_b\equiv4\pmod8\), by the repeating block \(2,1,3,4,7,3,2,5,7,4,3,7\) from index zero. This contradicts \(H_a\mid V_b\), completing the proof. \(\square\)

For the ordinary Fibonacci and Lucas sequences this also covers index zero. A zero numerator yields no admissible input, and the value \(V_0=L_0=2\) can be replaced by \(F_3\) in either position. Thus the two sequences may be used interchangeably in the numerator and denominator, as claimed.

\clearpage

# A complete construction for binary geometric sums

Write \(R_m(U)=1+U+\cdots+U^{m-1}\).

**Theorem.** For all integers \(a\ge1\) and \(m\ge2\), there is an explicit three-term decomposition of \(4/n\) for
\[
 \boxed{n=R_m(2^a)=\frac{2^{am}-1}{2^a-1}}.
\]
These are exactly the numbers whose binary expansion consists of \(m\) ones with a fixed gap of \(a-1\) zeros between consecutive ones. The construction uses integer powers and greatest common divisors. It requires no primality tests or factorization. For each fixed \(a\ge3\), every finite list of standard Erdős–Straus congruences misses infinitely many of these inputs.

## Two elementary identities

If \(q\mid cn+b\) and \(q+1=4Mbc\), with all parameters positive integers, put \(D=(cn+b)/q\). Then
\[
 4MbcD=cn+b+D,\qquad
 \frac4n=\frac1{MbD}+\frac1{Mnbc}+\frac1{MnDc}.
 \tag{1}
\]
Also, if \(N\mid n\), multiplying all denominators for \(4/N\) by \(n/N\) gives denominators for \(4/n\).

We use the following geometric identity. For integers \(U\ge2\), \(c,m\ge1\) with \(\gcd(c,m)=1\),
\[
 R_m(U)\mid R_m(U^c).
 \tag{2}
\]
Indeed \(U^m\equiv1\pmod{R_m(U)}\). The exponents \(0,c,\dots,(m-1)c\) run through every class modulo \(m\), so the sum on the right is congruent to \(R_m(U)\).

## Construction

Write \(a=Ac\), where every prime dividing \(A\) divides \(m\) and \(\gcd(c,m)=1\). Starting with \(c=a\), repeatedly divide \(c\) by \(\gcd(c,m)\) until the gcd equals 1, and then take \(A=a/c\). This gives
\[
 \gcd(A,m+1)=1 .
\]
Set
\[
 U=2^A,\qquad N=R_m(U),\qquad q=2^{m+1}-1,\qquad L=n/N.
\]
The integer \(L\) is positive by (2). The same identity with length \(m+1\), base 2 and exponent \(A\) gives
\[
 q=R_{m+1}(2)\mid R_{m+1}(U)=UN+1.
\]
Take \(y\in\{1,\ldots,m\}\) to be the residue of \(A\) modulo \(m+1\). Since \(2^{m+1}\equiv1\pmod q\), we have \(q\mid 2^yN+1\).

* If \(y<m\), take \(b=1,\ c_0=2^y,\ M=2^{m-1-y}\).
* If \(y=m\), multiply the last congruence by 2 to get \(q\mid N+2\). Take \(b=2,\ c_0=1,\ M=2^{m-2}\).

In both cases \(q+1=4Mbc_0\). Put \(D=(c_0N+b)/q\). Formula (1) and scaling give the explicit denominators
\[
 \boxed{LMbD,\quad LMNbc_0,\quad LMNDc_0}.
\]
This covers \(m=2\) as well, including \(N=3\) when \(A=1\). \(\square\)

For example, \(a=6,m=3\) gives \(n=4161\), \(A=3\), \(N=73\), \(q=15\), \(y=3\), \(L=57\) and \(D=5\). The denominators are \(1140,16644,41610\). A prime example is \(a=8,m=2\), giving \(n=257\) and denominators \(74,514,9509\).

## Why a finite congruence list cannot cover the sequence

Fix \(a\ge3\), put \(U=2^a\), and let \(B\) be an arbitrary positive modulus. Write \(B=2^j B_0\) with \(B_0\) odd. For infinitely many \(m\ge2\),
\[
 U^{m-1}\equiv1\pmod{(U-1)B_0}
\]
by taking \(m-1\) to be a multiple of the multiplicative order. Then \(R_m(U)-1=U(U^{m-1}-1)/(U-1)\) is divisible by \(B_0\). Also \(R_m(U)\equiv1\pmod8\) for every \(m\), so it is a square unit modulo every power of 2. Hence these inputs are square units modulo \(B\). Take \(B\) to be the least common multiple of the displayed moduli in a finite list of the seven families of [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010). By their polynomial square obstruction, none of those congruences can apply. This argument concerns the congruences themselves and does not require any of the inputs to be prime.

## Three-term binary expansions with subtraction

The same elementary test also works for several infinite families
\[
 n=2^M-2^R+1,\qquad M>R\ge1.
\]
For any integer \(d\ge3\), put \(q=2^d-1\). The following sufficient conditions on index residues give the parameters of (1) directly.

| \(M\bmod d\) | \(R\bmod d\) | Divisibility | \(b\) | \(c\) |
|---|---|---|---|---|
| 0 | 2 | \(q\mid n+2\) | 2 | 1 |
| 1 | 2 | \(q\mid n+1\) | 1 | 1 |
| \(d-1\) | 1 | \(q\mid 2n+1\) | 1 | 2 |

Indeed \(2^d\equiv1\pmod q\), and in the last row \(2^{d-1}\) is the inverse of 2. In all rows take \(M_0=(q+1)/(4bc)\) in place of the multiplier \(M\) of (1).

In particular, for every integer \(r\ge2\), take \(d=3r-1\) in the third row. It gives
\[
 \boxed{n=8^{2r-1}-8^r+1},\qquad
 q=2^{3r-1}-1,\quad D=(2n+1)/q,\quad M_0=2^{3r-4}.
\]
The denominators are \(M_0D,2M_0n,2M_0nD\). Again no finite list of the standard congruences suffices. Given \(B=2^jB_0\) as above, choose \(r\) arbitrarily large with \(8^{r-1}\equiv1\pmod{B_0}\). Then \(n-1=8^r(8^{r-1}-1)\) is divisible by \(B\).

A different elementary subfamily permits every base \(u\equiv2\pmod4\). For \(m>r\ge2\) with \(m\) odd and \(r\) even, \(n=u^m-u^r+1\) satisfies \(u+1\mid n+1\). Thus (1) applies with \(q=u+1\), \(M=(u+2)/4\) and \(b=c=1\). For each fixed such pair \(m,r\) with \(r\ge4\), choose \(u\equiv2\pmod4\) arbitrarily large and divisible by \(B_0\). This gives \(n\equiv1\pmod{B_0}\) and \(n\equiv1\pmod8\), hence the same obstruction to a finite congruence list.

## Both divisibility patterns for every binary geometric sum

For each \(n=R_m(2^a)\) above there is a representation with exactly one denominator divisible by \(n\) and another with exactly two. This holds also at composite inputs. The following algorithm still needs only gcds and arithmetic.

Let \(g=\gcd(a,m)\) and choose the shorter length
\[
 h=\begin{cases}m,&g=1,\\g,&g>1.\end{cases}
\]
Since \(h\mid m\), the number \(R_h(2^a)\) divides \(n\), by grouping the original sum into blocks of length \(h\). Run the first construction with \(h\) in place of \(m\). It produces \(A\) and \(N=R_h(2^A)\mid n\). If \(g=1\) then \(A=1\). Otherwise \(h\mid A\), since \(h\mid a\) and the procedure removes only factors coprime to \(h\).

* If \(A=1\), then \(N=2^h-1\). Take \(x=(N+1)/4\). The triples
\[
 (x,Nx+1,Nx(Nx+1)),\qquad(x,2Nx,2Nx)
\]
have the two required patterns, by splitting the remainder \(1/(Nx)\).
* If \(A=2\) then \(h=2\) and \(N=5\). Take \((2,4,20)\) and \((2,5,10)\).
* If \(A\ge3\) let \(q=2^{h+1}-1\), \(y=A\bmod(h+1)\) and \(b,c_0,D\) be as in the first construction at length \(h\). We claim \(4bc_0\mid N-1\). Indeed \(2^A\mid N-1\). When \(y=h\) we have \(4bc_0=8\). When \(y<h\), the inequality \(A\ge h\) implies \(A-y\ge h+1\), so \(4bc_0=2^{y+2}\mid2^A\).

In this last case the first construction at \(N\) gives the two-multiple pattern. Its first denominator \(MbD\) is coprime to \(N\), since \(Mb\) is a power of two and \(D\mid c_0N+b\) with \(b\) a power of two. For the one-multiple pattern put
\[
 M'=(q+N)/(4bc_0).
\]
This is integral by the claim and \(4bc_0\mid q+1\). As \(4M'bc_0D=N(c_0+D)+b\), take the triple
\[
 \boxed{M'bc_0,\quad M'bD,\quad M'c_0DN}.
\]
Since \(q\mid c_0N+b\) as well, \((q,N)=1\), so \((M',N)=1\). This proves that just the last denominator is divisible by \(N\).

In all cases scale both triples by \(n/N\). A scaled denominator is divisible by \(n\) exactly when the unscaled denominator is divisible by \(N\), as required.

## Verification

Run **python3 check-powers.py** for exact arithmetic tests, or give the two arguments \(a,m\) in that order for a single geometric sum. For example **python3 check-powers.py 6 3** constructs the example at 4161. The checks include both divisibility patterns at all 5056 inputs with \(1\le a\le64\), \(2\le m\le80\), plus 33258 admissible binary index and modulus triples, 299 terms of the base-eight sequence and 4750 varying-base triples. The test ranges may overlap.

\clearpage

# Binary positions with one deficient column

**Theorem.** Fix an integer \(t\ge1\). Group the positions of a binary expansion into \(d\ge3\) columns by their residues modulo \(d\), numbering the units bit 0. Let \(\mathcal D_t\) consist of positive integers for which some \(d\) gives exactly \(t\) ones in each column except for a single column with \(t-1\) ones. Then every \(n\in\mathcal D_t\) admits an explicit decomposition of \(4/n\) into three positive unit fractions.

For every fixed integer \(B\ge1\) and every residue class \(v\bmod B\),
\[
 \#\{n\le X:n\in\mathcal D_t,\ n\equiv v\pmod B\}
 \asymp_{t,B} X^{\gamma_t}\log X,
 \qquad
 \gamma_t=\max_{k\ge t}\frac{\log_2\binom{k}{t}}{k}.
\]
Here \(\gamma_1=\log_2(3)/3\approx0.52832\), and \(\gamma_t\to1\) as \(t\to\infty\). The result counts all inputs, without a primality assumption.

For \(t=1\), the rule simply requires that the positions of the \(m\ge2\) ones are pairwise distinct modulo \(m+1\). More generally the total number of ones is \(td-1\), which determines \(d\) from the input and \(t\).

Taking \(v=1\) and \(B\) the least common multiple of the displayed moduli in any fixed finite list from the seven standard congruence families gives the same lower bound for inputs missed by that list, by the square obstruction in [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010).

## Construction, including larger numerators

Put \(q=2^d-1\). If column \(h\in\{0,\ldots,d-1\}\) is deficient, then
\[
 n\equiv t\sum_{i=0}^{d-1}2^i-2^h\equiv-2^h\pmod q.
\]
Consequently both \(n+2^h\) and \(2^{d-h}n+1\) are divisible by \(q\). Take \((b,c)=(2^h,1)\) or \((1,2^{d-h})\), whichever minimizes \(bc\). For **any** \(1\le j\le\max(h,d-h)\), put
\[
 M=\frac{q+1}{2^jbc},\qquad D=\frac{cn+b}{q}.
\]
These are positive integers, so \(2^jMbcD=cn+b+D\) gives
\[
 \boxed{\frac{2^j}{n}=\frac1{MbD}+\frac1{Mnbc}+\frac1{MnDc}}.
\]
In particular every \(1\le j\le\lceil d/2\rceil\) works, including \(j=2\).

In the [binary geometric sum construction](#a-complete-construction-for-binary-geometric-sums), \(N=R_m(2^A)\) has \(\gcd(A,m+1)=1\). Thus its bit positions \(0,A,\ldots,(m-1)A\) are distinct modulo \(m+1\). Applying this argument at \(d=m+1\) and scaling by \(n/N\) also solves \(2^j/n\) for every binary geometric sum \(n=R_m(2^a)\) and every \(1\le j\le\lceil(m+1)/2\rceil\).

## The maximizing column height

Let \(\lambda=2^{\gamma_t}\). The maximum exists since \(\log\binom{k}{t}=O_t(\log k)\), and some value is positive. It occurs at a unique integer \(K>t\). Indeed the consecutive ratios \(\binom{k+1}t/\binom{k}t=(k+1)/(k+1-t)\) strictly decrease. Once \(\binom{k+1}t^{1/(k+1)}\le\binom{k}t^{1/k}\), this ratio is at most \(\binom{k+1}t^{1/(k+1)}\), so strict decrease of the roots follows after that step. Equality at adjacent integers would make the common root the rational number \((k+1)/(k+1-t)\), whose \(k\)-th power is an integer. This would make it an integer, impossible since it lies strictly between 1 and 2.

When \(t=1\) maximizing \((\log k)/k\) gives \(K=3\). In general \(\binom{2t}t\ge 2^{2t}/(2t+1)\), so \(\gamma_t\to1\).

## Lower count in every progression

Write \(B=2^j B_0\) with \(B_0\) odd. Put \(L=\lfloor\log_2 X\rfloor\), and let \(T\) be the multiplicative order of 2 modulo \(B_0\), taking \(T=1\) when \(B_0=1\). Choose the largest \(d\le L/K\) congruent to 1 modulo \(T\). Thus \(d=L/K+O_{t,B}(1)\), and \(2^d-1\equiv1\pmod{B_0}\).

Use the positions from 0 through \(Kd-1\). Column \(i\) consists of \(i,i+d,\ldots,i+(K-1)d\). Choose \(t\) positions in every column except for the deficient one. Each resulting integer belongs to \(\mathcal D_t\) and is less than \(2^{Kd}\le X\).

Let \(k=\lceil\log_2 B_0\rceil\), and take \(X\) large enough that \(d>j+k\). The deficient column can be chosen in \(d-j-k\) ways outside the first \(j+k\) columns. Use any one fixed pattern of \(t-1\) positions there.

* In the first \(j\) columns choose whether to include position \(i\) according to bit \(i\) of the residue \(v\bmod2^j\). Fill the column to \(t\) ones with higher positions. This is possible since \(K>t\).
* Reserve the next \(k\) columns. The remaining ordinary columns can each be filled in \(\binom Kt\) ways independently.
* In each reserved column, select \(t-1\) positions among the highest \(K-2\), then choose between \(i\) and \(i+d\). Relative to always choosing \(i\), the possible increments are
\[
 2^j(2^d-1)w,\qquad 0\le w<2^k.
\]
The coefficient is a unit modulo \(B_0\), and \(2^k\ge B_0\). Thus one can enforce the required class modulo \(B_0\) while leaving the low bits unchanged. For \(B_0=1\) there is nothing to enforce.

By uniqueness of binary expansion this gives at least \((d-j-k)\binom Kt^{d-j-k-1}\) distinct inputs. Since \(\binom Kt=\lambda^K\) and \(Kd=L+O_{t,B}(1)\), this proves the lower bound.

## Matching upper count

Use \(L'=\lfloor\log_2 X\rfloor+1\) positions. From uniqueness of \(K\) there exists \(0<\rho<1\), depending only on \(t\), such that
\[
 \binom{k}{t}\le\lambda^k\rho^{|k-K|}\quad(k\ge t).
\]
Indeed, for \(k\ne K\) the quantities \((\binom{k}{t}/\lambda^k)^{1/|k-K|}\) are strictly below 1 and converge to \(1/\lambda<1\).

For \(d\le L'/t\), group the positions by their residues modulo \(d\) and let \(k_i\ge t\) be the column sizes. Replacing \(t\) ones in one column by \(t-1\) changes its count by a factor \(t/(k_i-t+1)\le t\). As \(\sum_i k_i=L'\), the count for this \(d\) is at most
\[
 td\prod_i\binom{k_i}{t}
 \le td\,\lambda^{L'}\rho^{|L'-Kd|}.
\]
Summing the geometric tails gives \(O_t(L'\lambda^{L'})\). If \(td>L'\) the required \(td-1\) ones can fit only when every position is occupied, giving at most one further integer. This proves the upper bound.

## Computational checks

Run **python3 check-digits.py** to verify the cleared identities for 1,088,798 patterns with \(1\le t\le5,\ 3\le d\le6\), using \(t+1\) positions per column. The script also compares direct enumeration below \(2^{14}\) with the exact column count. These checks illustrate the construction. The proof uses no computational assumptions.

\clearpage

# More shifts and bases for the original recurrence

Let \(T_0(u)=1,\ T_1(u)=u,\ T_{j+2}(u)=2uT_{j+1}(u)-T_j(u)\), the Chebyshev polynomials of the first kind evaluated at an integer \(u\ge2\). Fix \(m>r\ge1\). We first recall enough of the earlier result to make the shift extensions self-contained. Put
\[
 n=T_m(u)-T_r(u)+1.
\]

## The starting result

If \(u\equiv3\bmod4\) and \(r\) is odd, a solution exists when \(m\) is even, when \(r\mid m\), or when \(\nu_3(m)<\nu_3(r)\). Here \(\nu_p\) denotes the exponent of a prime in a positive integer. This covers every \(m>r\) when \(r=3^i\) for \(i\ge0\). This statement is the earlier recurrence theorem, included here for reference.

Write \(S_j=T_j(u)=(w^j+w^{-j})/2\) for \(w=u+\sqrt{u^2-1}\). Thus \(T_a(S_b)=S_{ab}\) and \(2S_a S_b=S_{a+b}+S_{|a-b|}\). Modulo 8 the even indices give 1 and the odd indices give \(u\), by the recurrence. Even \(m\) therefore give \(n\equiv3\bmod4\).

For odd \(m\) divisible by \(r\) put \(t=m/r,\ U=S_r,\ s=2U-1\). Of the two consecutive integers \((t-1)/2,(t+1)/2\) let \(e\) be the even one and let \(h\) be the largest power of two dividing \(e\). Then \(D=T_h(U)\) divides \(T_e(U)\), since \(T_{e/h}\) is an odd polynomial with integer coefficients. Put \(b=2D\). We have
\[
 n+s=T_t(U)+U=2T_{(t-1)/2}(U)T_{(t+1)/2}(U)=bq
\]
with \(q\) a positive integer. Repeated use of \(2T_2(X)+1=(2X-1)(2X+1)\) gives \(s\mid b+1\). Hence \(q\equiv-n\bmod s\). Also \(D\equiv1\bmod4\) and \((n+s)/2\equiv U\bmod4\), giving \(q\equiv3\equiv-n\bmod4\). With \(M=(n+q)/(4s)\), the triple \(bnM,sM,bsM\) works since \(4bsM=bn+n+s\).

For odd \(m\) with \(\nu_3(m)<\nu_3(r)\), put \(d=3^{\nu_3(m)},\ V=S_d,\ q=2V+1\equiv7\bmod8\). Modulo \(q\), the sequence \(T_j(V)\) repeats \(1,-1/2,-1/2\). Hence \(S_m\equiv-1/2,\ S_r\equiv1\), giving \(q\mid2n+1\). Put \(b=(2n+1)/q,\ M=(q+1)/8\) and use \(Mb,2Mn,2Mbn\), since \(8Mb=2n+b+1\).

## All even bases with twice a power of three

**Theorem.** For *every even* \(u\ge2\) and \(r=2\cdot3^i\) with \(i\ge0\), all \(m>r\) work. For odd \(m\), \(S_m\) is even and \(S_r\) is odd by the recurrence modulo 2. Thus \(n\) is even and \(n/2,n,n\) work. For even \(m\) the composition identity gives
\[
 n=T_{m/2}(2u^2-1)-T_{3^i}(2u^2-1)+1.
\]
Now \(2u^2-1\equiv3\bmod4\), so the starting result applies. This extension gives new parameter choices. Its even-index values are already in the earlier family after changing the base.

## A second construction using even indices

**Theorem.** Let \(u\ge2\) and \(v\ge3\) be integers with \(v\equiv0,3\bmod4\) and \(2v-1\mid 4u^2-1\). Choose any \(j\ge1\) and any positive integer \(A\equiv1\bmod4\). Then the input
\[
 n=1+2v\big(A T_{2j}(u)-1\big)
\]
is soluble. For example, taking \(A=1\), \(u=v=3\) solves \(1+96B_j^2\), where \((3+2\sqrt2)^j=T_j(3)+2B_j\sqrt2\). Indeed \(T_{2j}(3)-1=16B_j^2\).

**Proof.** Let \(h\) be the largest power of two dividing \(2j\). Put \(D=T_h(u),\ s=2v-1,\ b=2D\). The polynomial identity above gives \(s\mid b+1\), and \(D\) is odd. We have \(n+s=bq\) with \(q=vA T_{2j}(u)/D\). The quotient \(T_{2j}(u)/D\) is integral and \(1\bmod4\), since it equals \(T_l(D)/D\) for \(l=2j/h\) odd and \(T_l(D)\equiv D\bmod4\) at odd \(D\).

For \(v\equiv3\bmod4\) we have \(q\equiv3\equiv-n\bmod4\). As \(q\equiv-n\bmod s\), the first construction with \(M=(n+q)/(4s)\) applies. For \(4\mid v\) put \(x=(n+s)/4=b(q/4)\). Use
\[
 x,\qquad nx(b+1)/s,\qquad nx(b+1)/(bs).
\]
They are integers and the final two reciprocals sum to \(s/(nx)\). \(\square\)

\clearpage

# Chebyshev differences with shifts 5, 7 and their products

Write \(T_0(x)=1\), \(T_1(x)=x\), \(T_{j+2}(x)=2xT_{j+1}(x)-T_j(x)\).
Assume throughout that \(u\ge3\), \(u\equiv3\pmod4\), \(r\) is positive and odd, and \(m>r\). Let
\[
 n=T_m(u)-T_r(u)+1.
\]
Call an input solved if \(4/n\) is a sum of three positive unit fractions.

**Unequal exponents of 3.** For every such base and every odd \(r\), all indices with \(\nu_3(m)\ne\nu_3(r)\) are solved.

The even case and the case \(\nu_3(m)<\nu_3(r)\) follow from the construction of Section 5. For the other direction take \(m\) odd, \(d=3^{\nu_3(r)}\), \(V=T_d(u)\), and \(b=2V-1\). Since \(T_j(u)\equiv u\pmod8\) for odd \(j\), we have \(b\equiv5\pmod8\) and \(n\equiv1\pmod8\). Modulo \(b\) the base \(V\) equals \(1/2\), so the recurrence gives the repeating sequence
\[
  1,\quad 1/2,\quad -1/2,\quad -1,\quad -1/2,\quad 1/2.
\]
As \(m/d\equiv3\pmod6\) and \(r/d\equiv\pm1\pmod6\), composition yields
\[
 n=T_{m/d}(V)-T_{r/d}(V)+1\equiv -1-1/2+1=-1/2\pmod b.
\]
Consequently \(q=(2n+1)/b\) is integral and \(q\equiv3\cdot5\equiv7\pmod8\).
Put \(M=(q+1)/8\). Since \(8Mb=2n+1+b\), the denominators \(Mb,2Mn,2Mbn\) give the desired representation. This extends the unequal-exponent condition to both directions.

**Theorem 1.** At \(u=3\) all indices \(m>r\) are solved for each of \(r=5,7,15\).
For each \(r\) the same holds throughout the progression \(u\equiv3\pmod{M_r}\), where

| \(r\) | \(M_r\) |
|---|---|
| 5 | 10360648677542979116313086834760 |
| 7 | 769938271634832300 |
| 15 | 117377898924 |

**Theorem 2.** There is a common arithmetic progression of bases \(u\) for which all indices \(m>r\) are solved for every
\[
 r=3^a d,\qquad a\ge0,\quad d\mid 5^3\cdot7^2\cdot11\cdot13\cdot17\cdot19.
\]
Only some of the defining congruences are needed for a particular \(d\). For example, the extra condition \(u\equiv-2\pmod{19}\) suffices for every \(r=5\cdot3^a\). The two extra conditions \(u\equiv-26\pmod{71}\), \(u\equiv-49\pmod{83}\) suffice for every \(r=7\cdot3^a\).

The next two proofs use the construction of Section 5 for even \(m\), for \(r\mid m\), and for \(\nu_3(m)<\nu_3(r)\). The remaining cases admit finite congruence tests. A short exact verifier **cover-shifts.py** checks both tables using only Python's standard library.

## Two tests

For \(q=4h-1\ge3\), call \(n\) a hit if
\[
 n\equiv0\pmod q\quad\text{or}\quad
 n\equiv-4e\pmod q\quad\text{for some } e\mid h^2.
\]
A multiple of \(q\) is solved by scaling the denominators \(h,2qh,2qh\) for \(q\). In the other case write \(e=ka^2\) with \(k\) squarefree, so \(h=kac\) for an integer \(c\ge1\). Then \(q\mid nc+a\), since \(4ec=4ha\). Taking \(b=(nc+a)/q\) gives \(4kabc=nc+a+b\) and denominators
\[
 kab,\quad nkac,\quad nkbc.
\]
For the four moduli \(q=13,53,101,509\) we count only the residue zero as a hit. The first is a hit modulo 7 and the other three are hits modulo 3, so scaling solves their multiples.

A second test uses \(X=(n+q)/4\) when this is integral and \(\gcd(n,q)=1\), with \(q\equiv3\pmod4\). For any \(D\mid(nX)^2\) satisfying \(D\equiv-nX\pmod q\), the complementary divisor \(E=(nX)^2/D\) satisfies the same congruence, since \(nX\) is a unit modulo \(q\). The denominators are
\[
 X,\qquad (nX+D)/q,\qquad (nX+E)/q.
\]
The last two reciprocals sum to \(q/(nX)\) by \(DE=(nX)^2\).

## Proof of Theorem 1

In each row of the next table, take the indicated period \(L\). Start with odd \(0<m<L\) satisfying \(r\nmid m\), and additionally \(3\mid m\) if \(r=15\). Remove every hit for the listed moduli. Each of these moduli divides \(M_r\).

| \(r\) | \(L\) | moduli | residues remaining |
|---|---|---|---|
| 5 | 7560 | 7, 11, 13, 39, 53, 71, 83, 87, 139, 159, 419, 2159, 4607, 28783, 34055, 140063, 171039 | \(\pm761\) |
| 7 | 420 | 7, 11, 31, 39, 59, 71, 639, 695 | \(\pm67\) |
| 15 | 420 | 39, 71, 87, 139, 143, 239 | none |

Here is how to verify the finite computation. Start with \((v,w)=(1,3)\) modulo \(M_r\). For indices \(i=0,\ldots,L-1\), store \(v_i=v\) and replace the pair by \((w,6w-v)\) modulo \(M_r\). The final pair is \((1,3)\) in each case. For each candidate \(m\) test \(v_m-v_r+1\) against the moduli in its row, enumerating \(e\) as the products of two divisors of \(h\). These products give every divisor of \(h^2\) by splitting the prime exponents. Since \(2r\mid L\), periodicity preserves all the index conditions. The recurrence is unchanged modulo \(M_r\) for all the asserted bases.

For the remaining residues in the first two rows, the same recurrence computation gives

| \(r\) | \(q\) | \(g\) | \(n\bmod q\) | \(n\bmod 4g\) |
|---|---|---|---|---|
| 5 | 95 | 34 | 61 | 41 |
| 7 | 8799 | 31075 | 1303 | 115501 |

Both \(q\) and \(4g\) divide \(M_r\). In each row \(\gcd(n,q)=1\) and \(g\mid X=(n+q)/4\).
For \(r=5\) take \(D=gX\). It divides \(X^2\) and \(q\mid n+g\).
For \(r=7\) put \(b=g^2/5=193131125\), \(D=nb\). Then \(b\mid X^2\) and \(q\mid 4b+n\).
Thus \(D\equiv-nX\pmod q\) in both rows and the second test finishes the proof.

## Proof of Theorem 2

For each prime power \(p^j\) dividing \(d\), impose every condition in its row of this table. An entry \((q,z)\) means \(u\equiv z\pmod q\). All thirty moduli are odd and pairwise coprime. Hence the whole table together with \(u\equiv3\pmod4\) defines a single arithmetic progression by the Chinese remainder theorem.

| \(p^j\) | \((q,z)\) |
|---|---|
| 5 | (19,−2) |
| 25 | (599,555), (2099,−1355) |
| 125 | (61751,32794), (260999,−152107) |
| 7 | (71,−26), (83,−49) |
| 49 | (7643,−7353), (31751,−28377), (44687,−42851) |
| 11 | (23,−7), (43,−11), (67,−19) |
| 13 | (311,−192), (103,−90), (131,87) |
| 17 | (239,−101), (101,−2), (271,−67), (509,−97), (647,63), (1259,511) |
| 19 | (419,358), (607,−222), (151,−94), (191,−35), (227,223), (911,127), (1063,−727), (1103,−259) |

The finite certificate for a row consists of two assertions.

1. For each pair, the recurrence at base \(z\) modulo \(q\) returns to \((1,z)\) in \(2p^j\) steps.
2. For each odd \(1\le i<2p\) except \(p\), at least one pair in the row yields a hit modulo its \(q\) for
\[
 T_{i p^{j-1}}(z)-T_{p^j}(z)+1.
\]

The loop in `verify_rows()` checks both assertions. For example, the first row follows by hand from \(T_5(2)=362\equiv1\pmod{19}\), \(T_6(2)=1351\equiv2\pmod{19}\) and \(T_j(-2)=(-1)^jT_j(2)\). The hit is zero when \(i\equiv\pm1\pmod5\), and \(-5\equiv-4\cdot25\pmod{19}\) when \(i\equiv\pm2\pmod5\).

Now suppose \(m\) is odd, \(r\nmid m\), and \(3^a\mid m\). Some prime \(p\mid d\) satisfies \(\nu_p(m)<\nu_p(d)\). Put \(j=1+\nu_p(m)\). Then \(r\equiv p^j\pmod{2p^j}\), while \(m\equiv ip^{j-1}\pmod{2p^j}\) for an odd \(i\ne p\) in the stated range. The two assertions give a hit for \(n\). This proves the result for every allowed \(a,d,m\).

These certificates leave other bases and unrestricted shifts open. In particular no finite test requiring \(n\not\equiv1\) at one of finitely many fixed moduli can cover all bases and all odd indices. Taking \(u\equiv-1\) modulo all those moduli and modulo 4 gives \(T_m(u)\equiv T_r(u)\equiv-1\) at every modulus for odd \(m,r\).

\clearpage

# Bases divisible by four and normalized Chebyshev shifts

Let \(T_i\) denote the Chebyshev polynomials of the first kind, with
\(T_0(X)=1,\ T_1(X)=X,\ T_{i+2}(X)=2XT_{i+1}(X)-T_i(X)\).
The following construction applies to two more families. In each one the input sequence takes the value 1 at its starting index. The proof uses a varying subindex, with no need to factor the input.

## A normalized recurrence

Take \(w\ge2\), and define
\[
 B_0=1,\qquad B_1=2w-1,\qquad B_{j+2}=2w B_{j+1}-B_j.
\]
Choose a positive integer \(k\) for which \(2k-1\mid 2w+1\), subject to either of the following conditions.

* \(k\equiv0\bmod4\).
* \(k\equiv3\bmod4\) and \(w\) is odd.

**Theorem.** Every \(j\ge1\) gives a solution of Erdős–Straus at
\[
 n=1+k(B_j-1).
\]
The \(B_j\) are strictly increasing and \(B_1>1\), so these are all valid inputs. They are all \(1\bmod4\).

For example, \(k=w+1\) works whenever \(w\equiv3\bmod4\), giving the adjacent-index family
\[
 n=T_{j+1}(w)+T_j(w)-w,\qquad j\ge1.
\]
Indeed \(T_{j+1}(w)+T_j(w)=(w+1)B_j\) by the recurrence and the first two values. The normalized theorem also allows \(k=3\) for all odd \(w\equiv2\bmod5\), and \(k=4\) for all \(w\equiv3\bmod7\).

### Proof

Set \(v=\sqrt{(w+1)/2}\), so \(T_2(v)=w\). The recurrence gives
\[
 B_j=\frac{T_{2j+1}(v)}{v}.
\]
This holds even if \(v\) is irrational. Indeed the right side has initial values \(1,2w-1\) and obeys the same recurrence by the Chebyshev product formula.

Put \(s=2k-1\). Of \(j,j+1\), denote the even one by \(e=2^h l\) with \(l\) odd and \(h\ge1\), and the odd one by \(o\). Set
\[
 D=T_{2^{h-1}}(w)=T_{2^h}(v),\qquad
 F=\frac{T_l(D)}{D}\, B_{(o-1)/2}.
\]
These are positive integers since \(T_l(X)\) is an odd polynomial. The product formula gives
\[
 n+s=k(B_j+1)=2k\,T_e(v)\frac{T_o(v)}{v}=2k D F.
\]
Also \(s\mid 2D+1\) since \(s\mid 2w+1\) and \(2T_2(X)+1=(2X-1)(2X+1)\). Put \(b=2D\), so \(s\mid b+1\).

If \(4\mid k\), then \(x=(n+s)/4=b(k/4)F\) is a multiple of \(b\). Use
\[
 \boxed{x,\qquad \frac{nx(b+1)}{s},\qquad \frac{nx(b+1)}{bs}.}
\]
The last two terms in the unit-fraction sum contribute \(s/(nx)\), as required.

If \(k\equiv3\bmod4\) and \(w\) is odd, then \(B_i\equiv1\bmod4\) for every \(i\) by induction. Moreover \(D\) is odd and \(T_l(D)\equiv D\bmod4\) by the Chebyshev recurrence at an odd argument. Hence \(F\equiv1\bmod4\). Write \(q=kF\), so \(n+s=bq\) and \(q\equiv3\equiv-n\bmod4\). Since \(b\equiv-1\bmod s\), also \(q\equiv-n\bmod s\). The number \(M=(n+q)/(4s)\) is a positive integer because \(s\) is odd. Use
\[
 \boxed{bnM,\qquad sM,\qquad bsM.}
\]
The cleared identity is \(4bsM=bn+bq=bn+n+s\). This proves the theorem.

## Consequences for ordinary Chebyshev bases

Take \(w=2u^2-1\) with any integer \(u\ge2\). Then \(B_j=T_{2j+1}(u)/u\). Consequently for each \(k\equiv0,3\bmod4\) with \(2k-1\mid 4u^2-1\), the entire sequence
\[
 \boxed{1+k\left(\frac{T_{2j+1}(u)}u-1\right),\quad j\ge1}
\]
is covered.

1. **Original shifts for \(4\mid u\).** Take \(k=u\). This proves the odd-index part of the original family \(n=T_m(u)-u+1\). For even \(m\ge2\), \(T_m(u)\) is odd and \(n\) is even, which gives the denominators \(n/2,n,n\). Thus every \(m\ge2\) is covered. The same specialization for \(u\equiv3\bmod4\) recovers the known odd-index construction.
2. **Bases \(u\equiv2\bmod4\).** Take \(k=u+1\), since \(2u+1\mid 4u^2-1\). This gives a complete normalized sequence for every such base. At \(u=2\) the first three values are \(37,541,7561\).
3. **Bases \(u\equiv1\bmod4\).** Whenever \(u\equiv\pm2\bmod5\), take \(k=3\). Whenever \(u\equiv\pm3\bmod7\), take \(k=4\). These are infinite sets of bases and every index in each normalized sequence is covered.

These last two conclusions change the multiplier of the normalized trace. They do not establish the original shift \(T_m(u)-u+1\) for every base in those two residue classes.

## Full shifted sequences with a common factor on odd indices

Take \(k\equiv3\bmod4,\ k\ge3\), and \(c\ge1\) with \(c\equiv1\bmod 2k-1\) and \(4\nmid c\). Write \(u=ck\). For every \(m\ge2\) the equation has a solution at
\[
 N_m=T_m(u)-u+c.
\]
If \(m\) is odd, \(N_m/c=1+k(T_m(u)/u-1)\) is covered by the theorem since \(2u\equiv2k\equiv1\bmod 2k-1\). Multiply the three denominators by \(c\).

If \(m\) is even and \(c\) is odd, \(T_m(u)\equiv1\bmod4\) and \(N_m\equiv3\bmod4\). If \(c\equiv2\bmod4\), then \(u\) is even, and \(T_m(u)\equiv-1\bmod4\) for \(m\equiv2\bmod4\), while \(T_m(u)\equiv1\bmod8\) for \(4\mid m\), by \(T_m=2T_{m/2}^2-1\). Since \(c(1-k)\equiv4\bmod8\), we get \(N_m\equiv3\bmod4\) or \(N_m\equiv5\bmod8\). For the former take \(x=(N_m+1)/4\) and the triple \(x,2N_m x,2N_m x\). For the latter take \(x=(N_m+3)/4\) and the triple \(x,N_m x/2,N_m x\).

For example \(k=3,\ c=11\) gives base 33 and shift \(N_m=T_m(33)-22\). Taking \(k=3,\ c=6\) gives base 18 and shift \(N_m=T_m(18)-12\).

## Verification

Running **python3 newbases.py** checks the integer identities for 7,600 normalized inputs, 3,975 original shifts with \(4\mid u\), and 13,588 full shifted inputs. The sets overlap. The computations are checks of the formulas above.

## A second normalized sequence for bases \(1\bmod4\)

For \(w>1,\ w\equiv1\bmod4\), change the initial conditions to
\[
 C_0=1,\qquad C_1=2w+1,\qquad C_{j+2}=2wC_{j+1}-C_j.
\]
If \(k\equiv3\bmod4\) is positive and \(s=2k-1\mid 2w-1\), then **every** \(n=1+k(C_j-1)\), \(j\ge1\), is covered. For instance take \(k=3\) and any \(w\equiv13\bmod20\).

Since \(2w\equiv2\bmod8\), the recurrence gives \(C_j\equiv2j+1\bmod8\). For odd \(j\) we have \(n\equiv3\bmod4\), and for \(j\equiv2\bmod4\) we have \(n\equiv5\bmod8\). The elementary triples in the preceding construction apply.

For \(4\mid j\), use
\[
 C_j+1=2T_{j/2}(w)C_{j/2}.
\]
Indeed \(C_i(w)=(-1)^i B_i(-w)\), and the identity \(B_j(X)+1=2T_{j/2}(X)B_{j/2}(X)\) for even \(j\) follows from the product formula used above. As a polynomial identity it remains true at \(X=-w\). Here \(j/2\) is even. Write \(j=2^h l\) with \(h\ge2,\ l\) odd, and take \(D=T_{2^{h-1}}(w)\). Then \(s\mid2D+1\), first by \(2T_2(w)+1=(2w-1)(2w+1)\), then by repeated doubling. With \(b=2D\),
\[
 q=(n+s)/b=k\,\frac{T_l(D)}{D}C_{j/2}
\]
is an integer congruent to \(3\bmod4\) since \(C_{j/2}\equiv1\bmod4\). As in the first theorem \(M=(n+q)/(4s)\) is integral, and the triple \(bnM,sM,bsM\) works.

\clearpage

# Scaled and shifted Chebyshev families for Erdős–Straus

For an integer \(u\ge2\), let \(S_j=T_j(u)\), with \(T_j\) the first-kind Chebyshev polynomial. Thus \(S_0=1,\ S_1=u,\ S_{j+2}=2uS_{j+1}-S_j\). Call \(n>1\) soluble if \(4/n\) is a sum of three positive unit fractions. The results below give sufficient conditions for solubility. They include families whose values meet the class \(1\) modulo every fixed modulus.

## Two constructions

Given \(a,c,Q>0\) with \(4ac\mid Q+1\) and \(Q\mid nc+a\), put \(d=(Q+1)/(4ac)\) and \(b=(nc+a)/Q\). Then
\[
 (x,y,z)=(abd,nacd,nbcd)
 \tag{1}
\]
works because \(4abcd=nc+a+b\). A second construction uses \(s,b,q>0\) with \(bq=n+s\), \(4s\mid n+q\). Put \(M=(n+q)/(4s)\). Then
\[
 (x,y,z)=(bnM,sM,bsM)
 \tag{2}
\]
works because \(4bsM=bn+n+s\).

## 1. A criterion on the indices alone

Let \(0\le h<r<m\) and suppose **each** of \(r-h,r+h\) divides at least one of \(m-h,m+h\). Both may divide the same one. Put
\[
 L=\frac{m^2-h^2}{r^2-h^2},\qquad
 P=\frac{S_m-S_h}{S_r-S_h}.
\]
Both are positive integers greater than one. Suppose \(L\) has a prime divisor \(p\) satisfying
\[
 \begin{cases}
 p\equiv3\pmod4&\text{if }u\text{ is odd},\\
 p\equiv5,7\pmod8&\text{if }u\text{ is even}.
 \end{cases}
\]
Then the integer
\[
 \boxed{\,n=2P-1=1+\frac{2(S_m-S_r)}{S_r-S_h}\,}
\]
is soluble. More generally there is an explicit \(Q\equiv3\pmod4\) dividing \(P\), and every
\[
 n=1+\frac{(a+1)(S_m-S_r)}{S_r-S_h},
 \qquad a\mid (Q+1)/4,\quad a>0,
 \tag{3}
\]
is soluble.

**Proof.** Introduce the monic polynomials \(V_1(X)=1,\ V_2(X)=X,\ V_{j+2}=XV_{j+1}-V_j\). At \(X=\sqrt{2u+2}\),
\[
 S_i-S_h=\frac{X^2-4}{2}V_{i-h}(X)V_{i+h}(X)\quad(i>h).
 \tag{4}
\]
Indeed write \(X=2\cosh v\), so \(u=\cosh(2v)\) and \(V_j(X)=\sinh(jv)/\sinh v\).

The simple roots of \(V_j\) are \(2\cos(\pi b/j)\) for \(1\le b<j\), by the sine addition formula. Hence for a reduced angle \(b/k\in(0,1)\) the corresponding root occurs precisely when \(k\mid j\). Write
\[
 \Delta(k)=[k\mid m-h]+[k\mid m+h]-[k\mid r-h]-[k\mid r+h].
\]
The index condition gives \(\Delta(k)\ge0\). Indeed, if \(k\) divides both \(r-h\) and \(r+h\), it divides \(2h\), so divisibility of either \(m-h\) or \(m+h\) implies that of both. Therefore
\[
 H(X)=\frac{V_{m-h}(X)V_{m+h}(X)}{V_{r-h}(X)V_{r+h}(X)}
\]
is a polynomial, integral by monic division, and even by \(V_j(-X)=(-1)^{j-1}V_j(X)\). Its values at \(2\) and at \(\sqrt{2u+2}\) give \(L\) and \(P\), using \(V_j(2)=j\) and (4). Both exceed one by monotonicity.

Since \(v_p(L)=\sum_{e\ge1}\Delta(p^e)>0\), choose \(e\) with \(\Delta(p^e)>0\) and set \(d=p^{e-1}\). All roots of \(V_{pd}/V_d\) correspond to reduced denominator exactly \(p^e\). This quotient divides \(H\), and both the factor and the remaining polynomial are even and integral. Evaluating at \(\sqrt{2u+2}\) gives a positive divisor of \(P\)
\[
 Q=\frac{V_{pd}(X)}{V_d(X)}
   =1+2\sum_{i=1}^{(p-1)/2}S_{id}.
\]
The last identity follows by summing the geometric series for \(\sinh(pdv)/\sinh(dv)\). When \(u\) is odd, every \(S_j\) is odd, so \(Q\equiv p\pmod4\). For even \(u\) precisely the even indices give odd \(S_j\), so \(Q\equiv1+2\lfloor(p-1)/4\rfloor\pmod4\). In both cases \(Q\equiv3\pmod4\). Apply (1) with \(c=1\) since \(n+a=(a+1)P\). This proves (3), including \(a=1\).

**Explicit subfamily.** Suppose \(D\) is any positive multiple of both \(r-h\) and \(r+h\), and \(m=3D+h\) or \(3D-h\) with \(m>r\). Then for every odd \(u\), (3) holds with \(Q=2S_D+1\). In fact \(V_{3D}/V_D\) divides \(H\), since the same root argument applies after replacing \(3D\) in its numerator by \(D\). For this check the gcd of \(r-h,r+h\) divides both \(D\) and \(3D\pm2h\). If \(D=2E\) one may take **any** \(u\ge2\), since \(Q=4S_E^2-1\), and (3) allows every \(a\mid S_E^2\).

For instance \(h=1,r=3,D=4j\) gives both \(m=12j\pm1\), using the normalization \(S_3-S_1=4u(u^2-1)\). Taking \(h=0,r=1,m=3\) gives \(2(2u+1)^2-1\) for odd \(u\). This last quadratic has values congruent to \(1\) modulo every prescribed integer \(B\), by choosing large odd \(u\equiv-1\pmod B\).

## 2. A variable coefficient for every odd multiplier of the index

Fix an odd integer \(U\ge3\), and take any odd \(t\ge3\). Among \((t-1)/2,(t+1)/2\) write \(e\) for the even member and \(o\) for the odd one. Let \(D=T_{2^{v_2(e)}}(U)\). Let \(s\equiv5\pmod8\) be a positive divisor of \(2D+1\), and put \(\alpha=(s+1)/2\). Then
\[
 \boxed{\,n=1+\alpha\frac{T_t(U)-U}{U}\,}
 \tag{5}
\]
is an integer and is soluble. Any \(s\equiv5\pmod8\) dividing \(4U^2-1\) works **simultaneously for every odd** \(t\ge3\), since \(2T_2(V)+1=(2V-1)(2V+1)\). In particular one may take \(\alpha=3\) whenever \(U\equiv\pm2\pmod5\), and \(\alpha=U\) whenever \(U\equiv3\pmod4\). Taking \(U=S_r,\ t=m/r\) puts this in the scaled family with coefficient \(\alpha/S_r\).

**Proof.** The odd-index polynomials are odd, so \(U\mid T_t(U),T_o(U)\) and \(D\mid T_e(U)\) by composition. The product formula gives
\[
 n+s=2\alpha T_e(U)\frac{T_o(U)}U.
\]
Take \(b=2D\) and \(q=\alpha(T_e(U)/D)(T_o(U)/U)\). Then \(bq=n+s\), and \(b\equiv-1\pmod s\) gives \(q\equiv-n\pmod s\). Modulo \(8\) the even-index values are \(1\) and the odd-index values are \(U\) by the recurrence. Thus \(n\equiv1\pmod8\), both odd quotients in \(q\) are \(1\pmod8\), and \(q\equiv\alpha\equiv3\pmod4\). Apply (2).

## 3. A quadratic family and all odd multiples of three

Let \(U\ge3\) be odd, \(3\mid t\) with \(t>0\) odd, and choose \(a,c\ge1\) with \(2ac\mid U+1\) and \(3\mid a+c\). Then
\[
 n=1+\frac{a+c}{3c}\left(\frac{T_t(U)}U-1\right)
 \tag{6}
\]
is integral and soluble. Indeed \(R=T_t(U)/U\) is a polynomial in \(U\) with integer coefficients and \(R(-1)=1\), so \(c\mid R-1\). For \(Q=2U+1\) we have \(T_3(U)-1=(U-1)Q^2\); thus \(T_t(U)\equiv1\pmod Q\) by composition. Hence \(R\equiv-2\pmod Q\), and \(nc+a=(a+c)(R+2)/3\) is divisible by \(Q\). Now \(Q+1=2(U+1)\) permits (1).

At \(t=3\) this gives \(n=1+4(a+c)(U^2-1)/(3c)\). In particular \(a=2,\ c=1\) proves
\[
 \boxed{\,4U^2-3\text{ is soluble for every }U\equiv3\pmod4,\ U\ge3.\,}
\]
These values include \(20161\) at \(U=71\) and meet \(1\) modulo any prescribed \(B\) by taking \(U\equiv-1\pmod{4B}\). More generally (6) with \(a=2,c=1\) solves the quotients \(T_t(U)/U\) for these \(U\) and every odd multiple \(t\) of three.

## 4. Shifts with no index divisibility assumption

Suppose \(4ac\mid u+1\) with \(a,c>0\). Put \(\delta_j=0\) for odd \(j\) and \(\delta_j=(-1)^{j/2}\) for even \(j\). If \(m>r\ge0\) and \(\lambda=\delta_r-\delta_m>0\), then every integral value
\[
 n=1+\frac{a+c}{\lambda c}(S_m-S_r)
\]
is soluble. In fact \(S_j\equiv\delta_j\pmod u\) by the recurrence, and \(u\) is odd, so \(\lambda\in\{1,2\}\) is invertible modulo \(u\). Thus \(u\mid nc+a\) and (1) applies with \(Q=u\).

When \(\lambda=1\) one can always take \(c=1\). When \(\lambda=2\) both indices are even, so \(S_m\equiv S_r\equiv1\pmod{u+1}\) and integrality is automatic. In particular \(a=c=1\) gives the unscaled values \(1+S_m-S_r\) for \(m\equiv2,\ r\equiv0\pmod4\) at every \(u\equiv3\pmod4\).

## 5. Polynomial scales for arbitrary shifts

Let \(u\equiv0,2,3\pmod4\) and \(m>r\ge0\). The following scale uses only the residues of the indices modulo a power of two. Define
\[
 a=m-r,\quad b=m+r,\quad
 e=2^{\max(2,v_2(a)-1,v_2(b)-1)},
\]
\[
 N_j=2e/2^{v_2(j)}\quad(j=a,b),\qquad D=S_e.
\]
Write \([i]\) for the unique integer in \([0,2e]\) congruent to \(i\) or \(-i\) modulo \(4e\). Put
\[
 C=\sum_{i=0}^{N_a-1}\sum_{j=0}^{N_b-1} S_{[ia-jb-r]},
 \qquad
 \alpha=\begin{cases}u+1&u\equiv2\pmod4,\\ u&u\equiv0,3\pmod4.\end{cases}
\]
Take \(A=\alpha C\) when \(m,r\) are both odd. Otherwise one may take \(A=\alpha C+jD\), where \(0\le j<8\) is chosen so that \(8\mid A\). Such a \(j\) exists since \(D=2S_{e/2}^2-1\) is odd. Then
\[
 \boxed{\,n=1+A(S_m-S_r)\text{ is soluble}.\,}
\]
For odd \(m,r\) this is a polynomial scale of degree at most \(2e+1\), even if the indices are much larger.

**Proof.** First,
\[
 C(S_m-S_r)\equiv-2\pmod D.
 \tag{7}
\]
To see this, work in the ring \((\mathbb Z/D\mathbb Z)[z]/(z^2-2uz+1)\), which contains the base ring since the relation is monic. We have \(z^{-1}=2u-z\), \(z^\ell+z^{-\ell}=2S_{|\ell|}\), and \(z^{2e}=-1\) from \(S_e=D\). In particular folding the indices does not change residues. Set
\[
 W=z^{-r}\left(\sum_{i=0}^{N_a-1}z^{ia}\right)
         \left(\sum_{j=0}^{N_b-1}z^{-jb}\right).
\]
Both \(z^{N_a a}\) and \(z^{-N_b b}\) equal \(-1\), so multiplying by
\(2(S_m-S_r)=z^r(z^a-1)(1-z^{-b})\) gives \(-4\). The same holds with \(z^{-1}\) in place of \(z\), and averaging these two identities gives (7), since \(2\) is a unit and the average of the two expressions for \(W\) is \(C\).

In all cases \(n\equiv1\pmod8\). For the odd indices this uses \(T_{2j+1}(u)\equiv u\pmod8\), true also at even \(u\). Indeed the odd subsequence starts at \(u,4u^3-3u\) and has recurrence with trace \(4u^2-2\); both the initial equality and the constant residue follow from \(8\mid4u(u^2-1)\).

Set \(s=2\alpha-1\). Then \(s\mid 2D+1\) by repeated doubling, starting from \(s=2u\pm1\). Also \(D\mid n+s\) by (7), so \(q=(n+s)/(2D)\) is integral. If \(\alpha\equiv3\pmod4\), we have \(s\equiv5\pmod8\). Since \(4\mid e\), the value \(S_{e/2}\) is odd and \(D\equiv1\pmod4\). This gives \(q\equiv3\equiv-n\pmod4\), and \(2D\equiv-1\pmod s\) gives \(q\equiv-n\pmod s\). Apply (2) with \(b=2D\).

Finally if \(4\mid\alpha\) we have \(s\equiv7\pmod8\). Thus \(x=(n+s)/4\) is divisible by \(2D\), since \(8\mid n+s\) and \(D\) is odd. The triple
\[
 \left(x,\frac{nx(2D+1)}s,\frac{nx(2D+1)}{2Ds}\right)
\]
is integral and works because its final two unit fractions sum to \(s/(nx)\).

\clearpage

# Complete families from the second Lucas coordinate

Let \(t\ge3\) be an integer, and define
\[
 B_0=0,\quad B_1=1,\quad C_0=2,\quad C_1=t,\qquad
 V_{j+2}=t V_{j+1}-V_j\quad (V=B,C).
\]
Thus \(B_m=U_{m-1}(t/2)\) in the notation of the second-kind Chebyshev polynomials. We prove two constructions, both valid for **every** \(m\ge2\).

* **Even trace.** If \(u\ge2\) and \(u\equiv2\pmod4\), take \(t=2u\). Then \(n=(u+1)B_m-u\) has a three-term decomposition of \(4/n\).
* **Odd trace.** If \(t\) is odd and \(t\not\equiv1\pmod{12}\), then \(n=2B_m-1\) has such a decomposition.

These sequences increase strictly and both start at \(n=1\) for \(m=1\). For any fixed modulus the pair \((B_m,B_{m+1})\) is periodic from the start, since its update matrix has determinant one. Hence infinitely many indices give \(n\equiv1\) modulo any prescribed integer. Both constructions use the exact power of two dividing a growing index.

## Identities and easy cases

Write \(w=(t+\sqrt{t^2-4})/2\). Then
\[
 B_j=\frac{w^j-w^{-j}}{w-w^{-1}},\qquad C_j=w^j+w^{-j}.
\]
For \(m=2e+1\), \(h=e+1\), let \(d=2^{\nu_2(e)}\). We have
\[
 B_m+1=B_h C_e,\qquad C_d\mid C_e,\qquad C_{2j}=C_j^2-2.
\]
The divisibility follows because \(e/d\) is odd and \(C_e\) is then an odd polynomial with integral coefficients in \(C_d\). Also \(B_a\mid B_m\) when \(a\mid m\), since \(B_{a k}/B_a\) obeys the same recurrence with trace \(C_a\) and initial values 0 and 1.

Throughout, a decomposition for a divisor \(v\ge2\) gives one for \(n\) by multiplying every denominator by \(n/v\). For \(v=2,3\) use \((1,2,2)\) and \((1,6,6)\), respectively. If \(n\equiv3\pmod4\), put \(x=(n+1)/4\) and use \((x,2nx,2nx)\).

We record three further identities. Each is checked by adding the fractions.

1. If \(q\mid n+s\), \(q\equiv-1\pmod{4s}\), with \(s,q>0\), put \(a=(q+1)/(4s)\) and \(b=(n+s)/q\). Use \((asb,nas,nab)\). In particular \(n\equiv2\pmod3\) is covered by \(s=1,q=3\), and \(n\equiv5\pmod8\) by \(s=2,q=n+2\).
2. If \(bq=n+s\) in positive integers and \(M=(n+q)/(4s)\) is integral, use \((bnM,sM,bsM)\). Indeed \(4bsM=bn+bq=bn+n+s\).
3. If \(x=(n+3)/4\) is integral and \(q\mid x\) with \(q\equiv-1\pmod3\), use
   \[
   \left(x,\frac{nx(q+1)}3,\frac{nx(q+1)}{3q}\right).
   \]
   The last two fractions sum to \(3/(nx)\).

## Even trace, including a more general coefficient

Suppose \(t=2u\), \(u\ge2\), and let \(L\) be any positive odd integer satisfying
\[
 L\mid u^2,\qquad 4L+1\mid 4u^2-1.
\]
Set \(A=2L+1\), \(s=4L+1\), \(n=A B_m-2L\). We will solve every such \(n\). Taking \(L=u/2\) gives the first family above. Taking \(L=1\) gives \(n=3B_m-2\) for every \(u\equiv\pm2\pmod5\).

Even \(m\) give even \(n\). For odd \(m\) one has \(B_m\equiv m\pmod4\), by the recurrence with even trace. Thus \(m\equiv3\pmod4\) gives \(n\equiv3\pmod4\). Assume henceforth \(m\equiv1\pmod4\), so \(n\equiv1\pmod4\).

If \(3\mid m\), let \(q=4u^2-1\) for even \(u\), and \(q=(4u^2-1)/s\) for odd \(u\). Then \(q\mid B_3\mid B_m\), so \(q\mid n+2L\). Also \(q\equiv-1\pmod{8L}\). For even \(u\) this follows from \(L\mid u^2\) and the oddness of \(L\). For odd \(u\), \(u^2/L\) is odd, so \(4u^2-1\equiv4L-1\equiv-s\pmod{8L}\), and \(s\) is coprime to \(8L\). Apply identity 1 with shift \(2L\).

For the other cases use \(t^2\equiv1\pmod s\). Modulo \(s\) the values of \(B_j\) for \(0\le j\le7\) are
\[
 0,1,t,0,-t,-1,0,1.
\]
Hence if \(m\equiv5\pmod6\), then \(s\mid n\), and \(s\equiv5\pmod8\) is already solved.

It remains to consider \(m\equiv1\pmod{12}\). Use \(e,h,d\) as above. Here \(e\) is a multiple of 6, \(h\equiv1\pmod6\) and \(d\ge2\). Set
\[
 b=B_h C_d,\qquad q=A C_e/C_d.
\]
Then \(bq=A(B_m+1)=n+s\). Since \(C_2=t^2-2\equiv-1\pmod s\), repeated doubling gives \(C_d\equiv-1\pmod s\). Also \(B_h\equiv1\pmod s\), so \(b\equiv-1\pmod s\), whence \(q\equiv-n\pmod s\).

To check the factor 4, put \(S_j=C_j/2\). For odd \(u\), every even positive index gives \(S_j\equiv1\pmod4\). For even \(u\), \(S_j\equiv-1\pmod4\) if \(j\equiv2\pmod4\) and \(S_j\equiv1\pmod4\) if \(4\mid j\). These follow from \(S_{2k}=2S_k^2-1\) and the recurrence modulo 2. Thus \(S_e\equiv S_d\pmod4\) and both are odd, giving \(C_e/C_d\equiv1\pmod4\). Therefore \(q\equiv A\equiv3\equiv-n\pmod4\). Identity 2 now applies, proving the even-trace assertion.

## Odd trace

Let \(n=2B_m-1\). If \(B_m\) is even then \(n\equiv3\pmod4\). If \(B_m\equiv3\pmod4\) use identity 1 with \(s=1,q=B_m\). If \(B_m\not\equiv1\pmod3\), then \(n\) is divisible by 3 or congruent to 2 modulo 3. Thus only \(B_m\equiv1\pmod{12}\) needs attention.

Since \(t\) is odd, \(t^2\equiv1\pmod4\) and modulo 4 the \(B_j\) have period dividing six with values \(0,1,t,0,-t,-1\). For even \(m\), if \(t\equiv3\pmod4\) then \(q=t=B_2\mid B_m\) works in identity 1 with \(s=1\). Otherwise \(m\equiv2\pmod6\). The hypothesis forces \(t\equiv5\) or \(9\pmod{12}\). In the first case \(B_m\equiv m\equiv2\pmod3\), and in the second case \(B_m\equiv0\pmod3\) at even indices. Both contradict the remaining assumption.

For odd \(m\), necessarily \(m\equiv1\pmod6\). Write \(m=2e+1\) as before, so \(3\mid e\). The integers \(B_h\) and \(C_d\) are both odd, since modulo 2 both sequences vanish exactly at multiples of 3, and \(h=e+1\), \(d=2^{\nu_2(e)}\). Consequently each divides
\[
 x=\frac{n+3}{4}=\frac{B_m+1}{2}.
\]
At least one of them is \(-1\pmod3\).

* If \(t\equiv2\pmod3\), the sequence \(C_j\) is constantly 2 modulo 3.
* If \(t\equiv1\pmod3\), then \(C_j\equiv2(-1)^j\pmod3\). For even \(e\) use \(C_d\). For odd \(e\) we have \(h\equiv4\pmod6\), so \(B_h\equiv-1\pmod3\) from the six-term pattern.
* If \(3\mid t\), then \(B_m\equiv(-1)^e\pmod3\), forcing \(e\) even. If \(4\mid e\), then \(C_d\equiv2\pmod3\) since \(C_4\equiv2\) and doubling preserves this residue. If \(e\equiv2\pmod4\), then \(h\equiv3\pmod4\) and \(B_h\equiv-1\pmod3\).

Use the indicated divisor in identity 3. This completes the proof. The odd-index argument also applies to the excluded trace class \(t\equiv1\pmod{12}\). \(\square\)

## Fibonacci and Pell examples

Use the notation \(B_m(t),C_m(t)\) of the second-coordinate constructions.



Let \(F_j\) be the Fibonacci numbers, \(P_j\) the Pell numbers, with initial values \(0,1\) and recurrences \(F_{j+2}=F_{j+1}+F_j\) and \(P_{j+2}=2P_{j+1}+P_j\). For every positive \(r\) with \(3\nmid r\) and every \(m\ge2\), the constructions solve both
\[
 n=2\frac{F_{2rm}}{F_{2r}}-1,\qquad
 n=3\frac{P_{2rm}}{P_{2r}}-2.
\]
In particular the choices \(r=1\) give \(2F_{2m}-1\) and \(3P_{2m}/2-2\).

Indeed, write \(L_j\) for the Lucas numbers with initial values \(2,1\) and the Fibonacci recurrence. The two ratios are respectively \(B_m(L_{2r})\) and \(B_m(2T_r(3))\), by the root formulas for the recurrences. Thus both are integers. Since \(3\nmid r\), the Lucas number \(L_r\) is odd by reduction modulo 2. Then \(L_{2r}=L_r^2-2(-1)^r\equiv3\pmod4\), so the odd-trace result applies. Modulo 5, the sequence \(T_r(3)\) from index zero has repeating block \(1,3,2,4,2,3\). Hence \(T_r(3)\equiv\pm2\pmod5\), giving the even-trace result with coefficient 3.



\clearpage

# Further recurrence families and relation to earlier work

Write \(T_m\) for the Chebyshev polynomial of the first kind, with \(T_0=1,\ T_1=X\) and \(T_{m+2}=2XT_{m+1}-T_m\). We give two constructions in which the exponent of \(3\) in the index selects a divisor. The divisor may be composite. Neither construction requires factoring the input.

## A divisor identity

Suppose \(n\ge2\) and \(a,c,q\) are positive integers with
\[
 q\mid cn+a,\qquad 4ac\mid q+1.
\]
Put \(b=(cn+a)/q\) and \(M=(q+1)/(4ac)\). Then
\[
 \boxed{abM,\quad acMn,\quad bcMn}
\]
are denominators for \(4/n\), because \(4abcM=b(q+1)=cn+a+b\). This is the second Type II family of [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010v6), with parameters \((a,d,f)=(a,M,q)\). Indeed \(4aM\) is the inverse of \(c\) modulo \(q\). The identity itself works without any assumption on primality.

## Polynomial images of Chebyshev sequences

Let \(P\in\mathbb Z[X]\) with \(P(-1/2)=-a/c<0\) in lowest terms. Let \(u\ge2\) be an integer with \(u\equiv-1\bmod 2ac\). Then every
\[
 n=P(T_m(u))\ge2,\qquad m\ge1
\]
has a solution. In particular both \(T_m(u)\) and \(2T_m(u)-1\) work for every \(u\equiv3\bmod4,\ u\ge3\).

**Proof.** Write \(m=d\ell\) with \(d=3^{\nu_3(m)}\). Put \(V=T_d(u)\), \(q=2V+1\). Since \(d\) is odd, \(V\equiv T_d(-1)=-1\bmod 2ac\), so \(4ac\mid q+1\). Modulo \(q\), the sequence \(T_j(V)\) repeats \(1,-1/2,-1/2\) by the defining recurrence. Since \(3\nmid\ell\), we have \(T_m(u)=T_\ell(V)\equiv-1/2\bmod q\), whence \(q\mid cn+a\). Apply the divisor identity. \(\square\)

If also \(P(1)=1\) and \(P(x)>0\) for \(x\ge1\), the obstruction to finite algebraic lists in Section 3 of the earlier paper *Erdős–Straus on recurrence sequences and polynomial values* (included in the archive) applies whenever \(P\) is nonconstant. Indeed the coordinate \(S\) on \(S^2-(u^2-1)B^2=1\) ranges over \([1,\infty)\) on the forward real arc, and the input polynomial there is \(P(S)\).

## Squares plus one along exponential sequences

Fix \(A\ge3\) with \(A\equiv3\) or \(5\bmod8\). Every
\[
 \boxed{n=\bigl(x(x-1)\bigr)^2+1,\qquad x=A^m,\qquad m\ge1}
\]
has a solution. For even \(m\) there are solutions with exactly one and with exactly two denominators divisible by \(n\).

**Proof.** Again take \(m=d\ell,\ d=3^{\nu_3(m)}\), and set \(V=A^d\). If \(m\) is even we may instead take \(V=-A^d\). In either case \(x=V^\ell\). Set \(q=V^2+V+1\). Since \(V^3\equiv1\bmod q\) and \(3\nmid\ell\), we have \(x\equiv V\) or \(V^2\bmod q\). In particular
\[
 q\mid x^2+x+1,\qquad
 n+2=(x^2+x+1)(x^2-3x+3).
\]
Put \(b=(n+2)/q\). Since \(d\) is odd, the two possible residues of \(V\) modulo eight are \(3\) and \(5\), giving respectively \(q\equiv5\) and \(q\equiv7\bmod8\).

* For \(q\equiv7\bmod8\) apply the divisor identity with \(a=2,\ c=1\). The denominators are \(2bM,2Mn,bMn\), with \(M=(q+1)/8\). We have \(4(2bM)=n+2+b\) and \(2+b<n\) since \(n\ge37,\ q\ge7\). Thus exactly two denominators are multiples of \(n\).
* For \(q\equiv5\bmod8\), we have \(n\equiv1\bmod4\) and \(b\equiv5(n+2)\bmod8\), so \(n+b\equiv0\bmod8\). Put \(H=(n+b)/8\). The denominators are
  \[
   2H,\quad 2qH,\quad nqH,
  \]
  since \(8qH=qn+n+2\). Here \(2H<n\) and \((q,n)=1\), so exactly one denominator is a multiple of \(n\).

For even \(m\) the signs give both cases. \(\square\)

For instance \(A=29,\ m=2\) gives \(n=499057473601\), a prime congruent to \(1\bmod840\). The script **recurrence_test.py** checks 6,720 triples for the Chebyshev family with \(P(X)=hX+1-h\) and 9,000 triples for the exponential family. These checks are separate from the proofs.

For fixed \(A\) and any modulus \(B\), arbitrarily large \(m\) give \(n\equiv1\bmod B\). Indeed \(A^m\) eventually vanishes modulo prime powers dividing \(B\) whose prime divides \(A\), and taking \(m\) a multiple of the remaining orders gives \(A^m\equiv1\) at the other prime powers. Thus no finite list of the seven congruence families in Elsholtz and Tao covers this sequence, by their square obstruction.

## A limitation on formulas in the exponential input

Even allowing the choice of an integer root of any equation in a finite list \(F_i(x,Y)=0\), with \(F_i\in\mathbb Q[X,Y]\) of positive degree in \(Y\), one cannot obtain all three denominators for every \(x=A^m\) above. This assertion is uniform over varying bases \(A\). It concerns formulas in \(x\) alone and therefore also applies to formulas in \(n\) alone. It does not exclude formulas with the base and exponent given separately.

**Proof.** Let \(D=\max_i\deg_Y F_i\), \(L=\operatorname{lcm}(1,\ldots,D)\). For any \(h\ge1\), a rational function root \(R(Z)\in\mathbb Q(Z)\) of \(F_i(Z^{Lh},Y)\) is of the form \(R_0(Z^h)\) for a rational function root \(R_0(W)\in\mathbb Q(W)\) of \(F_i(W^L,Y)\). Indeed the \(Lh\)-th roots of unity act by multiplying \(Z\). The orbit of \(R\) has size \(j\le D\), since its elements are roots of the same equation. Its stabilizer has order \(Lh/j\), a multiple of \(h\). Invariance under the \(h\)-th roots of unity gives the assertion, for example by expanding in the basis \(1,Z,\ldots,Z^{h-1}\) over \(\mathbb Q(Z^h)\).

Choose \(B\) clearing coefficient denominators of the polynomial parts of the finitely many \(R_0\). Take \(h\) divisible by \(\varphi(B)\), and take \(A\equiv5\bmod8\) and \(A\equiv1\) modulo the odd part of \(B\). These conditions give an arithmetic progression of bases, with \(A^h\equiv1\bmod B\).

Factor the equations at \(m=Lh\) over \(\mathbb Q(Z)\). By Hilbert irreducibility, infinitely many positive \(A\) in this progression preserve irreducibility of every factor of degree at least two in \(Y\). One may apply [Zywina, Theorem 1.2](https://arxiv.org/abs/1011.6465v1) after a linear change of variable parametrizing the progression, omitting finitely many bad specializations. Thus only the rational roots above can give integers there.

If the list always worked, some fixed triple of \(R_0(W)\) would give a solution for infinitely many \(W=A^h\), hence a rational identity for \(4/((W^L(W^L-1))^2+1)\). Each \(R_0\) must be a polynomial, since the proper fraction after polynomial division, multiplied by \(B\), is integral on the subsequence and tends to zero. Each \(R_0(1)\) is integral by \(W\equiv1\bmod B\). These polynomials are eventually positive and remain so back to \(W=1\). Otherwise immediately to the right of their largest real zero in \([1,\infty)\), all three are at least \(1/4\) by the identity, contradicting continuity. Evaluation at \(1\) now writes \(4\) as a sum of three unit fractions with positive integer denominators, which is impossible. \(\square\)

## What the earlier constructions supply

The following comparisons separate the denominator identities from the step that finds a suitable divisor at every index.

* In the family \(n=T_m(u)-T_r(u)+1\) with odd \(r\mid m\) and odd \(m>r\), the conditions \(bq=n+s,\ 4s\mid n+q\) give precisely the formula of [Ventas, Theorem 2.4 and Section 2.1](https://arxiv.org/abs/2605.04551v3) with \((p,i,d,A,k)=(n,s,q,b,M)\). See also [Bello-Hernández, Benito and Fernández, Proposition 17](https://arxiv.org/abs/2606.10922v1). Their prime-input formulas extend to the present integers by substitution. With \(e=(b+1)/s\), this is also the fourth Type I family of Elsholtz and Tao, since \(4bM=ne+1\). The extra step is choosing \(b=2T_{2^k}(T_r(u))\) from the even half-index and proving the divisibilities. The case \(\nu_3(m)<\nu_3(r)\) uses the Type II identity above with \(a=1,\ c=2\).
* The exponential construction uses Ventas' \(i=2\) case (Corollary 2.6 and Section 2.1) when \(q\equiv5\bmod8\) and the Type II identity when \(q\equiv7\bmod8\). Here the factor \(V^2+V+1\) gives the divisor for every index.
* The public description of [Lijia Liu, *research on Erdős–Straus*, document 4](https://doi.org/10.5281/zenodo.24648461) reports a construction for \(n=t^2+1\) when \(t^2+2=2a^2\). We checked the DataCite description only. This earlier subfamily is exactly \(n=T_{2k}(3)\), since \(t\) is even, \(a^2-2(t/2)^2=1\), and positive Pell solutions have \(a=T_k(3)\). It is included in the polynomial-image result with \(P=X\). The shifted inputs \(T_m(3)-2\) for \(m>1\) are disjoint from \(t^2+1\). For even \(m\) they are \(3\bmod4\), while for odd \(m\), writing \((1+\sqrt2)^m=a_m+b_m\sqrt2\) gives \(T_m(3)-3=4(b_m^2-1)\), a nonsquare since \(b_m>1\).
* [Shannon and Leyendekkers, *Unit Fractions and the Erdös–Straus Conjecture*](https://rajpub.com/index.php/jam/article/download/3848/pdf), pp. 6295–6303, discusses recurrences for means, Fibonacci numbers and continued fractions. [Bradford and Ionascu, Section 3](https://arxiv.org/abs/1405.4025v2), equations (10)–(12), use a Pell equation to represent \(4\) with denominators in quadratic rings. [Dahan, equation (130)](https://arxiv.org/abs/2611.08717v1) uses Chebyshev polynomials in a character identity for a sieve. These uses of recurrences differ from prescribing the ordinary integer input and finding a divisor at every index.

We found no all-index theorem for these specific shifted Chebyshev or exponential families in the sources checked. This is a limited comparison, with no claim of priority.

## Further sources on the named sequences

For the convention \(F_0=0,\ F_1=1\), the shifted numbers \(2F_m-1\) are exactly the Leonardo numbers with index \(m-1\). In [E. W. Dijkstra, *Fibonacci numbers and Leonardo numbers*, EWD797, p. 3, equation (7)](https://www.cs.utexas.edu/users/EWD/ewd07xx/EWD797.PDF), the Fibonacci indexing starts at \(1,1\), so his formula reads \(L_j=2F_j-1\). [OEIS A001595](https://oeis.org/A001595) uses the recurrence \(a(0)=a(1)=1,\ a(j+2)=a(j+1)+a(j)+1\) and gives \(a(j)=2F_{j+1}-1\) with our indexing. Here the letter \(L\) in Dijkstra's manuscript denotes Leonardo numbers. It has a different meaning in the proof involving Lucas numbers.

The general divisor construction with \(4ac\mid q+1,\ q\mid cn+a\) is the second Type II family in [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010v6). The \(q\mid n+1,\ q\equiv3\bmod4\) case takes \(a=c=1\). Thus the question specific to these sequences is whether the necessary divisors or other sufficient conditions can be supplied for every index. The existence of the general construction alone does not imply this.

[Shannon and Leyendekkers, *Unit Fractions and the Erdös–Straus Conjecture*](https://rajpub.com/index.php/jam/article/download/3848/pdf), *Journal of Advances in Mathematics* 12 (2016), 6295–6303, discuss the conjecture in their treatment of Egyptian fractions. Their recurrence section concerns means, Fibonacci numbers and continued fractions. We did not find a theorem establishing the conjecture for all Fibonacci or Leonardo inputs there. Related work treating Pell equations or Chebyshev polynomials is discussed in the note on recurrence families. In particular the known input \(T_{2k}(3)\) reported by [Liu, document 4](https://doi.org/10.5281/zenodo.24648461) is a Pell companion subsequence, distinct from the usual Pell numbers \(P_j\) defined by \(P_0=0,\ P_1=1,\ P_{j+2}=2P_{j+1}+P_j\).

Targeted searches of OpenAlex, DataCite, arXiv and Crossref identified no source establishing the Erdős–Straus conjecture at every admissible index for Fibonacci, Lucas, Pell or Leonardo inputs. In particular, searches of OpenAlex and DataCite pairing “Leonardo numbers”, “Leonardo sequence”, “A001595” or “shifted Fibonacci” with “Erdős–Straus”, “Egyptian fractions” or “unit fractions” returned no matching records. The searches were limited to indexed material and accessible texts. These findings carry no claim of priority.