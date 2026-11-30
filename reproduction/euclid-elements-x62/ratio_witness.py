"""Exact forward and inverse teaching certificates for Elements X.62."""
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
    small_squared: F
    excess_to_large: F


def construct(q,m):
    """q=x²/y² and m=(xy)², with x,y normalized to the application base."""
    q,m=exact(q,m)
    if not (q>1 and m>0):
        raise ValueError("require q > 1 and m > 0")
    if root(q) is not None:
        raise ValueError("component lengths must be commensurable in square only")
    if root(m) is not None:
        raise ValueError("the rectangle must be medial")
    if root(m/q) is not None:
        raise ValueError("both component lengths must be medial")
    return Breadth(m*(1+q)**2/q,4*m,(q-1)/(q+1))


def recover(D,E):
    """For breadth sqrt(D)+sqrt(E), recover normalized (q,m)."""
    D,E=exact(D,E)
    if not 0<E<D:
        raise ValueError("require 0 < E < D")
    if root(D) is not None or root(E) is not None:
        raise ValueError("both breadth terms must be incommensurable with the base")
    if root(E/D) is not None:
        raise ValueError("breadth terms must be commensurable in square only")
    t=root(1-E/D)
    if t is None:
        raise ValueError("the square excess side must be commensurable with the large term")
    return (1+t)/(1-t), E/4
