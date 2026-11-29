"""Euclid X.40 teaching certificates in exact rational coordinates."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _square(q):
    return isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator


@dataclass(frozen=True)
class Witness:
    kind: str
    radicand: F
    sum_square_offset: F
    difference_square_offset: F
    sum_quartic: tuple[F,F,F]
    difference_quartic: tuple[F,F,F]


def combine(d,e):
    """Represent normalized sum/difference squares as √e ± d."""
    if any(type(v) not in (int,F) for v in (d,e)):
        raise ValueError("expected exact rational coordinates")
    d,e=F(d),F(e)
    if not (d>0 and e>d*d):
        raise ValueError("expected d>0 and e>d²")
    if _square(e):
        raise ValueError("e must not be a rational square")
    kind="X.37" if _square(e*(e-d*d)) else "X.40"
    return Witness(kind,e,d,-d,(F(1),-2*d,d*d-e),(F(1),2*d,d*d-e))
