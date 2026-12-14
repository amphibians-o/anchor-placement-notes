# Reproduce the checks

From this directory:

    g++ -std=c++17 -O2 -Wall -Wextra -pedantic check.cpp -o check
    ./check
    g++ -std=c++17 -O2 -Wall -Wextra -pedantic check_arc.cpp -o check_arc
    ./check_arc
    python3 exact_check.py
    python3 check_even.py
    python3 check_even.py --self-test      # must exit nonzero
    python3 check_separation.py            # near-degenerate case, eps=0.30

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
gap. Sign conventions used there: gW = G'/P = -W'/P, and gF = (E^2)' * sqrt(W) / (P*h).
The two required widths are 282 deg (height optimum at the left endpoint, error optimum
interior) and 288 deg (both at the left endpoint); the script also sweeps 29 widths from
242 deg to 298 deg, prints any disagreement, and reports max |W_scan - W_reduced| over all
29 widths. Exit code is 0 only if every width agrees; --self-test injects one deliberate
disagreement and must exit 1.

check_separation.py: semicircle, four anchors, R=4 h=3 eps=0.30, the near-degenerate case
where W(3/2) < 0 so the right feasible endpoint t_R lies below 3/2. Checks W(3/2) < 0,
max W > 0, t_H < t_E < t_R, and compares the error at the optimum with the error at the
endpoint using the direct corner oracle. Exit code 0 only if all four checks pass.

The paper and test report are not a claim of academic priority or measured production
improvement. No proprietary geometry is included.
