"""X.43: reverse the exact area certificate for a first bimedial line."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _exact(*values):
    if any(type(x) not in (int,F) for x in values):
        raise ValueError("expected exact rational coordinates")
    return tuple(map(F,values))


def _root(q):
    m,n=isqrt(q.numerator),isqrt(q.denominator)
    return F(m,n) if (m*m,n*n)==(q.numerator,q.denominator) else None


@dataclass(frozen=True)
class Witness:
    rectangle: F
    smaller_over_larger_squared: F
    component_fourths: tuple[F,F]


def forward(r,k):
    """Given R=xy/u² and k=(y/x)² for x>y, encode D,E."""
    r,k=_exact(r,k)
    if not (r>0 and 0<k<1) or _root(k) is not None:
        raise ValueError("require R>0 and nonsquare k in (0,1)")
    return 2*r,r*r*(1+k)**2/k


def inverse(d,e):
    """Decode T²=D+√E; return components from smaller to larger."""
    d,e=_exact(d,e)
    if not (d>0 and e>d*d) or _root(e) is not None:
        raise ValueError("require D>0 and nonsquare E>D²")
    j=_root(e*(e-d*d))
    if j is None:
        raise ValueError("E(E−D²) must be a rational square")
    x=(2*e-d*d)/4
    return Witness(d/2,(e-j)/(e+j),(x-j/2,x+j/2))
