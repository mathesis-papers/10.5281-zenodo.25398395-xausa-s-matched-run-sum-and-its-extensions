# Xausa's matched-run sum and its extensions

Build the self-contained `note.tex` with `tectonic note.tex` (Tectonic
0.17.0), or run `pdflatex note.tex` twice. The bibliography is embedded.

Run `python3 verify.py` for direct enumeration of even
positive integers with bit length 2n for n=1 through 10, and comparison with
the 22 terms in the [OEIS A386705 b-file](https://oeis.org/A386705/b386705.txt).
The checker also compares the general bivariate series with direct digit
enumeration in three bases for five offset pairs and checks the two unequal-run
row-sum series through length 32. Expected output appears in `verification.txt`.

In the pinned [Lean file](https://github.com/the-omega-institute/trureturing/blob/5e018914728cd616ad34c76bece23221af5c7df4/D5/S1/Digit/EqualBinaryRunBridge.lean),
`full_claim` proves the initial values and recurrence for the literal
distinct-integer sum. Theorem 1 gives a written proof that also derives
the generating function and closed form. The first-order recurrence, general
count and sum series in Theorem 2, and the specializations in Corollary 3
are established by the written arguments.
