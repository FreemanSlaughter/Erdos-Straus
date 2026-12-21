# Erdős–Straus research draft

**Earlier version.** [Collection II](../02-intervals/) revises the estimates in this draft, including the range for the transfer to primes.

The conjecture remains unresolved by these arguments. No priority claim or formal verification is implied.

* [Erdos-Straus.pdf](Erdos-Straus.pdf) contains the main arguments. Sections 3–5 develop the solution counts for almost all primes. Sections 2, 3 and 6 give the estimates for avoiding congruences up to a size cutoff.
* [Companion.pdf](Companion.pdf) contains separate arguments on divisor restrictions, exact collisions, fixed algebraic formulas and a finite verification algorithm.
* The Markdown and LaTeX files are editable sources. Build the PDFs by running XeLaTeX on each .tex file three times. The included PDFs were compiled with TeX Live.
* The scripts in **code** use Python 3.9 or later with the standard library. Run with assertions enabled. Recorded outputs are included.

From the code directory, run

```
python3 example.py
python3 batch.py 100000 --check
python3 profiles.py
python3 verify.py
```

The first command enumerates the displayed seven families up to modulus 1000 and compares their residue sets to a separate direct implementation. It measures the first successful modulus for all primes up to one million. The second command checks the parameter generators against exhaustive enumeration on small ranges and verifies the Egyptian fraction identities for primes through 100000. The third enumerates admissible prime factor residues modulo 11. The last checks the formula for repeated classes, including composite moduli. None of these finite calculations establishes the asymptotic theorems or the universal conjecture.
