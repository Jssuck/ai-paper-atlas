"""Exact second-apotome construction and canonical integer labels for X.86."""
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
    annex: F
    whole_squared: F
    gap_squared: F
    canonical_labels: tuple

    def polynomial(self):
        """Monic quadratic coefficients for the positive root z=√whole_squared−annex."""
        return F(1),2*self.annex,-self.gap_squared

    def evaluate(self,a,b):
        """Evaluate on a+b√whole_squared using exact coefficient arithmetic."""
        a,b=exact(a),exact(b)
        _,c,d=self.polynomial()
        return a*a+b*b*self.whole_squared+c*a+d,2*a*b+c*b


def construct(b,p,q):
    b=exact(b)
    if type(p) is not int or type(q) is not int:
        raise TypeError("expected integer labels p,q")
    if not (b>0 and 0<q<p):
        raise ValueError("require b > 0 and 0 < q < p")
    d=p*p-q*q
    if isqrt(d)**2==d:
        raise ValueError("label squares must have nonsquare difference")
    t=F(q,p)
    L2=b*b/(1-t*t)
    return Witness(b,L2,L2*t*t,(t.denominator,t.numerator))


def from_polynomial(c,e):
    """Recover the annex and reduced labels for the positive root of z²+cz+e."""
    c,e=exact(c),exact(e)
    if not (c>0 and e<0):
        raise ValueError("require positive linear and negative constant coefficients")
    b=c/2
    H2=-e
    L2=b*b+H2
    if root(L2) is not None:
        raise ValueError("the whole length must be incommensurable with the base")
    t=root(H2/L2)
    if t is None:
        raise ValueError("the normalized square gap must be a rational square")
    return construct(b,t.denominator,t.numerator)
