"""Exact teaching certificate for the side of a sixth-binomial area."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def is_square(q):
    return isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator


@dataclass(frozen=True)
class Witness:
    sum_squared: F
    difference_squared: F
    rectangle_squared: F
    ratio_rational_part: F
    ratio_radical_radicand: F

    # Component squares are (sqrt(sum_squared) ± sqrt(difference_squared))/2.
    # 'ratio' is the larger component square divided by the smaller one.


def construct(D,E):
    """Normalize by AB: D=(AE/AB)^2, E=(ED/AB)^2. No floating point."""
    if type(D) not in (int,F) or type(E) not in (int,F):
        raise TypeError("expected integers or Fractions")
    D,E=F(D),F(E)
    if not 0 < E < D:
        raise ValueError("require 0 < E < D")
    delta=D-E
    if is_square(D) or is_square(E):
        raise ValueError("both input lengths must be incommensurable with AB")
    if is_square(E/D):
        raise ValueError("input lengths must be commensurable in square only")
    if is_square(delta/D):
        raise ValueError("square excess side must be incommensurable with AE")
    return Witness(D,delta,E/4,(D+delta)/E,4*D*delta/(E**2))
