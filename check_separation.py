"""v0.3.1 regression test: semicircle, four anchors, R=4 h=3 eps=0.30.

This is the near-degenerate case in which W(3/2) < 0, so the right feasibility
endpoint t_R lies below 3/2 and W(t_R)=0. Section 4.3 then predicts
t_H < t_E < t_R with the error at t_E strictly below the error at t_R.

The script checks exactly that, compares the analytic optimum with the direct
corner oracle, and prints the values. It is a regression test, not a proof, and
it does not reproduce rounded constants exactly.

Standard library only. Floating point, not interval arithmetic.
"""
import itertools
import math

R, h, eps = 4.0, 3.0, 0.30
D = math.hypot(R, h)
K = (D * eps / R) ** 2
A = 2 * D * eps


def P(t):
    return 2 * t ** 3 / (t - 1)


def Pp(t):
    return 2 * t ** 2 * (2 * t - 3) / (t - 1) ** 2


def Ppp(t):
    return 4 + 4 / (t - 1) ** 3


def U_V(t):
    return K * P(t), A * (1 + t)


def W(t):
    u, v = U_V(t)
    return h * h + eps * eps - u - v


def dW(t):
    return -K * Pp(t) - A


def E2(t):
    u, _ = U_V(t)
    w = W(t)
    return u + (h - math.sqrt(w)) ** 2


def dE2(t):
    """(E^2)'(t) = KP' + (h - sqrt(W))(KP' + A)/sqrt(W), valid for W > 0."""
    w = W(t)
    return K * Pp(t) + (h - math.sqrt(w)) * (K * Pp(t) + A) / math.sqrt(w)


def bisect(f, a, b, it=300):
    fa = f(a)
    for _ in range(it):
        m = 0.5 * (a + b)
        fm = f(m)
        if (fa > 0) == (fm > 0):
            a, fa = m, fm
        else:
            b = m
    return 0.5 * (a + b)


def oracle(t):
    """Direct solution: every retained triple, every sign corner."""
    x = math.acos(1.0 / t)
    ang = [0.0, x, math.pi - x, math.pi]
    Wm, Em = float("inf"), 0.0
    for tri in itertools.combinations(range(4), 3):
        t1, t2, t3 = (ang[i] for i in tri)
        ax, ay = R * math.cos(t1), R * math.sin(t1)
        ux, uy = R * math.cos(t2) - ax, R * math.sin(t2) - ay
        vx, vy = R * math.cos(t3) - ax, R * math.sin(t3) - ay
        det = ux * vy - uy * vx
        for s in itertools.product((-1, 1), repeat=3):
            d = [eps * eps + 2 * D * eps * z for z in s]
            B, C = (d[0] - d[1]) / 2, (d[0] - d[2]) / 2
            px = (B * vy - uy * C) / det
            py = (ux * C - B * vx) / det
            q = d[0] + 2 * (ax * px + ay * py)
            z2 = h * h + q - px * px - py * py
            Wm = min(Wm, z2)
            if z2 >= 0.0:
                Em = max(Em, math.sqrt(px * px + py * py + (math.sqrt(z2) - h) ** 2))
    return Wm, Em


def main():
    print("# semicircle, four anchors, R=4 h=3 eps=0.30  (near-degenerate case)")
    print("# regression test, not a proof")
    print()
    print(f"  K = {K:.10f}   A = {A:.10f}")
    print(f"  P''(t) > 0 on t>1: min at t=1.5 gives {Ppp(1.5):.6f}")
    print(f"  W(3/2) = {W(1.5):+.9f}")
    print(f"  W(2)   = {W(2.0):+.9f}   (equal gaps: infeasible here)")
    tH = bisect(dW, 1.0 + 1e-9, 1.5)
    print(f"  t_H = {tH:.6f}   max W = {W(tH):+.9f}")
    tR = bisect(W, tH, 1.5)
    print(f"  t_R = {tR:.6f}   W(t_R) = {W(tR):+.3e}")
    tE = bisect(dE2, tH + 1e-9, tR - 1e-12)
    print(f"  t_E = {tE:.6f}   W(t_E) = {W(tE):+.9f}")
    print()
    # the three properties claimed in Section 4.3
    c1 = W(1.5) < 0.0
    c2 = W(tH) > 0.0
    c3 = tH < tE < tR
    print(f"  check W(3/2) < 0            : {'pass' if c1 else 'FAIL'}  ({W(1.5):+.6f})")
    print(f"  check max W > 0             : {'pass' if c2 else 'FAIL'}  ({W(tH):+.6f})")
    print(f"  check t_H < t_E < t_R       : {'pass' if c3 else 'FAIL'}  "
          f"({tH:.6f} < {tE:.6f} < {tR:.6f})")
    print()
    # direct comparison of the optimum against the endpoint
    eOptA = math.sqrt(E2(tE))
    eEndA = math.sqrt(E2(tR))
    Wopt, Eopt = oracle(tE)
    Wend, Eend = oracle(tR)
    print(f"  errors at the optimum and at the right endpoint")
    print(f"    analytic : E(t_E) = {eOptA:.9f}   E(t_R) = {eEndA:.9f}   "
          f"difference {eOptA - eEndA:+.3e}")
    print(f"    oracle   : E(t_E) = {Eopt:.9f}   E(t_R) = {Eend:.9f}   "
          f"difference {Eopt - Eend:+.3e}")
    print(f"    oracle W at t_E = {Wopt:.9f}   analytic W(t_E) = {W(tE):.9f}")
    c4 = Eopt < Eend
    print(f"  check E(t_E) < E(t_R)       : {'pass' if c4 else 'FAIL'}  "
          f"(oracle comparison)")
    print()
    ok = c1 and c2 and c3 and c4
    print("verdict: all four checks pass" if ok else "verdict: at least one check FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
