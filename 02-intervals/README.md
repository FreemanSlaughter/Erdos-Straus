# Erdős–Straus research drafts, second set

These notes give partial results. The conjecture for every input remains unresolved here. The arguments have been checked within this investigation only. No priority claim, formal verification, or independent refereeing is implied.

## Reading order

* [Erdos-Straus-II.pdf](Erdos-Straus-II.pdf) gives the counting arguments, starting with a two-page overview and a literature review. Sections 3 and 4 prove lower bounds for the number of solutions outside exceptional sets in arbitrary intervals. Sections 2, 5 and 6 give two-sided bounds for the number of primes avoiding all seven families up to a cutoff. Section 7 treats tame solutions and includes fourteen individual certificates. This paper revises the earlier main draft, including its prime transfer range.
* [Pointwise.pdf](Pointwise.pdf) examines ways to force a solution at a specified prime. Sections 2 and 3 treat small shifts, Sections 4 and 5 show how much can be guaranteed about divisor ratios and what these guarantees miss, and Section 6 develops the continued-fraction search. Section 5 uses estimate (A1) of the main paper. The other sections can be read independently of the analytic estimates.
* The Markdown and LaTeX files in **source** are complete text sources for each new PDF. To typeset from that directory use XeLaTeX with a current TeX Live installation. Run twice to fill in the contents. The Markdown uses backslash-delimited mathematics.

## Reproduction

Use Python 3.9 or later with assertions enabled. The scripts in **code** need only the standard library. Run them from that directory. Leave split.py and check_farey.py together. The corresponding plain text files contain the outputs of these runs.

| Command | What is checked |
|---|---|
| python3 example.py | Seven-family residue tables through modulus 1000 and the example through one million |
| python3 wild.py | Exclusion of every tame representation for each of fourteen named primes and a Type II identity for each |
| python3 shift5.py | The first fifth-shift example |
| python3 check-shifts.py | A prime passing the specified two-sided shift tests and the identity at shift 19 |
| python3 ratio-example.py | Group generation, signs, and failed and successful targets for the same prime |
| python3 check_farey.py | Comparison of the continued-fraction criterion with every reduced class for h up to 500 |
| python3 split.py | Type II split search against an independent scan for primes 1 modulo 4 through 20000 |
| python3 gram-test.py | Small weights for the Gram matrix example |

These computations concern the examples and finite identities. They do not verify the asymptotic arguments. External record computations cited in the text were not repeated. The split search addresses Type II alone. A failure would not rule out Type I.

## Rebuilding the PDFs

From the source directory run

    xelatex Erdos-Straus-II.tex
    xelatex Erdos-Straus-II.tex
    xelatex Pointwise.tex
    xelatex Pointwise.tex
