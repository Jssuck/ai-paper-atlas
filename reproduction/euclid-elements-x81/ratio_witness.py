"""Exact annex certificate for Elements X.81."""
from fractions import Fraction as F
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def root(q):
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    return F(a,b) if a*a==q.numerator and b*b==q.denominator else None


def recover(T,U):
    """Return coefficients of √T for the whole and annex squares, in that order."""
    T,U=exact(T),exact(U)
    if not 0<U<T:
        raise ValueError("require 0 < U < T")
    if root(T) is not None or root(U) is not None:
        raise ValueError("both applied areas must be medial")
    if root(T/U) is not None:
        raise ValueError("the applied areas must be incommensurable")
    t=root((T-U)/T)
    if t is None:
        raise ValueError("the component squares must be commensurable")
    return (1+t)/2,(1-t)/2


def encode(u,v,d):
    """For ordered squares u√d,v√d recover (T,U) with z=√T−√U."""
    u,v,d=map(exact,(u,v,d))
    if not (d>0 and 0<v<u):
        raise ValueError("require d > 0 and 0 < v < u")
    T,U=(u+v)**2*d,4*u*v*d
    recover(T,U)
    return T,U


def polynomial_key(T,U):
    """Return p,c for the monic minimal polynomial z⁴+p z²+c, z=(a−b)²."""
    T,U=exact(T),exact(U)
    recover(T,U)
    return -2*(T+U),(T-U)**2


def from_polynomial(p,c):
    """Recover ordered radicands from that polynomial key."""
    p,c=exact(p),exact(c)
    if not (p<0 and c>0):
        raise ValueError("require p < 0 and c > 0")
    diff=root(c)
    if diff is None:
        raise ValueError("the squared radicand difference must be a square")
    s=-p/2
    T,U=(s+diff)/2,(s-diff)/2
    recover(T,U)
    return T,U
