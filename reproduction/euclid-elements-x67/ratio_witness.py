"""Exact X.67 certificates for the two bimedial orders."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def square_root(q):
    n,m=isqrt(q.numerator),isqrt(q.denominator)
    return F(n,m) if n*n==q.numerator and m*m==q.denominator else None


@dataclass(frozen=True)
class Witness:
    order: int
    rectangle_squared: F
    square_ratio: F


def classify(u,v,d):
    """The ordered component squares are u*sqrt(d) and v*sqrt(d)."""
    u,v=exact(u),exact(v)
    if type(d) is not int or d<=1 or any(d%(p*p)==0 for p in range(2,isqrt(d)+1)):
        raise ValueError("require a squarefree integer d > 1")
    if not 0<v<u:
        raise ValueError("require 0 < v < u")
    ratio=u/v
    if square_root(ratio) is not None:
        raise ValueError("component lengths must be commensurable in square only")
    area2=u*v*d
    return Witness(1 if square_root(area2) is not None else 2,area2,ratio)


def rescale(u,v,d,k):
    """Represent multiplication of both component lengths by positive rational k."""
    u,v,k=exact(u),exact(v),exact(k)
    classify(u,v,d)
    if k<=0:
        raise ValueError("require positive k")
    return u*k*k,v*k*k,d


def first_total_square(u,v,d):
    """For order 1 return coefficients c,h such that total length²=c+h*sqrt(d)."""
    u,v=exact(u),exact(v)
    w=classify(u,v,d)
    if w.order!=1:
        raise ValueError("this coefficient interface is defined only for order 1")
    return 2*square_root(w.rectangle_squared),u+v
