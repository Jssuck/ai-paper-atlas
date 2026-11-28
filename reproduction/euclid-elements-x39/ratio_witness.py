"""Euclid X.39: classify squared-area data with exact rational arithmetic."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _square(q):
    return (isqrt(q.numerator)**2,isqrt(q.denominator)**2)==(q.numerator,q.denominator)


@dataclass(frozen=True)
class Witness:
    kind: str
    t_squared_center: F
    t_squared_radicand: F
    component_center: F
    component_radicand: F
    quartic_coefficients: tuple[F,F,F]


def combine(s,d):
    """T²=s+√d, with squared parts (s±√(s²−d))/2."""
    if any(type(x) not in (int,F) for x in (s,d)):
        raise ValueError("expected exact rational coordinates")
    s,d=F(s),F(d)
    if not (s>0 and 0<d<s*s):
        raise ValueError("require s>0 and 0<d<s²")
    if _square(d):
        raise ValueError("d must not be a rational square")
    delta=s*s-d
    return Witness("X.36" if _square(delta) else "X.39",s,d,s/2,delta,
                   (F(1),-2*s,delta))
