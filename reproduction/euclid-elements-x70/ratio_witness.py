"""Exact X.70 model: side of a sum of two incommensurable medial areas."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def is_square(q):
    return isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator


@dataclass(frozen=True)
class Witness:
    square_sum_squared: F
    rectangle_squared: F
    square_gap_squared: F
    normalized_gap_squared: F


def construct(T,P):
    """T=(a²+b²)², P=(ab)²; the component squares are (sqrt(T) ± sqrt(T−4P))/2."""
    T,P=exact(T),exact(P)
    if not 0<4*P<T:
        raise ValueError("require 0 < 4P < T")
    if is_square(T) or is_square(P):
        raise ValueError("both the sum and rectangle must be medial")
    if is_square(T/P):
        raise ValueError("the sum and rectangle must be incommensurable")
    D=T-4*P
    if is_square(D/T):
        raise ValueError("the component squares must be incommensurable")
    return Witness(T,P,D,D/T)


def rescale(T,P,k):
    """Reclassify after the positive rational length scaling k."""
    T,P,k=exact(T),exact(P),exact(k)
    construct(T,P)
    if k<=0:
        raise ValueError("the length scale must be positive")
    return construct(T*k**4,P*k**4)
