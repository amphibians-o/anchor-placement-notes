"""v0.3.1 even-N check: the reduced scalar criterion versus a direct scan.

For N = 2m anchors (m = 3, N = 6) on an allowed arc of width Omega, Section 7.2
predicts the best height (margin) layout and the best error layout from the sign
of two scalar functions on the reduced interval u in [u_lo, u_hi], with
v = (Omega - m*u)/(m-1) and gaps alternating u, v, u, v, u plus the closing gap
L = 2*pi - Omega.

Sign conventions, stated once. With G = U + V and W = h^2 + eps^2 - G:
    gW = K*B + A*N0 = G'/P = -W'/P
    gF = K*B + A*(1 - sqrt(W)/h)*N0 = (E^2)' * sqrt(W) / (P*h)   for W > 0
so sign(gW) is the sign of G' (equivalently minus the sign of W'), and sign(gF)
is the sign of (E^2)'.

The script compares that prediction with a direct scan that never uses the
reduction: for each candidate u it places the 6 anchors, enumerates all 20
retained triples and all 8 sign corners, solves the range equations as in
check_arc.cpp, and takes
    W(u) = min z^2 over all triples and corners,
    E(u) = max |reconstruction - true point| over feasible corners.

Exit code: 0 when the criterion and the scan agree on every sampled width,
1 when any width disagrees. `--self-test` injects one deliberate disagreement
and must therefore exit 1.

Standard library only. Floating point, not interval arithmetic.
"""
import itertools
import math
import sys

R, h, eps = 4.0, 3.0, 0.025
D = math.hypot(R, h)
K = (D * eps / R) ** 2
A = 2 * D * eps
M = 3                      # N = 2m = 6
GRID = 1200                # scan points per width
TOL_STEPS = 3.0            # endpoint iff within this many grid steps of an end


def interval(Om, m=M):
    L = 2 * math.pi - Om
    return max(0.0, 2 * math.pi / m - L), Om / (2 * m - 1)


def layout(u, Om, m=M):
    v = (Om - m * u) / (m - 1)
    a = [0.0]
    for g in [u, v, u, v, u]:                 # 2m-1 = 5 internal gaps
        a.append(a[-1] + g)
    return a


def triple_corners(t1, t2, t3):
    ax, ay = R * math.cos(t1), R * math.sin(t1)
    ux, uy = R * math.cos(t2) - ax, R * math.sin(t2) - ay
    vx, vy = R * math.cos(t3) - ax, R * math.sin(t3) - ay
    det = ux * vy - uy * vx
    out = []
    for s in itertools.product((-1, 1), repeat=3):
        d = [eps * eps + 2 * D * eps * x for x in s]
        B, C = (d[0] - d[1]) / 2, (d[0] - d[2]) / 2
        x = (B * vy - uy * C) / det
        y = (ux * C - B * vx) / det
        q = d[0] + 2 * (ax * x + ay * y)
        out.append((h * h + q - x * x - y * y, x * x + y * y))
    return out


def brute(u, Om):
    ang = layout(u, Om)
    W, E = float("inf"), 0.0
    for tri in itertools.combinations(range(6), 3):
        for z2, p2 in triple_corners(*(ang[i] for i in tri)):
            W = min(W, z2)
            if z2 >= 0.0:
                E = max(E, math.sqrt(p2 + (math.sqrt(z2) - h) ** 2))
    return W, E


def reduced(u, Om, m=M):
    """Section 7.2 quantities. gW = G'/P = -W'/P, gF = (E^2)'*sqrt(W)/(P*h)."""
    al = m / (m - 1)
    v = (Om - m * u) / (m - 1)
    P = 1.0 / (math.sin(u / 2) ** 2 * math.sin(v / 2) ** 2)
    C = 1.0 / math.tan(u / 2) / math.tan(v / 2)
    U, V = K * P, A * C
    W = h * h + eps * eps - U - V
    Bq = -1.0 / math.tan(u / 2) + al / math.tan(v / 2)
    N0 = (al * math.sin(u) - math.sin(v)) / 4.0
    gW = K * Bq + A * N0
    gF = K * Bq + A * (1.0 - math.sqrt(W) / h) * N0 if W > 0 else float("nan")
    return W, U, V, gW, gF


def bisect_root(f, a, b, it=200):
    fa = f(a)
    for _ in range(it):
        mid = 0.5 * (a + b)
        fm = f(mid)
        if (fa > 0) == (fm > 0):
            a, fa = mid, fm
        else:
            b = mid
    return 0.5 * (a + b)


def feasible_span(Om, m=M):
    """Closed sub-interval of [u_lo, u_hi] where W >= 0, or None."""
    lo, hi = interval(Om, m)
    n = 400
    us = [lo + (hi - lo) * i / n for i in range(n + 1)]
    ok = [u for u in us if reduced(u, Om, m)[0] >= 0.0]
    if not ok:
        return None
    a, b = min(ok), max(ok)
    if a > lo:
        a = bisect_root(lambda t: reduced(t, Om, m)[0], lo, a)
    if b < hi:
        b = bisect_root(lambda t: reduced(t, Om, m)[0], b, hi)
    return a, b


def classify(Om, m=M):
    """Predict (kind, argument) for the height optimum and the error optimum."""
    lo, hi = interval(Om, m)
    d = 1e-9 * (hi - lo)
    if reduced(lo + d, Om, m)[3] >= 0.0:          # gW = G'/P >= 0 : W decreasing
        kindW, argW = "endpoint(lo)", lo
    elif reduced(hi - d, Om, m)[3] <= 0.0:
        kindW, argW = "endpoint(hi)", hi
    else:
        kindW = "interior"
        argW = bisect_root(lambda t: reduced(t, Om, m)[3], lo + d, hi - d)
    span = feasible_span(Om, m)
    if span is None:
        return lo, hi, kindW, argW, "infeasible", float("nan"), None
    a, b = span
    if b - a <= 1e-12:
        kindE, argE = "endpoint(span)", a
    elif reduced(a + d, Om, m)[4] >= 0.0:
        kindE, argE = "endpoint(lo)", a
    elif reduced(b - d, Om, m)[4] <= 0.0:
        kindE, argE = "endpoint(hi)", b
    else:
        kindE = "interior"
        argE = bisect_root(lambda t: reduced(t, Om, m)[4], a + d, b - d)
    return lo, hi, kindW, argW, kindE, argE, span


def scan(Om, m=M):
    lo, hi = interval(Om, m)
    step = (hi - lo) / GRID
    bestW, argW, bestE, argE = -float("inf"), lo, float("inf"), lo
    for i in range(GRID + 1):
        u = lo + i * step
        Wb, Eb = brute(u, Om)
        if Wb > bestW:
            bestW, argW = Wb, u
        if Wb >= 0.0 and Eb < bestE:
            bestE, argE = Eb, u
    def kind(arg):
        if arg - lo <= TOL_STEPS * step:
            return "endpoint(lo)"
        if hi - arg <= TOL_STEPS * step:
            return "endpoint(hi)"
        return "interior"
    return bestW, argW, kind(argW), bestE, argE, kind(argE), step


def run_width(Om):
    """One width: analytic prediction, direct scan, and their agreement."""
    lo, hi, kW, aW, kE, aE, span = classify(Om)
    bW, sW, skW, bE, sE, skE, step = scan(Om)
    okW = kW == skW and abs(aW - sW) <= 4 * step
    okE = kE == skE and abs(aE - sE) <= 4 * step
    dW = abs(bW - reduced(sW, Om)[0])
    return dict(lo=lo, hi=hi, kW=kW, aW=aW, kE=kE, aE=aE, span=span,
                bW=bW, sW=sW, skW=skW, bE=bE, sE=sE, skE=skE,
                ok=okW and okE, dW=dW, step=step)


def main(argv):
    inject = "--self-test" in argv
    print("# even-N check, N=6 (m=3, alpha=1.5), R=4 h=3 eps=0.025")
    print("# analytic = Section 7.2 sign criterion on the reduced interval")
    print("# scan     = direct enumeration of all 20 triples x 8 corners per candidate u")
    print("# gW = G'/P = -W'/P ;  gF = (E^2)' * sqrt(W) / (P*h)")
    if inject:
        print("# SELF-TEST: one deliberate disagreement is injected at 270 deg")
    print()
    for Omdeg in (282.0, 288.0):
        r = run_width(math.radians(Omdeg))
        print(f"Omega = {Omdeg:.0f} deg   u in [{math.degrees(r['lo']):.3f}, "
              f"{math.degrees(r['hi']):.3f}] deg, W>=0 on "
              f"[{math.degrees(r['span'][0]):.3f}, {math.degrees(r['span'][1]):.3f}] deg")
        print(f"  height: analytic {r['kW']} at {math.degrees(r['aW']):.4f}; "
              f"scan {r['skW']} at {math.degrees(r['sW']):.4f}; max W {r['bW']:.9f}")
        print(f"  error : analytic {r['kE']} at {math.degrees(r['aE']):.4f}; "
              f"scan {r['skE']} at {math.degrees(r['sE']):.4f}; min E {r['bE']:.9f}")
        print(f"  gap between the two optima: {abs(math.degrees(r['aW'] - r['aE'])):.4f} deg")
        print()
    print("sweep 242..298 deg (regular hexagon is not optimal below 300 deg)")
    widths = list(range(242, 300, 2))
    bad, maxd = 0, 0.0
    for Omdeg in widths:
        r = run_width(math.radians(Omdeg))
        maxd = max(maxd, r["dW"])
        agree = r["ok"]
        if inject and Omdeg == 270:
            agree = False
        if not agree:
            bad += 1
        print(f"  {Omdeg:4d}  W {r['kW']:>12s}/{r['skW']:<12s} "
              f"{math.degrees(r['aW']):7.3f}/{math.degrees(r['sW']):7.3f}   "
              f"E {r['kE']:>12s}/{r['skE']:<12s} "
              f"{math.degrees(r['aE']):7.3f}/{math.degrees(r['sE']):7.3f}  "
              f"{'agree' if agree else 'MISMATCH'}")
    print(f"  widths checked: {len(widths)}, disagreements: {bad}")
    print(f"  max |W_scan - W_reduced| over all {len(widths)} widths: {maxd:.3e}")
    print()
    if inject:
        print("verdict: injected disagreement was detected (expected for --self-test)"
              if bad == 1 else f"verdict: injection not isolated, {bad} disagreements")
        return 1 if bad == 1 else 2
    print("verdict: the reduction and the direct scan agree on every sampled width"
          if bad == 0 else f"verdict: {bad} width(s) disagree")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
