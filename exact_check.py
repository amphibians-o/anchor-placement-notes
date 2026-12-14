"""Independent rational oracle for range-box examples; no third-party modules."""
from fractions import Fraction as Q
from itertools import combinations, product

SQUARE = ((4,0),(0,4),(-4,0),(0,-4))
L = ((4,0),(Q(16,5),Q(12,5)),(-Q(16,5),Q(12,5)),(-4,0))
R = ((4,0),(Q(220,73),Q(192,73)),(-Q(220,73),Q(192,73)),(-4,0))

def corners(anchors, e):
    for a,b,c in combinations(anchors,3):
        ax, ay = map(Q,a)
        ux,uy = map(Q,(b[0]-ax,b[1]-ay))
        vx,vy = map(Q,(c[0]-ax,c[1]-ay))
        det=ux*vy-uy*vx
        assert det
        for signs in product((-1,1),repeat=3):
            d0,d1,d2=(e**2+10*e*s for s in signs)
            B,C=(d0-d1)/2,(d0-d2)/2
            x,y=(B*vy-C*uy)/det,(ux*C-vx*B)/det
            q=d0+2*(ax*x+ay*y)
            yield 9+q-x*x-y*y,q

def fits_at_most(wq,e2):
    w,q=wq
    assert w>=0
    lhs=q+18-e2
    return lhs<=0 or lhs**2<=36*w

def min_w(anchors,e):
    return min(w for w,_ in corners(anchors,e))

def uw(t,e):
    return 2*(5*e/4)**2*t**3/(t-1), 10*e*(1+t)

def closed_w(t,e):
    u,v=uw(t,e)
    return 9+e**2-u-v

def g_prime(t,e):
    return 2*(5*e/4)**2*(2*t+1-1/(t-1)**2)+10*e

def print_case(name,w):
    print(f"{name}: W_min={w} ({float(w):.9f})")

if __name__=="__main__":
    e0=Q(2,3)
    for e in (Q(0),e0-Q(1,10**12),e0,e0+Q(1,10**12)):
        w=min_w(SQUARE,e)
        assert w==9-10*e-Q(21,4)*e**2
        assert (w>0)==(e<e0) and (w==0)==(e==e0)
        print_case(f"square eps={e}",w)
    all_corners=list(corners(SQUARE,e0))
    e2=Q(106,9)
    assert all(fits_at_most(c,e2) for c in all_corners)
    assert any(w==0 and q+18==e2 for w,q in all_corners)
    print(f"square boundary exact E^2={e2}")

    e=Q(32,125)
    t0,t1=Q(5,4),Q(73,55)
    for label,t,anchors in (("left",t0,L),("right",t1,R)):
        w=min_w(anchors,e)
        assert w==closed_w(t,e)>0
        print_case(f"semicircle {label}",w)
    assert closed_w(Q(2),e)==-Q(3951,15625)<0   # equal gaps, analytic formula
    assert g_prime(t0,e)==0                    # exact maximizer of W
    assert g_prime(t1,e)>0
    assert 9*g_prime(t1,e)**2 > (10*e)**2*closed_w(t1,e)
    print(f"distinct error optimum certified: {t0} < t_E < {t1}")

    triangle=((4,0),(Q(-28,25),Q(96,25)),(Q(-28,25),Q(-96,25)))
    c3=list(corners(triangle,Q(1)))
    assert min(w for w,_ in c3)==0
    assert min(c3[i][0] for i in range(1,7))==Q(2295,4096)
    assert all(fits_at_most(c,Q(9)) for c in c3)
    assert any(w==0 and q+18==9 for w,q in c3)
    print("non-equilateral triangle: same-sign corner W=0 and E^2=9; mixed W>=2295/4096")
