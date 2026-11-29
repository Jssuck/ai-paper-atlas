"""Euclid X.46: exact reconstruction certificate, no numerical square roots."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _square(q):
    return isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator


@dataclass(frozen=True)
class Witness:
    kind: str
    square_sum_squared: F
    squared_parts_offset_radicand: F
    product_of_squared_parts: F
    sum_quartic: tuple[F,F,F]
    difference_quartic: tuple[F,F,F]


def recover(d,e):
    """T²=D+√E, squared components (√E ± √(E−D²))/2."""
    if any(type(v) not in (int,F) for v in (d,e)):
        raise ValueError("expected exact rational coordinates")
    d,e=F(d),F(e)
    if not (d>0 and e>d*d):
        raise ValueError("expected D>0 and E>D²")
    if _square(e):
        raise ValueError("E must not be a rational square")
    delta=e-d*d
    kind="X.37" if _square(e*delta) else "X.40/X.46"
    return Witness(kind,e,delta,d*d/4,(F(1),-2*d,-delta),(F(1),2*d,-delta))
