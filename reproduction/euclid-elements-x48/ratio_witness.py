"""Euclid X.48 in exact reference-relative coordinates."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _root(q):
    m,n=isqrt(q.numerator),isqrt(q.denominator)
    return F(m,n) if (m*m,n*n)==(q.numerator,q.denominator) else None


def _exact(*xs):
    if any(type(x) not in (int,F) for x in xs):
        raise ValueError("expected exact rational values")
    return tuple(map(F,xs))


@dataclass(frozen=True)
class Witness:
    greater: F
    lesser_squared: F
    excess_side: F


def construct(greater,r):
    """greater=EF/reference, r=H/EF (the positive excess-square side ratio)."""
    greater,r=_exact(greater,r)
    if not (greater>0 and 0<r<1):
        raise ValueError("require greater>0 and 0<r<1")
    q=1-r*r
    if _root(q) is not None:
        raise ValueError("lesser and greater must be incommensurable in length")
    return Witness(greater,greater**2*q,greater*r)


def recover(greater_squared,lesser_squared):
    """Inverse recognition for two exact squared coordinates (larger first)."""
    a,b=_exact(greater_squared,lesser_squared)
    if not 0<b<a:
        raise ValueError("require 0 < lesser_squared < greater_squared")
    greater,r=_root(a),_root((a-b)/a)
    if greater is None or r is None:
        raise ValueError("require rational greater and rational excess-side ratio")
    return construct(greater,r)
