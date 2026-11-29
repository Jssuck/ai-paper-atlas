"""Euclid X.42: exact unordered squared components of a binomial."""
from fractions import Fraction as F
from math import isqrt


def _positive(*values):
    if any(type(x) not in (int,F) or x <= 0 for x in values):
        raise ValueError("expected positive exact rational inputs")
    return tuple(map(F,values))


def _root(q):
    m,n=isqrt(q.numerator),isqrt(q.denominator)
    return F(m,n) if (m*m,n*n)==(q.numerator,q.denominator) else None


def forward(a,b):
    """For positive squared component coordinates a,b, return S,F."""
    a,b=_positive(a,b)
    if _root(a*b) is not None:
        raise ValueError("components must be incommensurable in length")
    return a+b,4*a*b


def inverse(s,f):
    """For total square S+sqrt(F), return ascending squared components."""
    s,f=_positive(s,f)
    if f>=s*s or _root(f) is not None:
        raise ValueError("expected nonsquare F with 0 < F < S²")
    delta=_root(s*s-f)
    if delta is None:
        raise ValueError("S²−F must be a rational square")
    return (s-delta)/2,(s+delta)/2
