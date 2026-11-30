"""Exact teaching certificate for the square on the X.65 side."""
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


def recover(D,E):
    """Normalize by AB: D,E are the squares of the two width terms. No floating point."""
    if type(D) not in (int,F) or type(E) not in (int,F):
        raise TypeError("expected integers or Fractions")
    D,E=F(D),F(E)
    if not 0 < E < D:
        raise ValueError("require 0 < E < D")
    delta=D-E
    if is_square(D) or is_square(E):
        raise ValueError("both input lengths must be incommensurable with the application base")
    if is_square(E/D):
        raise ValueError("input lengths must be commensurable in square only")
    if is_square(delta/D):
        raise ValueError("square excess side must be incommensurable with the larger width term")
    return Witness(D,delta,E/4,(D+delta)/E,4*D*delta/(E**2))


def construct(D,G):
    """Forward: D=(U+V)² and G=(U−V)² for component squares U>V."""
    if type(D) not in (int,F) or type(G) not in (int,F):
        raise TypeError("expected integers or Fractions")
    D,G=F(D),F(G)
    if not 0<G<D:
        raise ValueError("require 0 < G < D")
    E=D-G
    if is_square(D) or is_square(E):
        raise ValueError("component square sum and rectangle must both be medial")
    if is_square(E/D):
        raise ValueError("component square sum and rectangle must be incommensurable")
    if is_square(G/D):
        raise ValueError("component squares must be incommensurable")
    return Witness(D,G,E/4,(D+G)/E,4*D*G/E**2)
