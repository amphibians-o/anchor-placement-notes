# Robust three-range reconstruction after arbitrary anchor loss on a circular arc

**Research draft v0.3 · 2026-12-14 · priority not established**

*English paper text, version 0.3, kept as written. The Japanese cover page is [`README.md`](README.md); the checks are described in [`RUN.md`](RUN.md). Not peer reviewed. No claim of priority.*

## Abstract

For exact three-range interpolation in a known half-space, we ask two distinct design questions: can every admissible finite error vector be interpolated, and how small can the worst Euclidean displacement be? The anchors lie on a circle, the nominal target is on its normal axis, and any three anchors may remain. On a full circle regular spacing optimizes both objectives. On an arc of span at most a semicircle, odd numbers of anchors still use equal gaps, while even numbers admit an exact alternating one-parameter reduction. For four anchors on a semicircle and strictly positive feasibility margin, we prove that the two optimal configurations are distinct. A cyclic-neighbor reduction yields a linear-time check after sorting, and extends the design characterization to arbitrary arc widths for four or more anchors. The results concern exact interpolation, not minimax estimation over all possible estimators.

## 1. Model and two objectives

Let $a_i\in\mathbb R^2$ be distinct anchors on a radius-$R>0$ circle centered at the origin. The true point is $(0,0,h)$, $h>0$, and $D=\sqrt{R^2+h^2}$. On any retained triple, the reported ranges are $D+e_i$, $|e_i|\le\epsilon<D$, independently. Require a point $(p,z)$ with $z\ge 0$ matching all three reported ranges exactly. The choice of sign is external information, not inferred from the ranges.

Write $W$ for the minimum reconstructed $z^2$ over all triples and box inputs, using the algebraic extension even when this height squared is negative. All inputs have an exact reconstruction iff $W\ge0$. On feasible designs let $E$ be the maximum Euclidean error relative to the true point. We compare maximizing $W$ at **fixed** $\epsilon$ with minimizing $E$. Maximizing the tolerable $\epsilon$ is a separate problem. At $W=0$ the closed half-space still allows interpolation, but there is no positive height margin.

## 2. Exact triple reduction

Set $\delta_i=(D+e_i)^2-D^2$. These vary independently on $[\epsilon^2-2D\epsilon,\epsilon^2+2D\epsilon]$. Squared-range equations become $\delta_i=q-2a_i\cdot p$, where $q=\|p\|^2+z^2-h^2$. The three distinct points are noncollinear, so $p,q$ are affine in $\delta$. Thus $z^2=h^2+q-\|p\|^2$ is concave; its minimum is at a box vertex. On the feasible box the squared error $q+2h^2-2h\sqrt{z^2}$ is convex, so its maximum is at a box vertex too.

For mixed signs, let $a,b$ be the two cyclic gaps from the sign-isolated anchor to the neighboring anchors of that triple. Let $H=2R\sin(a/2)\sin(b/2)$ be its perpendicular altitude above the opposite chord. The linear equations give
- $\|p\|^2=(2D\epsilon/H)^2=:U$;
- $q=\epsilon^2\pm 2D\epsilon\cot(a/2)\cot(b/2)$, with either sign attainable. Indeed the interpolation weight of the isolated anchor at the origin is $(1-\cot(a/2)\cot(b/2))/2$. Same-sign vertices instead give $p=0$ and $q=\epsilon^2\pm2D\epsilon$.

Suppose the triple has ordered gaps $a,b>0$ between consecutive points within an arc of width at most $\pi$. The middle anchor gives the smallest altitude, since the other heights replace one factor by $\sin((a+b)/2)$. It also gives the largest absolute cotangent product: the other two replace one factor by $|\cot(\pi-(a+b)/2)|=\cot((a+b)/2)$. Its product is at least 1. Hence the middle isolated sign simultaneously attains the largest squared planar displacement $U$ and the widest deviation $V=2D\epsilon\cot(a/2)\cot(b/2)$ in $q$. In particular the same-sign cases are dominated. For fixed $q$ the squared error increases with $U$ on the feasible domain. At the enlarged $U$, the two extreme possible heights squared straddle $h^2+\epsilon^2-U\le h^2$ (since $U\ge\epsilon^2$); the lower endpoint has the larger square-root displacement from $h$, by concavity and monotonicity of square root. Thus exactly
$$W=h^2+\epsilon^2-U-V,\qquad E^2=U+(h-\sqrt W)^2.$$
Here $W$ is computed even if negative, but $E$ is only defined if $W\ge0$.

## 3. Arcs of span $0<\Omega\le\pi$

We have $\epsilon>0$ below. On the feasible domain, both loss criteria worsen if either $U$ or $V$ increases. Increasing either angular gap at fixed other gap strictly reduces them. Thus we can use the full allowed span. A nonconsecutive triple has two gaps each dominating two consecutive gaps: take the gap immediately on either side of its middle anchor. As the adjacent triples also occur among retained triples, the worst over all triples equals the worst over adjacent gap pairs.

**Odd $N=2k+1$.** The $2k$ gaps can be grouped into the disjoint neighboring pairs $(g_1,g_2),(g_3,g_4),\dots$. One has sum at most $\Omega/k$. At fixed sum $s\le\pi$, both $U$ and $V$ are minimized by equal angles: put $d=\cos((a-b)/2)-\cos(s/2)$, then $U$ is proportional to $1/d^2$, and $V=2D\epsilon(1+2\cos(s/2)/d)$. The optimum for this pair is bounded below in loss by $a=b=\Omega/(2k)$, which equal spacing attains for every pair. This proves simultaneous optimality (for $E$ when feasible).

**Even $N=2k+2$.** There are $2k+1$ gaps. For each adjacent gap pair label its odd-indexed gap $u$ and its even-indexed gap $v$. Give pair $(g_{2j-1},g_{2j})$ weight $(k-j+1)/(k(k+1))$ and pair $(g_{2j},g_{2j+1})$ weight $j/(k(k+1))$, for $j=1,\dots,k$. They sum to one, and the weighted average of $(k+1)u+kv$ is precisely the sum of all gaps. Therefore some pair satisfies $(k+1)u+kv\le\Omega$. This pair cannot outperform the optimum of its single-pair problem with equality, since increasing a gap to use the remaining budget improves the pair. Conversely, alternating $(u,v,u,\dots,v,u)$ realizes any equality pair as every adjacent constraint. This is an exact one-dimensional reduction for each objective, separately. It requires no joint convexity in the two gaps.

## 4. Sharp separation: four anchors on a semicircle

For $N=4,\Omega=\pi$, place the three gaps $(x,\pi-2x,x)$, $0<x<\pi/2$. Let $t=\sec x>1$, $K=(D\epsilon/R)^2$, $A=2D\epsilon$ and
$$P(t)=\frac{2t^3}{t-1},\quad U=KP(t),\quad V=A(1+t),\quad W=h^2+\epsilon^2-U-V.$$
Since $P''(t)=4+4/(t-1)^3>0$, $U$ is strictly convex; it has its unique minimum at $3/2$. The unique maximizer $t_H$ of $W$ satisfies $KP'(t_H)=-A$, hence $1<t_H<3/2$. Suppose $W(t_H)>0$. The feasible interval is closed inside $t>1$. The squared error $F=U+(h-\sqrt W)^2$ is strictly convex there: $W$ is concave and $w\mapsto(h-\sqrt w)^2$ is convex and decreasing on $[0,h^2]$. On the interior, $F'(t_H)=-A<0$. At $t=3/2$, $F'>0$ if $W>0$ there; if the right feasibility endpoint occurs first, $F'\to+\infty$ from the left, since $W'=-(U'+A)<0$ at that endpoint. Therefore the unique error minimizer $t_E$ satisfies
$$1<t_H<t_E<3/2.$$
The efficient trade-off among all designs (up to placement/reflection on the semicircle) is $[t_H,t_E]$: over this interval margin strictly decreases and error strictly decreases; points outside are dominated by an endpoint, and nonalternating designs are strictly dominated by making the two outer gaps equal for a fixed middle gap. At $\epsilon=0$ the separation disappears; if the best margin is exactly zero there is only one feasible parameter and no strict separation.

### Numerical reproduction

$R=4$, $h=3$, $\epsilon=0.025$. Angles in degrees, lengths in model units.

| objective / baseline | outer gap $x$ | min height squared $W$ | worst position error $E$ |
|---|---:|---:|---:|
| equal gaps | 60.000000 | 8.235000 | 0.180586 |
| maximize $W$ | 23.117879 | 8.450042 | 0.193452 |
| minimize $E$ | 42.316203 | 8.398822 | 0.155237 |

The error optimum reduces $E$ by about 14.04% versus equal spacing in this model. The finite benchmark is not a proof; the proof is above. Run `g++ -std=c++17 -O2 check.cpp -o check && ./check`. The checker used in this draft compares the formula on 9,876 synthetic, generally nonsymmetric four-anchor layouts against direct solution for every retained triple and its eight error vertices, including infeasible cases. It uses floating point, not interval certification.

## 5. Full circle contrast

With $N\ge4$, set $u=\pi/N$. In a regular $N$-gon, any gap of any triple is between $2u$ and $2\pi-2u$. Thus every mixed sign has $\|p\|\le D\epsilon/(R\sin^2 u)$ and $|q-\epsilon^2|\le2D\epsilon\cot^2u$. The same-sign vertices also fit these bounds. A consecutive triple with middle anchor range high and neighboring ranges low realizes both adverse bounds. Conversely, among the cyclic consecutive pairs of gaps of any $N$-point placement, there is one whose sum is at most $4\pi/N\le\pi$. Its sine product is at most $\sin^2u$ and its cotangent product is at least $\cot^2u$, by the fixed-sum identities above. Its middle-high vertex gives no greater $W$ and no smaller $E$ than the regular case, if feasible. The full-circle optimum is simultaneous; if the regular polygon is infeasible then every design is infeasible.

## 6. Cyclic neighbors and all arc widths ($N\ge4$)

Let all cyclic gaps sum to $2\pi$. Define $U,V$ as in §2 for a mixed-sign corner, taking the absolute value of the cotangent product in $V$. For a triple with ordered cyclic gaps $a\le b\le c$, the common vertex of $a,b$ attains the largest $U$ and $V$ simultaneously. If $c\le\pi$, this follows from monotonicity of sine and cotangent of the half-gap. If $c>\pi$, the effective minor gap $2\pi-c=a+b$ is at least $b$ and below $\pi$, giving the same comparison. Replace $a,b$ at that vertex by the immediate clockwise and counterclockwise gaps of the full anchor set. They are individually no larger, both below $\pi$, and the resulting triple is valid. Its mixed-sign corner dominates both metrics. For $N\ge4$ some adjacent pair has sum at most $4\pi/N\le\pi$; it dominates the same-sign corners since its cotangent product is at least one and its planar displacement is at least $\epsilon^2$ in squared units. The low-$q$ sign is the adverse one by §2. For $N=3$ keep the same-sign alternatives. We obtain a linear check in $N$ once the anchor angles are sorted, compared with enumerating all triples. No such reduction is claimed for an arbitrary input list of permitted triples.

**Cut at a largest cyclic gap $s$.** For $N\ge4$ the two mixed corners using the cut gap are dominated by internal pairs: keep the first internal gap at that end and substitute the next internal gap for the cut. If $s\le\pi$ the substituted gap is no larger. If $s>\pi$ the substituted gap is at most the sum of all internal gaps $2\pi-s$, which is the effective minor cut gap. All remaining gaps are below $\pi$. A configuration fits an allowed arc of width $\Omega$ iff it has a cyclic gap at least $L=2\pi-\Omega$.

**Regular-polygon regime.** If $L\le 2\pi/N$, the regular polygon fits, and §5 proves simultaneous optimality. Suppose instead $L>2\pi/N$; in particular the largest gap $s\ge L$.

**Odd $N=2k+1\ge5$.** After cutting at $s$, use §3's disjoint adjacent pairs. Some pair sums to at most $2(2\pi-s)/(N-1)\le 4\pi/N<\pi$. Balancing that pair at fixed sum and then increasing each gap to $g=\Omega/(N-1)$ cannot worsen either criterion. The configuration with every internal gap equal to $g$ attains that bound, and $g\le L$ guarantees no adverse wrap pair.

**Even $N=2m\ge4$.** Use §3's weighting with its index $k=m-1$. Some ordered internal pair $(a,b)$ has weighted length $ma+(m-1)b\le2\pi-s$. Pad that pair to equality without exceeding $\min(s,\pi)$ in either gap: this cap has enough total capacity since $s\ge2\pi/N$, and padding only improves both metrics. We can take $a\le b$: if inverted, swap the two gap sizes and use the resulting extra budget to increase the smaller first gap by $(a-b)/m$ (where $a,b$ denote the pre-swap values). Now either:
1. $b\le L$. Pad the pair to $mu+(m-1)v=\Omega$, keeping $u\le v\le\min(L,\pi)$; the latter cap has enough total capacity. Larger gaps do not make either criterion worse.
2. $b>L$. Let $T=2\pi/m$. Since $b\le s$, the budget equation gives $a+b\le T\le\pi$. Also $L>T/2$. Replace $(a,b)$ by $(a+b-L,L)$, balancing the pair at fixed sum, then enlarge the first gap to $T-L$. These changes improve or preserve both metrics. The resulting pair satisfies $m(T-L)+(m-1)L=\Omega$ and uses $u\le v\le L$.

Conversely, any $u,v$ with $0<u\le v\le L$, $mu+(m-1)v=\Omega$, defines an alternating layout with closing gap $L$; every internal pair is $(u,v)$ up to permutation and wrap pairs cannot worsen it. The best layout for each objective is therefore found by a constrained scalar optimization. In the short-arc regime the useful parameter interval is $\max(0,2\pi/m-L)\le u\le\Omega/(2m-1)$ with $u>0$. This theorem does not imply that both objectives always have different optima beyond a semicircle.

**Reproduction.** Compile and run check_arc.cpp with C++17. It compares the sorted-neighbor rule against direct triple/eight-corner enumeration across 5,986 layouts, including 3,072 genuinely wider than a semicircle and 567 three-anchor tests. A separate constructive implementation compares both objectives before and after the proved replacement, using the direct corner oracle on each side. It passed 11,972 paired comparisons (two arc widths per sampled configuration); this checks the constructive dominance, not numerical attainment of every scalar optimum. Fixed four-anchor angular scans straddle $180^\circ$, and $270^\circ$ where a square first fits. At $210^\circ$ in the §4 numerical model, the outer gap maximizing the margin is $30^\circ$ at the boundary, and the grid estimate for the error-optimal outer gap is $49.436^\circ$. The scans illustrate the scalar theorem; they do not certify the optimized angles or test every even-$N$ optimizer. These are geometry tests, not rig performance measurements.

## 7. Three anchors and the boundary versus interior optimum

### 7.1 Three anchors: keep the same-sign vertex

**Proposition.** With three anchors allowed in an arc of width $\Omega\in(0,2\pi]$, the equal internal gaps $\min(\Omega/2,2\pi/3)$ simultaneously maximize $W$ and minimize $E$ when the design is feasible. Uniqueness is not claimed.

Cut at a largest gap, so the internal gaps $a,b<\pi$ have sum $s\le\min(\Omega,4\pi/3)$. Their common vertex realizes the worst mixed corner as in §6. Set $K=(D\epsilon/R)^2$, $A=2D\epsilon$, $c=\cos(s/2)$ and $y=1/(\cos((a-b)/2)-c)$. At the adverse mixed corner $U=4Ky^2$ and $V=A(1+2cy)\ge0$. For the same-sign low-range corner take $U=0,V=A$; it is always necessary to evaluate this corner, even if $V<A$ at the mixed corner. Among the two signs at each of these types, the lower $q$ is adverse by §2. For fixed $s$ define $G(y)=4Ky^2+A(1+2cy)$; then the loss in minimum height equals $\max(G(0),G(y))$, subtracted from $h^2+\epsilon^2$. Both $G$ and
$$F(y)=2h^2+\epsilon^2-A(1+2cy)-2h\sqrt{h^2+\epsilon^2-G(y)}$$
are convex on the domain of the latter. If the same-sign term is infeasible, every design is infeasible. Otherwise on a feasible segment from 0 to $y$, for convex $f$, $\max(f(0),f(y))$ is nondecreasing in $y\ge0$: apply convexity to an intermediate point of $[0,y]$. Apply this to $G$ and $F$. Thus equalizing $a,b$ is optimal for each fixed $s$. In the equal-gap configuration $U$ is proportional to $\csc^4(s/4)$, $V$ to $\cot^2(s/4)$, both decreasing up to $s=4\pi/3$. Decreasing both improves the mixed corner while the same-sign corner is unchanged. This proves the proposition, including the feasible boundary with zero height and the trivial $\epsilon=0$ case.

For $R=4,h=3,\epsilon=1$ on a regular triangle, the worst height squared is zero from the same-sign corner; the worst mixed height squared is $35/9$. A verifier that ignores the same-sign corner falsely reports a strictly positive margin here. An exact rational non-equilateral fixture in the checker has the same optimal $W=0,E^2=9$, so even in the positive tolerance regime uniqueness need not hold.

### 7.2 Even N: derivative tests on the reduced interval

For $N=2m\ge4$, let $\alpha=m/(m-1)$, $v=(\Omega-mu)/(m-1)$, $P=\csc^2(u/2)\csc^2(v/2)$, $C=\cot(u/2)\cot(v/2)$. On the reduced interval $u\le v$ and $u+v\le\pi$. Thus $U=KP$ and $V=AC$. Define
$$B=P'/P=-\cot(u/2)+\alpha\cot(v/2),\qquad N_0=C'/P=(\alpha\sin u-\sin v)/4.$$
Here $B'>0$ and $N_0'=\alpha(\cos u+\cos v)/4\ge0$. With $G=U+V$ the sign of $G'$ is the sign of the strictly increasing $KB+AN_0$ for positive $\epsilon$. The height optimum is therefore the left endpoint (if its derivative sign permits) or the unique zero, except when the interval collapses. At the equal-gap right endpoint the sign is positive. At $B=0$, $\tan(v/2)=\alpha\tan(u/2)$ gives $N_0>0$; the same implication holds if $B>0$. Thus to the left of a height optimum where $G'<0$ we must have $B<0$. For positive $W$, the sign of the derivative of $F=E^2$ is the sign of
$$KB+A(1-\sqrt{W}/h)N_0.$$
It is negative there: if $N_0\le0$ both terms are nonpositive and $KB<0$; if $N_0>0$ this is less than $G'/P$. At an interior height optimum, $B<0$, $N_0>0$, and $F'=-A C'<0$ when $W>0$. To its right $W$ is decreasing and $N_0>0$, so the displayed expression strictly increases. The same increasing-sign test applies from the left endpoint if that endpoint maximizes $W$: it has $G'\ge0$, which entails $N_0>0$. At a right feasibility boundary $W=0$ with strictly positive $G'$, the normalized expression tends to $G'/P>0$; at the equal-gap bound it is also positive if the bound is feasible. So the feasible error optimum is the left endpoint or a unique root. If the left endpoint is the height optimum with $W>0$, the two designs coincide exactly when the displayed expression there is nonnegative. If the maximum feasible margin is zero, only the unique height optimum is feasible (ignoring trivial zero-error or degenerate-interval cases). This is a per-width criterion, not a proof about how many switches occur as the allowed arc width varies.

### 7.3 Exact regression cases

The Python standard-library oracle in exact_check.py directly solves all 32 rational box corners for a square and for each of two distinct four-anchor semicircle layouts. At square error tolerance $2/3$ the worst height squared is zero and $E^2=106/9$; a perturbation of either sign by $10^{-12}$ gives the corresponding strict feasibility or infeasibility, without rounding. For semicircle tolerance $\epsilon=32/125$, the analytic equal-gap solution cannot fit the entire box, with $W=-3951/15625$. The unequal configuration $t=5/4$ has $W=26649/15625$. Differentiation and exact rational comparison give $5/4<t_E<73/55$, with both bracket endpoints checked by the independent corner oracle. The oracle computes geometry with rational numbers, not the C++ floating-point formula; on the square boundary it verifies the worst error by exact comparison after squaring only a nonnegative expression. The denser C++ comparisons are complementary, not exact certificates.


## 8. Prior work, limits, and the next experiment

- [Ko et al. (2025), Optimal Ground-Based Anchor Placements for Least-Squares Multilateration](https://doi.org/10.1049/ell2.70344) has very similar equidistant circle geometry but designs for least-squares error variance rather than exact finite-box interpolability and displacement under every three-survivor pattern.
- [Achanta, Xu and Dasgupta, Matrix Design for Optimal Sensing](https://arxiv.org/abs/1212.3359) studies worst survivor-submatrix conditioning. The analogous erasure objective is not a proof of the nonlinear range or branch-feasibility result here.
- [Calafiore, Geometry-Aware Set-Membership Multilateration](https://arxiv.org/abs/2603.14263) studies unknown-but-bounded ranges and geometry-driven anchor selection, including scatter-based surrogates and finite directional bounds. The present result concerns exact fitting of every box point, not the enclosing geometry of targets consistent with one observation.
- [Subperiodic trigonometric interpolation and quadrature](https://www.sciencedirect.com/science/article/pii/S0096300312004237) is relevant because the squared-range equations are affine-trigonometric in anchor angle. Its objective is interpolation and quadrature, not the finite reconstruction height and Euclidean errors above.

These comparisons establish a precise question, not academic priority. The scope proved here excludes unequal error bounds, nonaxial targets, unknown side, fewer than three surviving anchors, and overspecified fits using all surviving measurements. The phrase “any three survive” means up to $N-3$ losses with exactly three retained, not one loss unless $N=4$.

**Registered practical comparison.** On a copy of a rig with calibrated 3D anchor positions, pick one attachment with at least four candidate points and export actually visible triples for a few poses. Compare equal gaps, the analytic placement when the calibrated model applies, and a discrete search on those recorded visibility masks. Record exact-fit failures, minimum reconstructed height squared, worst reconstructed error (local units, not screen px), and how often the assumptions fail. For noncircular sets or correlated errors use this model as a baseline, not as certification. No rig integration, renders, or asset changes were performed here.

