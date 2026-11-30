"""Exact X.79 annex certificate; compare only validated apotomes."""
from fractions import Fraction as F
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def root(q):
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    return F(a,b) if a*a==q.numerator and b*b==q.denominator else None


def encode(A,B):
    """Encode ordered squared lengths A>B as (S,C) for apotome squared S−√C."""
    A,B=exact(A),exact(B)
    if not 0<B<A:
        raise ValueError("require 0 < B < A")
    C=4*A*B
    if root(C) is not None:
        raise ValueError("require commensurability in square only")
    return A+B,C


def recover(S,C):
    """Recover squared whole and annex; reject inputs outside X.79."""
    S,C=exact(S),exact(C)
    if not (S>0 and 0<C<S*S):
        raise ValueError("require S > 0 and 0 < C < S²")
    if root(C) is not None:
        raise ValueError("the radicand must be nonsquare")
    gap=root(S*S-C)
    if gap is None:
        raise ValueError("the difference of component squares must be rational")
    return (S+gap)/2,(S-gap)/2


def same_difference(first,second):
    """Compare two valid (S,C) pairs exactly, not their floating values."""
    recover(*first)
    recover(*second)
    S,C=map(exact,first)
    T,D=map(exact,second)
    return S==T and C==D
