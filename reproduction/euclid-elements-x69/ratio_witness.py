"""Exact X.69 certificates for the side of a rational plus a medial area."""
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
    rectangle: F
    square_gap_squared: F
    normalized_gap_squared: F


def construct(T,r):
    """T=(a²+b²)² and r=ab in normalized ordered positive parts a>b."""
    T,r=exact(T),exact(r)
    if not (r>0 and 4*r*r<T):
        raise ValueError("require r > 0 and T > 4r²")
    if is_square(T):
        raise ValueError("the sum of component squares must be medial")
    D=T-4*r*r
    if is_square(D/T):
        raise ValueError("the component squares must be incommensurable")
    return Witness(T,r,D,D/T)


def rescale(T,r,k):
    """Reconstruct the certificate after a positive rational length scaling."""
    T,r,k=exact(T),exact(r),exact(k)
    construct(T,r)
    if k<=0:
        raise ValueError("the length scale must be positive")
    return construct(T*k**4,r*k*k)
