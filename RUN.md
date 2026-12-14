# Reproduce the checks

From this directory:

    g++ -std=c++17 -O2 -Wall -Wextra -pedantic check.cpp -o check
    ./check
    g++ -std=c++17 -O2 -Wall -Wextra -pedantic check_arc.cpp -o check_arc
    ./check_arc
    python3 exact_check.py
    python3 check_even.py

These are regression tests, not proofs. The proofs are in paper.md.

check.cpp: default semicircle four-point model, 9,876 layouts, formula versus direct
solution for every retained triple and its eight error vertices.

check_arc.cpp: cyclic reduction versus independently solving the design equations, and
constructive dominance tested against the direct oracle. Cases close to zero are checked
separately by exact rational regression. check_arc.cpp takes the top 53 bits of each
generator output, not a library-dependent uniform-real distribution. The older check.cpp
uses the standard distribution: its acceptance counts may vary by implementation.
Floating point, especially long double, may vary by platform: the minimiser printed by
check.cpp can differ in its last two digits across compilers (observed 42.316203463 versus
42.316203465 degrees), while W and E agree to the printed precision.

exact_check.py: rational oracle (Python fractions, standard library only) for the boundary
fixtures. Exact, but only for those fixtures.

check_even.py: even N (N=6, m=3). Compares the reduced scalar criterion of Section 7.2
against a direct scan that solves all 20 triples and all eight corners for each candidate
gap. The two required widths are 282 deg (height optimum at the left endpoint, error
optimum interior) and 288 deg (both at the left endpoint); the script also sweeps 29
widths from 242 deg to 298 deg and prints any disagreement.

The paper and test report are not a claim of academic priority or measured production
improvement. No proprietary geometry is included.
