"""Euclid X.54: equal-area square for a rational side times a first binomial."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _root(q):
    p,d=isqrt(q.numerator),isqrt(q.denominator)
    return F(p,d) if (p*p,d*d)==(q.numerator,q.denominator) else None


@dataclass(frozen=True)
class Witness:
    excess_side: F
    square_side_component_squares: tuple[F,F]


def construct(g,b):
    """Use g=AE/AB, b=(ED/AB)² and encode the two component squares."""
    if any(type(x) not in (int,F) for x in (g,b)):
        raise ValueError("expected exact rational inputs")
    g,b=F(g),F(b)
    if not (g>0 and 0<b<g*g):
        raise ValueError("require g>0 and 0<b<g²")
    if _root(b) is not None:
        raise ValueError("input components must be length-incommensurable")
    h=_root(g*g-b)
    if h is None:
        raise ValueError("first-binomial excess side must be rational")
    return Witness(h,((g-h)/2,(g+h)/2))
