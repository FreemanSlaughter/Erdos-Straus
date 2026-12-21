# The Erdős–Straus conjecture

Can every fraction 4/n, for an integer n at least 2, be written as the sum of three fractions with numerator 1 and positive integer denominators?

    4/73 = 1/20 + 1/292 + 1/730

Why 73? In binary it is **1001001**. The same construction works for any string of at least two ones with an equal number of zeros between consecutive ones. It gives the denominators directly, even for inputs too large to search by hand.

The broader question is how to find a solution at **every index** of an infinite sequence. Some sequences repeatedly escape any fixed finite list of the standard congruence tests. The proofs here use the index to choose a different divisor when needed. They cover every Fibonacci, Lucas and Leonardo number above 1, and every integer above 1 obtained by dividing any positive Fibonacci or Lucas number by another.

**The general conjecture remains open.** These AI-assisted research drafts have been checked internally and await independent review. No claim of priority is made.

[Seven-page introduction](04-families/More-families-mobile.pdf) · [Plain text](04-families/More-families-mobile.txt) · [Full proofs of the families above](04-families/More-Families-IV.pdf) · [One-page recurrence proof](03-recurrences/Recurrence-proof.pdf)

## Explore the results

| Collection | Papers and examples |
| --- | --- |
| [IV · Infinite families](04-families/) | [Fibonacci and Lucas quotients, Leonardo numbers, binary sums and further recurrences](04-families/More-Families-IV.pdf). Section 2 treats all four quotient pairings. |
| [III · Recurrences](03-recurrences/) | [Recurrence and polynomial families](03-recurrences/Erdos-Straus-Families.pdf), [tests at a single prime](03-recurrences/Erdos-Straus-Methods.pdf) and [a model with a random multiplier](03-recurrences/Erdos-Straus-Metric.pdf). |
| [II · Intervals](02-intervals/) | [Solution counts and the limits of small congruence tests](02-intervals/Erdos-Straus-II.pdf) and [methods for individual primes](02-intervals/Pointwise.pdf). Use this revision for estimates from collection I. |
| [I · Earlier drafts](01-counting/) | [Initial counting arguments](01-counting/Erdos-Straus.pdf) and [divisor restrictions, collisions and a verification algorithm](01-counting/Companion.pdf). |
| [Supplement](supplement/Supplement.pdf) | Prime shifts and remaining cases for odd traces. These notes build on collection II, Pointwise §4, and collection IV, §9. |

## Try an example

Run these from the repository root with Python 3.11 or newer. The checks use only the standard library.

```sh
python3 04-families/code/check-powers.py 3 3
python3 04-families/code/quotients.py L 10 F 4
```

The first command gives two decompositions for 73. The second takes the tenth Lucas number divided by the fourth Fibonacci number, or 123 / 3 = 41. It returns denominators 12, 82 and 492.

    4/41 = 1/12 + 1/82 + 1/492

Run `python3 verify.py` to repeat all 33 check runs and compare them with the saved outputs. The scripts check finite certificates and examples. The papers give the arguments for unbounded indices and discuss earlier work.

Corrections, related references and independent checks are welcome in [Issues](https://github.com/FreemanSlaughter/Erd-s-Straus/issues). Please include the paper and section, or the command and input for a computational example.
