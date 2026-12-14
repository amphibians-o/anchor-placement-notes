# Robust three-range reconstruction after arbitrary anchor loss on a circular arc

**Research draft v0.3.1 · 2026-12-14 · priority not established**

*English paper text, version 0.3.1, kept as written. The Japanese cover page is [`README.md`](README.md); the checks are described in [`RUN.md`](RUN.md). Not peer reviewed. No claim of priority.*

## Abstract

For exact three-range interpolation in a known half-space, we ask two distinct design questions: can every admissible finite error vector be interpolated, and how small can the worst Euclidean displacement be? The anchors lie on a circle, the nominal target is on its normal axis, and any three anchors may remain. "Robust" throughout means only this: every input in the error box has an exact reconstruction. It is not statistical robustness. On a full circle regular spacing optimizes both objectives. On an arc of span at most a semicircle, odd numbers of anchors still use equal gaps, while even numbers admit an exact alternating one-parameter reduction. For four anchors on a semicircle, with strictly positive error bound and strictly positive optimal margin, we prove that the two optimal configurations are distinct. A cyclic-neighbor reduction yields a linear-time check after sorting, and extends the design characterization to arbitrary arc widths for four or more anchors, separately for each objective. The reduction uses the whole anchor set; it does not apply when the surviving triple is prescribed. The results concern exact interpolation, not minimax estimation over all possible estimators.

## 1. Model and two objectives

Let $a_i\in\mathbb R^2$ be distinct anchors on a radius-$R>0$ circle centered at the origin. The true point is $(0,0,h)$, $h>0$, and $D=\sqrt{R^2+h^2}$. On any retained triple, the reported ranges are $D+e_i$, $|e_i|\le\epsilon<D$, independently. Require a point $(p,z)$ with $z\ge 0$ matching all three reported ranges exactly. The choice of sign is external information, not inferred from the ranges.

Write $W$ for the minimum reconstructed $z^2$ over all triples and box inputs, using the algebraic extension even when this height squared is negative. All inputs have an exact reconstruction iff $W\ge0$. On feasible designs let $E$ be the maximum Euclidean error relative to the true point. We compare maximizing $W$ at **fixed** $\epsilon$ with minimizing $E$. Maximizing the tolerable $\epsilon$ is a separate problem. At $W=0$ the closed half-space still allows interpolation, but there is no positive height margin.

**What "robust" means, and what it does not.** Every quantitative statement below is about the box $\prod_i[-\epsilon,\epsilon]$: a design is robust when every vertex of that box is interpolated exactly. Nothing here is a statement about noise statistics, and nothing here bounds the difference between a rendered frame and its reference. A screen-space pixel discrepancy is not a 3D ranging error: $E$ is measured in the range units of this model, and converting it into pixels would require a separate camera projection and a separate error model, which this note does not provide.

## 2. Exact triple reduction

Set $\delta_i=(D+e_i)^2-D^2$. These vary independently on $[\epsilon^2-2D\epsilon,\epsilon^2+2D\epsilon]$. Squared-range equations become $\delta_i=q-2a_i\cdot p$, where $q=\|p\|^2+z^2-h^2$. The three distinct points are noncollinear, so $p,q$ are affine in $\delta$. Thus $z^2=h^2+q-\|p\|^2$ is concave; its minimum is at a box vertex. On the feasible box the squared error $q+2h^2-2h\sqrt{z^2}$ is convex, so its maximum is at a box vertex too.

For mixed signs, let $a,b$ be the two cyclic gaps from the sign-isolated anchor to the neighboring anchors of that triple. Let $H=2R\sin(a/2)\sin(b/2)$ be its perpendicular altitude above the opposite chord. The linear equations give
- $\|p\|^2=(2D\epsilon/H)^2=:U$;
- $q=\epsilon^2\pm 2D\epsilon\cot(a/2)\cot(b/2)$, with either sign attainable. Indeed the interpolation weight of the isolated anchor at the origin is $(1-\cot(a/2)\cot(b/2))/2$. Same-sign vertices instead give $p=0$ and $q=\epsilon^2\pm2D\epsilon$.

Suppose the triple has ordered gaps $a,b>0$ between consecutive points within an arc of width at most $\pi$. The middle anchor gives the smallest altitude, since the other heights replace one factor by $\sin((a+b)/2)$. It also gives the largest absolute cotangent product: the other two replace one factor by $|\cot(\pi-(a+b)/2)|=\cot((a+b)/2)$. Its product is at least 1. Hence the middle isolated sign simultaneously attains the largest squared planar displacement $U$ and the widest deviation $V=2D\epsilon\cot(a/2)\cot(b/2)$ in $q$. In particular the same-sign cases are dominated. For fixed $q$ the squared error increases with $U$ on the feasible domain. At the enlarged $U$, the two extreme possible heights squared straddle $h^2+\epsilon^2-U\le h^2$ (since $U\ge\epsilon^2$); the lower endpoint has the larger square-root displacement from $h$, by concavity and monotonicity of square root. Thus exactly
$$W=h^2+\epsilon^2-U-V,\qquad E^2=U+(h-\sqrt W)^2.$$
Here $W$ is computed even if negative, but $E$ is only defined if $W\ge0$.

**Monotonicity in the two gaps.** For $0<a,b<\pi$ with $H=2R\sin\frac a2\sin\frac b2$,
$$\frac{\partial U}{\partial a}=-\frac{2U}{H}\cdot R\cos\frac a2\sin\frac b2<0,\qquad
\frac{\partial V}{\partial a}=-V\cdot\frac{1}{2\sin\frac a2\cos\frac a2}<0,$$
and symmetrically in $b$. On the feasible side, $W$ increases and $E^2$ decreases as either gap grows while $\sqrt W<h$:
$$\frac{\partial E^2}{\partial a}=\frac{\partial U}{\partial a}+\frac{\partial W}{\partial a}\Bigl(1-\frac{h}{\sqrt W}\Bigr)<0 .$$
These signs are used in Section 4 and Section 6 and are not reused where a partial derivative is undefined, namely at $W=0$.

## 3. Arcs of span $0<\Omega\le\pi$

We have $\epsilon>0$ below. On the feasible domain, both loss criteria worsen if either $U$ or $V$ increases. Increasing either angular gap at fixed other gap strictly reduces them. Thus we can use the full allowed span. A nonconsecutive triple has two gaps each dominating two consecutive gaps: take the gap immediately on either side of its middle anchor. As the adjacent triples also occur among retained triples, the worst over all triples equals the worst over adjacent gap pairs.

**Odd $N=2k+1$.** The $2k$ gaps can be grouped into the disjoint neighboring pairs $(g_1,g_2),(g_3,g_4),\dots$. One has sum at most $\Omega/k$. At fixed sum $s\le\pi$, both $U$ and $V$ are minimized by equal angles: put $d=\cos((a-b)/2)-\cos(s/2)$, then $U$ is proportional to $1/d^2$, and $V=2D\epsilon(1+2\cos(s/2)/d)$. The optimum for this pair is bounded below in loss by $a=b=\Omega/(2k)$, which equal spacing attains for every pair. This proves simultaneous optimality (for $E$ when feasible).

**Even $N=2k+2$.** There are $2k+1$ gaps. For each adjacent gap pair label its odd-indexed gap $u$ and its even-indexed gap $v$. Give pair $(g_{2j-1},g_{2j})$ weight $(k-j+1)/(k(k+1))$ and pair $(g_{2j},g_{2j+1})$ weight $j/(k(k+1))$, for $j=1,\dots,k$. They sum to one, and the weighted average of $(k+1)u+kv$ is precisely the sum of all gaps. Therefore some pair satisfies $(k+1)u+kv\le\Omega$. This pair cannot outperform the optimum of its single-pair problem with equality, since increasing a gap to use the remaining budget improves the pair. Conversely, alternating $(u,v,u,\dots,v,u)$ realizes any equality pair as every adjacent constraint. This is an exact one-dimensional reduction for each objective, separately. It requires no joint convexity in the two gaps.

**Fixed-sum spread.** Two facts are used repeatedly. At fixed $s=a+b$, both loss terms are monotone in the spread $|a-b|$: $\sin\frac a2\sin\frac b2$ is maximized and $\cot\frac a2\cot\frac b2$ minimized at $a=b$, so $U$ and $V$ are smallest at equality and grow as the pair spreads. Consequently, replacing a pair by a less spread pair of the same sum, or enlarging either entry at fixed sum, never increases $U$ or $V$.

## 4. Sharp separation: four anchors on a semicircle

**Lemma 4.1 (the smaller outer gap carries the worst pair).** Let the four cyclic gaps be $(x,s,y,\pi)$ with $x+s+y=\pi$, and let $0<a,b<\pi$ in the two-gap formulas of Section 2. All four points lie in a semicircle, so the adverse corner of each triple is at its middle anchor (Section 2). The four triples give the four gap pairs
$$(x,s),\qquad (s,y),\qquad (x+s,y),\qquad (x,s+y).$$
By the monotonicity signs of Section 2, the loss decreases as either gap grows, so $(x,s)\preceq(x+s,y)$ and $(x,s)\preceq(x,s+y)$ in both criteria. The worst pair is therefore one of $(x,s)$, $(s,y)$, and comparing the two gives
$$\text{worst pair}=(\min(x,y),\,s).$$

**Corollary 4.2 (equal outer gaps).** Fix $s$. By Lemma 4.1 both criteria depend on the design only through $\min(x,y)$, which is largest when $x=y=(\pi-s)/2$. Hence for each objective separately the best four-anchor design on a semicircle has equal outer gaps. No joint optimality of the two objectives is asserted.

**Proposition 4.3 (strict separation).** Write $x$ for the common outer gap, $t=\sec x>1$, $K=(D\epsilon/R)^2$, $A=2D\epsilon$:
$$P(t)=\frac{2t^3}{t-1},\qquad U=KP(t),\qquad V=A(1+t),\qquad W=h^2+\epsilon^2-U-V .$$
Then
$$P'(t)=\frac{2t^2(2t-3)}{(t-1)^2},\qquad P''(t)=4+\frac{4}{(t-1)^3}>0,$$
$$W'(t)=-KP'(t)-A,\qquad
(E^2)'(t)=KP'(t)+\frac{h-\sqrt{W(t)}}{\sqrt{W(t)}}\bigl(KP'(t)+A\bigr)\quad (W(t)>0).$$
(i) $W'(t)\to+\infty$ as $t\downarrow1$, and $W'(3/2)=-A<0$. Since $W''=-KP''<0$, $W'$ is strictly decreasing and $W$ has exactly one maximizer $t_H\in(1,3/2)$, characterised by $KP'(t_H)=-A$.
(ii) Assume $\epsilon>0$ and $W(t_H)>0$. Then $(E^2)'(t_H)=-A<0$, and at $t=3/2$, where $P'=0$ and $W'=-A<0$,
$$(E^2)'\bigl(3/2\bigr)=\frac{h-\sqrt{W(3/2)}}{\sqrt{W(3/2)}}\,A>0$$
provided $W(3/2)<h^2$, which holds whenever $U+V>\epsilon^2$. On the feasible interval $E^2$ is strictly convex, since $U$ is strictly convex and $W$ is concave with $w\mapsto(h-\sqrt w)^2$ convex and decreasing on $[0,h^2]$. Hence $E$ has exactly one minimizer and
$$1<t_H<t_E<\tfrac32 .$$
(iii) Both hypotheses are used. If $\epsilon=0$ then $K=A=0$, $W\equiv h^2$ and the separation disappears. If $\max W=0$ the feasible set may be a single parameter value: the derivative formulas above, which divide by $\sqrt W$, then say nothing, and no strict separation is claimed. If the right feasibility endpoint is reached before $t=3/2$, $(E^2)'\to+\infty$ from the left there, since $W'<0$ at that endpoint, and the same conclusion holds with $t_E$ at that endpoint.
(iv) The efficient trade-off among all designs (up to placement and reflection on the semicircle) is $[t_H,t_E]$: on this interval the margin strictly decreases while the error strictly decreases, and by Lemma 4.1 and Corollary 4.2 every design outside is weakly dominated by an endpoint.

### Regression test (not a proof)

$R=4$, $h=3$, $\epsilon=0.025$. Angles in degrees, lengths in model units. Hypotheses of Proposition 4.3 hold: $\epsilon>0$ and $W(t_H)=8.450042>0$.

| objective / baseline | outer gap $x$ | min height squared $W$ | worst position error $E$ |
|---|---:|---:|---:|
| equal gaps | 60.000000 | 8.235000 | 0.180586 |
| maximize $W$ | 23.117879 | 8.450042 | 0.193452 |
| minimize $E$ | 42.316203 | 8.398822 | 0.155237 |

The error optimum reduces $E$ by about 14.04% versus equal spacing in this model. The finite benchmark is not a proof; the proof is above. The checker compares the formula on 9,876 synthetic, generally nonsymmetric four-anchor layouts against direct solution for every retained triple and its eight error vertices, including infeasible cases. It uses floating point, not interval certification. The last two printed digits of the minimiser
can differ across compilers (observed 42.316203463 versus 42.316203465 degrees) while $W$ and $E$
agree to the printed precision. Run `g++ -std=c++17 -O2 check.cpp -o check && ./check`.

## 5. Full circle contrast

With $N\ge4$, set $u=\pi/N$. In a regular $N$-gon, any gap of any triple is between $2u$ and $2\pi-2u$. Thus every mixed sign has $\|p\|\le D\epsilon/(R\sin^2 u)$ and $|q-\epsilon^2|\le2D\epsilon\cot^2u$. The same-sign vertices also fit these bounds. A consecutive triple with middle anchor range high and neighboring ranges low realizes both adverse bounds. Conversely, among the cyclic consecutive pairs of gaps of any $N$-point placement, there is one whose sum is at most $4\pi/N\le\pi$. Its sine product is at most $\sin^2u$ and its cotangent product is at least $\cot^2u$, by the fixed-sum identities above. Its middle-high vertex gives no greater $W$ and no smaller $E$ than the regular case, if feasible. The full-circle optimum is simultaneous; if the regular polygon is infeasible then every design is infeasible.

## 6. Cyclic neighbors and all arc widths ($N\ge4$)

Throughout, $L=2\pi-\Omega$ is the closing gap of a configuration that fits the allowed arc: a configuration fits an arc of width $\Omega$ iff some cyclic gap is at least $L$.

**Lemma 6.1 (reduction to the smallest adjacent pair, and its limitation).** Let all cyclic gaps sum to $2\pi$. Define $U,V$ as in Section 2 for a mixed-sign corner, taking the absolute value of the cotangent product in $V$. For a triple with ordered cyclic gaps $a\le b\le c$, the common vertex of $a,b$ attains the largest $U$ and $V$ simultaneously: if $c\le\pi$ this follows from monotonicity of sine and cotangent of the half-gap; if $c>\pi$ the effective minor gap $2\pi-c=a+b$ is at least $b$ and below $\pi$, giving the same comparison. Now replace $a,b$ at that vertex by the immediate clockwise and counterclockwise gaps of the full anchor set. They are individually no larger, both below $\pi$, and the resulting triple is valid, so by the monotonicity signs the replacement does not decrease either metric. For $N\ge4$ some adjacent pair has sum at most $4\pi/N\le\pi$, and it dominates the same-sign corners, since its cotangent product is at least one and its planar displacement is at least $\epsilon^2$ in squared units. The low-$q$ sign is the adverse one by Section 2. We obtain a linear check in $N$ once the anchor angles are sorted, compared with enumerating all triples.

**This replacement consumes neighbours on both sides.** It is available only because the full anchor set is present: for a prescribed triple with no further anchors there is no neighbour to substitute. Section 7.1 is therefore proved separately, and no statement here covers an arbitrary input list of permitted triples.

**Lemma 6.2 (cut at a largest cyclic gap $s$).** For $N\ge4$ the two mixed corners using the cut gap are dominated by internal pairs: keep the first internal gap at that end and substitute the next internal gap for the cut. If $s\le\pi$ the substituted gap is no larger; if $s>\pi$ the substituted gap is at most the sum of all internal gaps $2\pi-s$, which is the effective minor cut gap. All remaining gaps are below $\pi$.

**Regular-polygon regime.** If $L\le 2\pi/N$, the regular polygon fits and Section 5 proves simultaneous optimality. Suppose instead that $L>2\pi/N$; in particular the largest gap satisfies $s\ge L$.

**Lemma 6.3 (odd $N=2k+1\ge5$).** After cutting at $s$, use the disjoint adjacent pairs of Section 3. Some pair sums to at most
$$\frac{2(2\pi-s)}{N-1}\le\frac{4\pi}{N}<\pi,$$
where the inequality is $N(2\pi-s)\le2\pi(N-1)\iff s\ge 2\pi/N$, which holds because $s\ge L>2\pi/N$. Balancing that pair at fixed sum and then increasing each gap to
$$g=\frac{\Omega}{N-1}\le L\iff \Omega\le 2\pi\frac{N-1}{N},$$
which is the same condition $L\ge 2\pi/N$, cannot worsen either criterion (Section 3). The configuration with every internal gap equal to $g$ attains that bound, and $g\le L$ guarantees no adverse wrap pair by Lemma 6.2.

**Lemma 6.4 (even $N=2m\ge4$, case $b\le L$).** Use the weighting of Section 3 with its index $k=m-1$. Some ordered internal pair $(a,b)$, $a\le b$, has weighted length
$$m a+(m-1)b\le 2\pi-s .$$
In this case $b\le L$. Padding the pair to equality is possible because the capacity with $u=v=\min(L,\pi)$ is enough:
$$(2m-1)\min(L,\pi)\ \ge\ (2m-1)L\ \ge\ \Omega\iff \Omega\le 2\pi\frac{2m-1}{2m}=2\pi-\frac{\pi}{m},$$
which is again $L\ge\pi/m=2\pi/N$; when $L>\pi$ the left side is at least $(2m-1)\pi\ge\Omega$ trivially. So there are $u\le v\le\min(L,\pi)$ with $m u+(m-1)v=\Omega$, and by Section 3 the padding only improves both metrics.

**Lemma 6.5 (even $N=2m\ge4$, case $b>L$).** With $b\le s$ and the weighted bound above,
$$m(a+b)=m a+(m-1)b+b\le (2\pi-s)+b\le 2\pi,$$
so $a+b\le T:=2\pi/m\le\pi$, and since $b>L$ and $L>\pi/m=T/2$ we also get $T>L$ and $T\le 2L$. Replace $(a,b)$ by
$$\bigl(a+b-L,\ L\bigr):$$
same sum, smaller spread, hence no worse (Section 3); then enlarge the first entry to $T-L$, which is allowed because $0\le T-L\le L$. The resulting pair satisfies
$$u=T-L\le v=L,\qquad m(T-L)+(m-1)L=mT-L=2\pi-L=\Omega .$$

**Proposition 6.6 (characterisation for each objective).** Conversely, any $u,v$ with $0<u\le v\le L$, $mu+(m-1)v=\Omega$ defines an alternating layout with closing gap $L$; every internal pair is $(u,v)$ up to permutation, and every pair involving the closing gap contains an entry at least as large as an internal one, so by monotonicity the wrap pairs do not worsen the design. The best layout for each objective is therefore found by a constrained scalar optimization on
$$\max(0,2\pi/m-L)\le u\le\frac{\Omega}{2m-1},\qquad u>0 .$$
The same-sign corners are evaluated separately (Section 7.1). This theorem does not imply that both objectives have different optima beyond a semicircle, nor that they share one.

**Regression tests (not proofs).** `check_arc.cpp` compares the sorted-neighbour rule against direct triple/eight-corner enumeration across 5,986 layouts, including 3,072 genuinely wider than a semicircle and 567 three-anchor tests, and compares both objectives before and after the proved replacement on 11,972 paired instances. `check_even.py` tests the scalar criterion of Section 7.2 for $N=6$ against a direct scan that solves all 20 triples and all eight corners for every candidate gap. At $R=4$, $h=3$, $\epsilon=0.025$: for an arc of $282^\circ$ the height optimum sits at the left endpoint and the error optimum is interior, at $u=45.51^\circ$; for $288^\circ$ both sit at the left endpoint. Over 29 widths from $242^\circ$ to $298^\circ$ the criterion and the direct scan agree. The scans illustrate the scalar theorem; they do not certify the optimized angles, and they do not test every even-$N$ optimizer. These are geometry tests, not rig performance measurements.

## 7. Three anchors, same-sign corners, and the boundary versus interior optimum

### 7.1 Same-sign corners: a separate argument

At a same-sign corner all three reported ranges coincide, so $p=0$ and $z^2=h^2+\epsilon^2\pm2D\epsilon=(D\pm\epsilon)^2-R^2$. Put
$$f(r)=\sqrt{r^2-R^2},\quad r\ge R,\qquad f''(r)=-\frac{R^2}{f(r)^3}<0 .$$
So $f$ is strictly concave, and the two same-sign corners give $z=f(D-\epsilon)$ and $z=f(D+\epsilon)$ whenever these are real. Two consequences are used below, and neither uses the mixed-sign machinery of Section 2, where $p\neq0$:
- the margin at this corner is $W=h^2+\epsilon^2-2D\epsilon=(D-\epsilon)^2-R^2$, so it is feasible iff $D-\epsilon\ge R$; at this corner $U=0$ and the mixed-sign formula is not applicable;
- by concavity at the midpoint, $f(D-\epsilon)+f(D+\epsilon)\le 2f(D)=2h$, so the low corner is at most as high as the truth by the amount that the high corner exceeds it: $h-f(D-\epsilon)\ge f(D+\epsilon)-h$.

**Proposition 7.1 (three anchors).** With three anchors allowed in an arc of width $\Omega\in(0,2\pi]$, the equal internal gaps $\min(\Omega/2,2\pi/3)$ simultaneously maximize $W$ and minimize $E$ when the design is feasible. Uniqueness is not claimed.

*Proof.* Cut at a largest gap, so the internal gaps $a,b<\pi$ have sum $s\le\min(\Omega,4\pi/3)$. Their common vertex realizes the worst mixed corner as in Lemma 6.1. Set $K=(D\epsilon/R)^2$, $A=2D\epsilon$, $c=\cos(s/2)$, $y=1/(\cos((a-b)/2)-c)$. At the adverse mixed corner $U=4Ky^2$ and $V=A(1+2cy)\ge0$. The same-sign low corner contributes $U=0$, $V=A$ and must be evaluated even when $V<A$ at the mixed corner; §7.1 above handles it, including the case where the mixed term is infeasible. Among the two signs at each type, the lower $q$ is adverse by Section 2. For fixed $s$ define $G(y)=4Ky^2+A(1+2cy)$; the loss in minimum height is $\max(G(0),G(y))$, subtracted from $h^2+\epsilon^2$. Both $G$ and
$$F(y)=2h^2+\epsilon^2-A(1+2cy)-2h\sqrt{h^2+\epsilon^2-G(y)}$$
are convex on the domain of the latter.

Now the comparison in $y$ uses no derivative. Let $0\le y_1\le y_2$ in that domain and $\lambda=y_1/y_2\in[0,1]$. Convexity gives
$$f(y_1)=f\bigl((1-\lambda)\cdot0+\lambda y_2\bigr)\le(1-\lambda)f(0)+\lambda f(y_2)\le\max\bigl(f(0),f(y_2)\bigr),$$
for $f=G$ and $f=F$ alike. Hence $\max(f(0),f(y_1))\le\max(f(0),f(y_2))$: the worst of the two corners is nondecreasing in $y$, so equalizing $a,b$ at fixed $s$ cannot worsen either criterion. In the equal-gap configuration $U$ is proportional to $\csc^4(s/4)$ and $V$ to $\cot^2(s/4)$, both decreasing up to $s=4\pi/3$, while the same-sign corner does not depend on $a,b$. This proves the proposition, including the feasible boundary with zero height and the trivial $\epsilon=0$ case. $\square$

For $R=4,h=3,\epsilon=1$ on a regular triangle, the worst height squared is zero from the same-sign corner while the worst mixed height squared is $35/9$. A verifier that ignores the same-sign corner falsely reports a strictly positive margin here. An exact rational non-equilateral fixture in the checker has the same optimal $W=0$, $E^2=9$, so even in the positive-tolerance regime uniqueness need not hold.

**Scope of the N=3 case.** When the candidate set is exactly three anchors, no neighbour exists to substitute, so Lemma 6.1 does not apply and the same-sign corner is one of the two corner types that remain. Neither the semicircle corollary nor the cyclic reduction may be imported into this case.

### 7.2 Even $N$: derivative tests on the reduced interval

For $N=2m\ge4$, let $\alpha=m/(m-1)$, $v=(\Omega-mu)/(m-1)$, $P=\csc^2(u/2)\csc^2(v/2)$, $C=\cot(u/2)\cot(v/2)$. On the reduced interval $u\le v$ and $u+v\le\pi$. Thus $U=KP$ and $V=AC$. Define
$$B=P'/P=-\cot(u/2)+\alpha\cot(v/2),\qquad N_0=C'/P=(\alpha\sin u-\sin v)/4.$$
Here $B'>0$ and $N_0'=\alpha(\cos u+\cos v)/4\ge0$. With $G=U+V$ the sign of $G'$ is the sign of the strictly increasing $KB+AN_0$ for positive $\epsilon$. The height optimum is therefore the left endpoint (if its derivative sign permits) or the unique zero, except when the interval collapses. At the equal-gap right endpoint the sign is positive. At $B=0$, $\tan(v/2)=\alpha\tan(u/2)$ gives $N_0>0$; the same implication holds if $B>0$. Thus to the left of a height optimum where $G'<0$ we must have $B<0$.

For positive $W$, the sign of the derivative of $F=E^2$ is the sign of
$$KB+A(1-\sqrt{W}/h)N_0,$$
which multiplies $(E^2)'$ by the positive factor $\sqrt W/(Ph)$. It is negative there: if $N_0\le0$ both terms are nonpositive and $KB<0$; if $N_0>0$ this is less than $G'/P$. At an interior height optimum, $B<0$, $N_0>0$, and $F'=-A C'<0$ when $W>0$. To its right $W$ is decreasing and $N_0>0$, so the displayed expression strictly increases. The same increasing-sign test applies from the left endpoint if that endpoint maximizes $W$: it has $G'\ge0$, which entails $N_0>0$.

**Where $W=0$.** The derivative in the display divides by $\sqrt W$, so it is used only where $W>0$. At a right feasibility boundary with $W=0$ and $G'>0$ the normalized expression tends to $G'/P>0$; at the equal-gap bound it is positive if that bound is feasible. If the maximum feasible margin is zero, only the unique height optimum is feasible, ignoring trivial zero-error or degenerate-interval cases. No derivative statement is made on the set where $W=0$.

So the feasible error optimum is the left endpoint or a unique root, and if the left endpoint is the height optimum with $W>0$ the two designs coincide exactly when the displayed expression is nonnegative there. This is a per-width criterion, not a proof about how many switches occur as the allowed arc width varies.

### 7.3 Exact regression cases

The Python standard-library oracle in exact_check.py directly solves all 32 rational box corners for a square and for each of two distinct four-anchor semicircle layouts. At square error tolerance $2/3$ the worst height squared is zero and $E^2=106/9$; a perturbation of either sign by $10^{-12}$ gives the corresponding strict feasibility or infeasibility, without rounding. For semicircle tolerance $\epsilon=32/125$, the analytic equal-gap solution cannot fit the entire box, with $W=-3951/15625$. The unequal configuration $t=5/4$ has $W=26649/15625$. Differentiation and exact rational comparison give $5/4<t_E<73/55$, with both bracket endpoints checked by the independent corner oracle. The oracle computes geometry with rational numbers, not the C++ floating-point formula; on the square boundary it verifies the worst error by exact comparison after squaring only a nonnegative expression. The denser C++ comparisons are complementary, not exact certificates.

## 8. Prior work, limits, and the next experiment

- [Ko et al. (2025), Optimal Ground-Based Anchor Placements for Least-Squares Multilateration](https://doi.org/10.1049/ell2.70344) optimises anchor placement for 3D multilateration **under a least-squares cost**: they assume equidistant target-anchor ranges, derive a cost function from the error variance of the least-squares solution, propose placements for boundary-constraint scenarios, and validate by simulation over target locations. The equidistance assumption is the same nominal geometry used here, so the geometric families overlap. The objectives do not: error variance of a least-squares estimator is a second-order quantity, while $W$ and $E$ here are exact interpolability of every box input and the worst displacement over survivor patterns, with no estimator and no averaging over target locations. Nothing below asserts that the optimal placements coincide for any particular $N$; the two criteria answer different questions and would have to be compared numerically case by case.
- [Achanta, Xu and Dasgupta, Matrix Design for Optimal Sensing](https://arxiv.org/abs/1212.3359) studies worst survivor-submatrix conditioning. The analogous erasure objective is not a proof of the nonlinear range or branch-feasibility result here.
- [Calafiore, Geometry-Aware Set-Membership Multilateration](https://arxiv.org/abs/2603.14263) studies unknown-but-bounded ranges and geometry-driven anchor selection, including scatter-based surrogates and finite directional bounds. The present result concerns exact fitting of every box point, not the enclosing geometry of targets consistent with one observation.
- [Subperiodic trigonometric interpolation and quadrature](https://www.sciencedirect.com/science/article/pii/S0096300312004237) is relevant because the squared-range equations are affine-trigonometric in anchor angle. Its objective is interpolation and quadrature, not the finite reconstruction height and Euclidean errors above.

These comparisons establish a precise question, not academic priority. The scope proved here excludes unequal error bounds, nonaxial targets, unknown side, fewer than three surviving anchors, prescribed survivor sets with no neighbours, and overspecified fits using all surviving measurements. The phrase "any three survive" means up to $N-3$ losses with exactly three retained, not one loss unless $N=4$.

**Registered practical comparison.** On a copy of a rig with calibrated 3D anchor positions, pick one attachment with at least four candidate points and export actually visible triples for a few poses. Compare equal gaps, the analytic placement when the calibrated model applies, and a discrete search on those recorded visibility masks. Record exact-fit failures, minimum reconstructed height squared, worst reconstructed error (model range units, not screen px), and how often the assumptions fail. For noncircular sets or correlated errors use this model as a baseline, not as certification. No rig integration, renders, or asset changes were performed here, and no measured improvement is claimed.
