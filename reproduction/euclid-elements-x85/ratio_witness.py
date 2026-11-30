"""Exact first-apotome construction and canonical integer labels for X.85."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def root(q):
    n,d=isqrt(q.numerator),isqrt(q.denominator)
    return F(n,d) if n*n==q.numerator and d*d==q.denominator else None


@dataclass(frozen=True)
class Witness:
    whole: F
    removed_squared: F
    gap_squared: F
    canonical_labels: tuple

    def polynomial(self):
        """Monic quadratic coefficients for smaller root z=L−√removed_squared."""
        return F(1),-2*self.whole,self.gap_squared

    def evaluate(self,a,b):
        """Evaluate on a+b√removed_squared using exact coefficient arithmetic."""
        a,b=exact(a),exact(b)
        _,c,d=self.polynomial()
        return a*a+b*b*self.removed_squared+c*a+d,2*a*b+c*b


def construct(L,p,q):
    L=exact(L)
    if type(p) is not int or type(q) is not int:
        raise TypeError("expected integer labels p,q")
    if not (L>0 and 0<q<p):
        raise ValueError("require L > 0 and 0 < q < p")
    d=p*p-q*q
    if isqrt(d)**2==d:
        raise ValueError("label squares must have nonsquare difference")
    t=F(q,p)
    return Witness(L,L*L*(1-t*t),L*L*t*t,(t.denominator,t.numerator))


def from_polynomial(b,c):
    """Recover L and reduced labels from z²+bz+c, using the smaller root."""
    b,c=exact(b),exact(c)
    L=-b/2
    if not (L>0 and 0<c<L*L):
        raise ValueError("require positive L and 0 < c < L²")
    H=root(c)
    if H is None:
        raise ValueError("the gap must be a rational square")
    t=H/L
    return construct(L,t.denominator,t.numerator)
