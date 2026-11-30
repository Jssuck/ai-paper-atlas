"""Exact X.80 annex certificate for the first apotome of a medial line."""
from fractions import Fraction as F
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def root(q):
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    return F(a,b) if a*a==q.numerator and b*b==q.denominator else None


def recover(T,q):
    """Return coefficients c,d for squares c√T>d√T of the whole and annex."""
    T,q=exact(T),exact(q)
    if not (q>0 and q*q<T):
        raise ValueError("require q > 0 and T > q²")
    if root(T) is not None:
        raise ValueError("the sum of component squares must be medial")
    delta=root(1-q*q/T)
    if delta is None:
        raise ValueError("component squares must be commensurable")
    return (1+delta)/2,(1-delta)/2


def encode(u,v,d):
    """For whole/annex squares u√d>v√d, return (T,q) for z=√T−q."""
    u,v,d=exact(u),exact(v),exact(d)
    if not (0<v<u and d>0):
        raise ValueError("require 0 < v < u and d > 0")
    rectangle=root(u*v*d)
    if rectangle is None:
        raise ValueError("the rectangle must be rational")
    T,q=(u+v)**2*d,2*rectangle
    recover(T,q)
    return T,q


def same_difference(first,second):
    """Compare legal squared differences using exact (T,q) keys."""
    a,b=tuple(map(exact,first)),tuple(map(exact,second))
    recover(*a)
    recover(*b)
    return a==b
