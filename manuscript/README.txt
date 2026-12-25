Three-colorings of the nine-row triangular lattice

Compile note.tex with Tectonic 0.17.0 using
    tectonic note.tex
Alternatively run pdflatex note.tex twice. The bibliography is inline.

Run the finite checks with Python 3.9 or later using
    python3 verify.py
The program uses the standard library and integer arithmetic. It checks
the two nine-row examples and the eleven-row coloring. The searches
use the following upper bounds, with nodes including the root.

  Monochromatic triples   Deletions     Nodes   Up to color names
                      3           0   3994755                  90
                      0           2   2324731                 396
                      1           1   2168505                   0

Every solution uses both budgets in full. The first two rows give
15 and 66 classes under color permutations and geometric symmetries.
The program checks disjointness and the marked triangle condition,
then lists representatives of the nine orbits of 51 deletion pairs.
Point indices start at zero in lexicographic order. In memory, 3
denotes a deletion in the enumeration. In the four-color example
the character 3 is an ordinary color.

The linked Lean theorem covers the existence of a monochromatic
equilateral triangle on nine rows. Section 2 counts weighted copies
at integer scales. Section 3 counts rotated copies using residues.
Both incidence bounds are written proofs.

Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.
