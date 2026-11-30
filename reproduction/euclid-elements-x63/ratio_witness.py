"""The square on a major, applied to a unit-length base (X.63)."""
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


def recover(a, E):
    """For a=AE/AB and E=(ED/AB)^2, component squares are center ± √offset_squared."""
    if type(a) not in (int, F) or type(E) not in (int, F):
        raise TypeError("expected integers or Fractions")
    a, E = F(a), F(E)
    gap = a*a-E
    if not (a > 0 and 0 < E < a*a):
        raise ValueError("require positive a and 0 < E < a²")
    if is_square(E):
        raise ValueError("smaller width term must be incommensurable with the base")
    if is_square(gap):
        raise ValueError("square excess side must be incommensurable with the larger width term")
    return Witness(a/2, gap/4, a, E/4, a, E)


def construct(a, D):
    """Given U+V=a and (U−V)²=D, return the fourth-binomial certificate."""
    if type(a) not in (int, F) or type(D) not in (int, F):
        raise TypeError("expected integers or Fractions")
    a,D=F(a),F(D)
    if not (a>0 and 0<D<a*a):
        raise ValueError("require a > 0 and 0 < D < a²")
    if is_square(D):
        raise ValueError("component squares must be incommensurable")
    E=a*a-D
    if is_square(E):
        raise ValueError("component rectangle must be medial")
    return Witness(a/2, D/4, a, E/4, a, E)
