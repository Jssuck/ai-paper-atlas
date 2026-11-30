"""Exact decision certificate for the two outcomes of Elements X.72."""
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
    width_order: int
    side_type: str
    provenance: str
    gap_to_greater_squared: F


def classify(x,y):
    """Classify the positive square side of the sum of medial areas sqrt(x), sqrt(y)."""
    x,y=exact(x),exact(y)
    if not (x>0 and y>0):
        raise ValueError("both areas must be positive")
    if x==y:
        raise ValueError("equal areas are commensurable")
    if is_square(x) or is_square(y):
        raise ValueError("both areas must be medial")
    high,low=max(x,y),min(x,y)
    if is_square(low/high):
        raise ValueError("the two medial areas must be incommensurable")
    rho=(high-low)/high
    if is_square(rho):
        return Witness(3,"second bimedial","X.56",rho)
    return Witness(6,"side of the sum of two medial areas","X.59",rho)


def rescale(x,y,h):
    """Scale both areas by a positive rational h and reclassify."""
    x,y,h=exact(x),exact(y),exact(h)
    if h<=0:
        raise ValueError("the area scale must be positive")
    return classify(h*h*x,h*h*y)
