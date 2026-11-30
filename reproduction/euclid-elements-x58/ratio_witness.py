"""Exact teaching certificate for the side of a fifth-binomial area."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def is_square(q):
    return isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator


@dataclass(frozen=True)
class Witness:
    sum_squared: F
    difference_squared: F
    rectangle: F
    ratio_rational_part: F
    ratio_radical_radicand: F

    # Component squares are (sqrt(sum_squared) ± sqrt(difference_squared))/2.
    # 'ratio' is the larger component square divided by the smaller one.


def construct(D,b):
    """Normalize by AB: D=(AE/AB)^2, b=ED/AB. No floating point."""
    if type(D) not in (int,F) or type(b) not in (int,F):
        raise TypeError("expected integers or Fractions")
    D,b=F(D),F(b)
    if b <= 0 or D <= b*b:
        raise ValueError("require b > 0 and D > b²")
    delta=D-b*b
    if is_square(D):
        raise ValueError("larger term must be incommensurable with AB")
    if is_square(delta/D):
        raise ValueError("square excess side must be incommensurable with AE")
    return Witness(D,delta,b/2,(D+delta)/(b*b),4*D*delta/(b**4))
