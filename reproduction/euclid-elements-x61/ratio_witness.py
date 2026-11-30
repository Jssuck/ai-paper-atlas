"""Exact forward and inverse teaching certificates for Elements X.61."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def exact(a,b):
    if type(a) not in (int,F) or type(b) not in (int,F):
        raise TypeError("expected exact integers or Fractions")
    return F(a),F(b)


def root(q):
    n,d=isqrt(q.numerator),isqrt(q.denominator)
    return F(n,d) if n*n==q.numerator and d*d==q.denominator else None


@dataclass(frozen=True)
class Breadth:
    large_squared: F
    small: F
    excess_to_large: F


def construct(k,r):
    """k=(x/y)^2 and r=xy normalized by the application base squared."""
    k,r=exact(k,r)
    if not (k>1 and r>0):
        raise ValueError("require k > 1 and r > 0")
    if root(k) is not None:
        raise ValueError("component lengths must be commensurable in square only")
    return Breadth(r*r*(1+k)**2/k,2*r,(k-1)/(k+1))


def recover(D,b):
    """For breadth sqrt(D)+b recover normalized (k,r)."""
    D,b=exact(D,b)
    if not (b>0 and D>b*b):
        raise ValueError("require b > 0 and D > b²")
    if root(D) is not None:
        raise ValueError("the large term must be incommensurable with the base")
    t=root(1-b*b/D)
    if t is None:
        raise ValueError("the square excess side must be commensurable with the large term")
    return (1+t)/(1-t),b/2
