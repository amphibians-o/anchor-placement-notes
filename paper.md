# Robust three-range reconstruction after arbitrary anchor loss on a circular arc

**Research draft · 2026-12-14 · priority not established**

*This is the author's original English draft, kept as written. The Japanese cover page is [`README.md`](README.md). The draft has not been peer reviewed, and no claim of priority is made.*

## Abstract

For exact three-range interpolation in a known half-space, we ask two distinct design questions: can every admissible finite error vector be interpolated, and how small can the worst Euclidean displacement be? The anchors lie on a circle, the nominal target is on its normal axis, and any three anchors may remain. On a full circle regular spacing optimizes both objectives. On an arc of span at most a semicircle, odd numbers of anchors still use equal gaps, while even numbers admit an exact alternating one-parameter reduction. For four anchors on a semicircle and strictly positive feasibility margin, we prove that the two optimal configurations are distinct. The results concern exact interpolation, not minimax estimation over all possible estimators.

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

## 6. Prior work, limits, and the next experiment

- [Ko et al. (2025), Optimal Ground-Based Anchor Placements for Least-Squares Multilateration](https://doi.org/10.1049/ell2.70344) has very similar equidistant circle geometry but designs for least-squares error variance rather than exact finite-box interpolability and displacement under every three-survivor pattern.
- [Achanta, Xu and Dasgupta, Matrix Design for Optimal Sensing](https://arxiv.org/abs/1212.3359) studies worst survivor-submatrix conditioning. The analogous erasure objective is not a proof of the nonlinear range or branch-feasibility result here.
- [Calafiore, Geometry-Aware Set-Membership Multilateration](https://arxiv.org/abs/2603.14263) studies unknown-but-bounded ranges and geometry-driven anchor selection, including scatter-based surrogates and finite directional bounds. The present result concerns exact fitting of every box point, not the enclosing geometry of targets consistent with one observation.
- [Subperiodic trigonometric interpolation and quadrature](https://www.sciencedirect.com/science/article/pii/S0096300312004237) is relevant because the squared-range equations are affine-trigonometric in anchor angle. Its objective is interpolation and quadrature, not the finite reconstruction height and Euclidean errors above.

These comparisons establish a precise question, not academic priority. The scope proved here excludes arcs wider than a semicircle but shorter than a full circle, unequal error bounds, nonaxial targets, unknown side, fewer than three surviving anchors, and overspecified fits using all surviving measurements. The phrase “any three survive” means up to $N-3$ losses with exactly three retained, not one loss unless $N=4$.

**Registered practical comparison.** On a copy of a rig with calibrated 3D anchor positions, pick one attachment with at least four candidate points and export actually visible triples for a few poses. Compare equal gaps, the analytic placement when the calibrated model applies, and a discrete search on those recorded visibility masks. Record exact-fit failures, minimum reconstructed height squared, worst reconstructed error (local units, not screen px), and how often the assumptions fail. For noncircular sets or correlated errors use this model as a baseline, not as certification. No rig integration, renders, or asset changes were performed here.
