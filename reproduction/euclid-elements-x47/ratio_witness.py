"""Exact decomposition of X.47 fourth-power data."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _root(q):
    m, n = isqrt(q.numerator), isqrt(q.denominator)
    return F(m,n) if (m*m,n*n)==(q.numerator,q.denominator) else None


@dataclass(frozen=True)
class Witness:
    kind: str
    area_squares: tuple[F,F]
    fourth_center: F
    fourth_radicand: F
    octic: tuple[F,F,F]


def recover(a,p):
    """Read T⁴=A+2√P; also encode U⁴=A−2√P."""
    if any(type(x) not in (int,F) for x in (a,p)):
        raise ValueError("expected exact rational coordinates")
    a,p=F(a),F(p)
    if not (a>0 and p>0 and a*a>4*p):
        raise ValueError("expected A>0, P>0 and A²>4P")
    g=_root(a*a-4*p)
    if g is None:
        raise ValueError("A²−4P must be a rational square")
    e,f=(a+g)/2,(a-g)/2
    if any(_root(q) is not None for q in (e,f,p)):
        raise ValueError("E, F and EF must be rational nonsquares")
    kind="X.38" if _root(e*(e-f)) is not None else "X.41/X.47"
    return Witness(kind,(e,f),a,4*p,(F(1),-2*a,a*a-4*p))
