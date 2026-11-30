"""Exact normalized algebra for Elements X.60 with an inverse check."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def exact(a,b):
    if type(a) not in (int,F) or type(b) not in (int,F):
        raise TypeError("expected exact integers or Fractions")
    return F(a), F(b)


def rational_root(q):
    p,r=isqrt(q.numerator),isqrt(q.denominator)
    return F(p,r) if p*p==q.numerator and r*r==q.denominator else None


@dataclass(frozen=True)
class Breadth:
    rational_part: F
    small_square: F
    excess_side: F


def construct(U,V):
    """U,V are the component squares normalized to the application base squared."""
    U,V=exact(U,V)
    if not 0 < V < U:
        raise ValueError("require 0 < V < U")
    if rational_root(U*V) is not None:
        raise ValueError("component lengths must be commensurable in square only")
    return Breadth(U+V,4*U*V,U-V)


def recover(a,E):
    """For breadth a+sqrt(E), reconstruct its two normalized component squares."""
    a,E=exact(a,E)
    if not (a > 0 and 0 < E < a*a):
        raise ValueError("require a > 0 and 0 < E < a²")
    if rational_root(E) is not None:
        raise ValueError("the small term must be incommensurable in length")
    delta=rational_root(a*a-E)
    if delta is None:
        raise ValueError("the square excess must be a rational square")
    return (a+delta)/2,(a-delta)/2
