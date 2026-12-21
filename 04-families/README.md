# Erdős–Straus on recurrence and binary families

Research drafts, internally checked. No claim of priority or proof of the unrestricted conjecture.

## Reading order

* [More-families-mobile.pdf](More-families-mobile.pdf) gives a seven-page introduction and the proofs for Fibonacci numbers, Leonardo numbers and binary geometric sums. [More-families-mobile.txt](More-families-mobile.txt) contains the same material as plain ASCII text.
* [More-Families-IV.pdf](More-Families-IV.pdf) gives the full arguments, including all four pairings of Fibonacci and Lucas quotients in Section 2, two different denominator patterns in Section 3, extensions of the earlier recurrence in Sections 5–8, and a literature discussion in Section 10.
* Collection III contains the earlier recurrence proof in [one-page](../03-recurrences/Recurrence-proof.pdf) and [phone](../03-recurrences/Recurrence-mobile.pdf) formats, plus the [paper on recurrence sequences](../03-recurrences/Erdos-Straus-Families.pdf) used for the obstruction to finite lists of algebraic formulas.
* The [source folder](source/) includes a standalone LaTeX source for the long paper and its Markdown text. Run XeLaTeX on the .tex file twice with the required TeX packages installed. The phone edition uses Python, ReportLab, Open Sans and DejaVu fonts at the Linux paths in mobile.py, plus pdftotext for checking that the formulas survived PDF rendering.

## Getting denominators

Run the following from the extracted code directory using Python 3.11 or newer with assertions enabled. The check scripts use only the standard library. Keep the scripts together because the quotient constructors import raw.py and companions.py.

    python3 fibonacci.py 79
    python3 quotients.py L 10 F 4
    python3 check-powers.py 3 3

The first prints triples for F(79) and 2F(79) − 1. The second uses L(10) / F(4) = 123 / 3 = 41. It accepts F or L for either sequence followed by the corresponding nonnegative index. The numerator comes first. The last example uses three equally spaced binary ones, with positions 0, 3 and 6, giving 73.

## Reproducing the checks

Run any script in code without arguments to repeat its tests. The matching .txt file gives the saved output. The files apply to the following sections.

| Section | Scripts | Purpose |
|---|---|---|
| 1 | fibonacci.py | Periods, five residual classes, the prime certificate and both named sequences |
| 2 | raw.py, companions.py, cross.py | Recurrence quotients with odd trace, companion quotients and the reductions for mixed quotients |
| 2 | quotients.py | Exact triples for all four Fibonacci and Lucas pairings through index 300, including zero indices when defined |
| 3–4 | check-powers.py, check-digits.py | Binary sums, denominator patterns and digit examples |
| 5, 8 | scaled.py | Even indices, odd multipliers and polynomial scales |
| 6 | cover-shifts.py | Finite congruence certificates for shifts and progressions of bases |
| 7 | newbases.py | Bases divisible by four and normalized shifts |
| 9 | extra.py | Affine functions of second-order recurrences |
| 10 | recurrence_test.py | Polynomial and exponential constructions |

The finite period and residue checks are part of specified arguments, especially Sections 1 and 6. The other ranges of examples test the formulas and do not substitute for the proofs. Counts overlap across constructions and repeated values are possible. They are not counts of distinct primes. Primality of the first Leonardo example outside the previous family follows from the exact certificate in Section 1. No assertion is made that this progression contains infinitely many primes.
