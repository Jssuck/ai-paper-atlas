"""Exact teaching certificate for the square on the X.64 side."""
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


def recover(D,b):
    """Normalize by AB: D is the large width term squared, b the small width term. No floating point."""
    if type(D) not in (int,F) or type(b) not in (int,F):
        raise TypeError("expected integers or Fractions")
    D,b=F(D),F(b)
    if b <= 0 or D <= b*b:
        raise ValueError("require b > 0 and D > b²")
    delta=D-b*b
    if is_square(D):
        raise ValueError("larger term must be incommensurable with the application base")
    if is_square(delta/D):
        raise ValueError("square excess side must be incommensurable with the larger width term")
    return Witness(D,delta,b/2,(D+delta)/(b*b),4*D*delta/(b**4))


def construct(D,G):
    """Forward: D=(U+V)², G=(U−V)² for normalized component squares U>V."""
    if type(D) not in (int,F) or type(G) not in (int,F):
        raise TypeError("expected integers or Fractions")
    D,G=F(D),F(G)
    if not 0<G<D:
        raise ValueError("require 0 < G < D")
    if is_square(D):
        raise ValueError("the sum of component squares must be medial")
    if is_square(G/D):
        raise ValueError("the component squares must be incommensurable")
    E=D-G
    if not is_square(E):
        raise ValueError("the component rectangle must be rational")
    b=F(isqrt(E.numerator),isqrt(E.denominator))
    return Witness(D,G,b/2,(D+G)/E,4*D*G/E**2)
