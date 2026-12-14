# Reproduce the research checks

From this directory:
    g++ -std=c++17 -O2 -Wall -Wextra -pedantic check.cpp -o check
    ./check
    g++ -std=c++17 -O2 -Wall -Wextra -pedantic check_arc.cpp -o check_arc
    ./check_arc
    python3 exact_check.py

check.cpp: default reproducibility test for semicircle four-point model, 9,876 layouts. check_arc.cpp: cyclic reduction versus independently solving design equations, and constructive dominance tested against the direct oracle. Cases close to zero are checked separately by exact rational regression. check_arc.cpp takes the top 53 bits of each generator output, not a library-dependent uniform-real distribution. The older check.cpp uses the standard distribution: its acceptance counts may vary by implementation. Floating point, especially long double, may vary by platform. The exact checker uses Python fractions and has no nonstandard dependencies.

The paper and test report are not a claim of academic priority or measured production improvement. No proprietary geometry is included.
