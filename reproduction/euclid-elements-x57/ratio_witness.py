"""Exact algebraic witness for the side of a fourth-binomial area."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def is_square(q):
    return isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator


@dataclass(frozen=True)
class Witness:
    center: F
    offset_squared: F
    square_sum: F
    rectangle_squared: F
    total_square_rational_part: F
    total_square_radical_radicand: F


def construct(a, E):
    """For a=AE/AB and E=(ED/AB)^2, component squares are center ± √offset_squared."""
    if type(a) not in (int, F) or type(E) not in (int, F):
        raise TypeError("expected integers or Fractions")
    a, E = F(a), F(E)
    gap = a*a-E
    if not 0 < E < a*a:
        raise ValueError("require positive a and 0 < E < a²")
    if a <= 0:
        raise ValueError("require positive a and 0 < E < a²")
    if is_square(E):
        raise ValueError("smaller term must be incommensurable with AB")
    if is_square(gap):
        raise ValueError("square excess side must be incommensurable with AE")
    return Witness(a/2, gap/4, a, E/4, a, E)
