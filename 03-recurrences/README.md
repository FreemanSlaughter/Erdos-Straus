# Erdős–Straus research notes, third collection

These documents address the equation 4/n = 1/x + 1/y + 1/z in positive integers for n at least 2. They give partial results. The universal conjecture remains unresolved by these arguments. They have been checked internally, without external refereeing or formal verification. No priority claim is made.

## Reading guide

[Phone edition of the recurrence proof](Recurrence-mobile.pdf) · [Plain text](Recurrence-mobile.txt)

The script [source/mobile.py](source/mobile.py) builds both versions with ReportLab, Open Sans, DejaVu and pdftotext. Run it from this directory with the Linux fonts at the paths shown in the script.

* [Recurrence-proof.pdf](Recurrence-proof.pdf) is a one-page elementary proof of the first theorem, with its source in source/Recurrence-proof.tex.
* [Erdos-Straus-Families.pdf](Erdos-Straus-Families.pdf) opens with a short elementary proof covering every term T_m(u) − T_r(u) + 1 for u at least 3 and congruent to 3 modulo 4, r a power of 3, and m greater than r. T denotes a first-kind Chebyshev polynomial. Sections 2 to 5 study formulas on curves, their limitations and multiplicity on the Pell sequence. Sections 6 and 7 treat quadratic values, odd powers with a shift and general shifts of Chebyshev sequences. The special case with u = 3 and r = 1 has solutions of both divisibility patterns at every index m at least 2.
* [Erdos-Straus-Metric.pdf](Erdos-Straus-Metric.pdf) studies one random multiplier on the residues of all primes. Its first two sections give the one-third and one-half thresholds. Section 3 explains why the proof does not transfer to ordinary primes from distribution estimates alone. Appendix A supplies the table of seven congruence families used throughout this collection. In the original problem the specific multiplier 1 matters, and it can belong to the exceptional null set.
* [Erdos-Straus-Methods.pdf](Erdos-Straus-Methods.pdf) gives an endpoint criterion, constraints on a hypothetical counterexample and limitations of fixed algebraic formulas. Section 5 bounds the height needed to describe a solution at an individual prime. A finite search with the criterion is a verification of its implementation. A proof of existence at every prime is still needed.
* [Erdos-Straus-II.pdf](../02-intervals/Erdos-Straus-II.pdf) is the earlier paper on intervals, needed for estimates cited in the other papers. The three new papers include references to the relevant literature, including preprints. The appendix on the seven families and the appendix on shifts are reproduced from earlier research notes.

## Exact arithmetic

The code folder contains standalone Python 3 scripts and their recorded standard output in files with the same base names and suffix .txt. Run the scripts from that folder with Python 3.10 or newer, with assertions enabled. No external libraries are required.

    python3 construct.py recurrence 3 1 5
    python3 construct.py prime 3361
    python3 construct.py

The recurrence arguments are u, r, m. This produces the construction in the first theorem, including its additional elementary cases for odd r. It does not implement the subsequent sufficient condition using a common divisor. The command for a prime tests primality by trial division and runs an exact endpoint search. Its cost can grow substantially on large inputs. With no arguments the program tests the implementation at every prime through one million and checks a second implementation of the recurrence formulas.

    python3 chebyshev.py
    python3 curves.py
    python3 pell.py
    python3 shifts.py
    python3 check_endpoints.py
    python3 check-shifts.py
    python3 check-graph.py
    python3 check-weighted.py

The first four scripts check the recurrence theorem and its extension, polynomial and Pell examples, multiplicity constructions and general shifts. The last four verify the individual endpoint witnesses, the example in the shift appendix, and the finite cases of the two graph bounds. The last two checks are part of those proofs. All other computations illustrate general arguments or verify specific examples.

## Sources

The source folder contains the three complete Markdown manuscripts and corresponding standalone TeX versions. The typeset versions can be regenerated in that folder with XeLaTeX and a standard full TeX Live installation. Run XeLaTeX on each .tex file at least twice for the contents and page references.
