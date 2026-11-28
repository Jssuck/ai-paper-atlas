"""Exact radical certificate for Euclid X.35."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def square(q):
    return isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator


@dataclass(frozen=True)
class Witness:
    center_squared: F
    offset_squared: F
    sum_squared: F
    rectangle_squared: F


def construct(s,t):
    """Parts' squared coordinates are √center_squared ± √offset_squared."""
    if any(type(x) not in (int,F) for x in (s,t)):
        raise ValueError("expected exact rational coordinates")
    s,t=F(s),F(t)
    if not 0<t<s:
        raise ValueError("expected 0 < t < s")
    k=t/s
    for q,label in ((s,"s"),(t,"t"),(k,"k"),(1-k,"1−k")):
        if square(q):
            raise ValueError(f"{label} must not be a rational square")
    return Witness(s/4,(s-t)/4,s,t/4)
