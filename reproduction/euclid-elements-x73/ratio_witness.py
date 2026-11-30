"""Exact coefficient certificate for the positive apotome of Elements X.73."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def is_square(q):
    return isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator


@dataclass(frozen=True)
class Witness:
    S: F
    P: F
    constant: F

    def coefficients(self):
        """Coefficients of z²−2Sz+constant in descending degree."""
        return F(1),-2*self.S,self.constant

    def evaluate(self, u, v):
        """Evaluate at z=u+v*sqrt(P); return its two exact coefficients."""
        u,v=exact(u),exact(v)
        _,b,c=self.coefficients()
        return u*u+v*v*self.P+b*u+c, 2*u*v+b*v


def construct(A,B):
    """For squared given lengths A>B, encode the positive difference squared."""
    A,B=exact(A),exact(B)
    if not 0<B<A:
        raise ValueError("require 0 < B < A")
    P=A*B
    if is_square(P):
        raise ValueError("given lengths must be commensurable in square only")
    return Witness(A+B,P,(A-B)**2)


def rescale(A,B,k):
    """Multiply the given lengths by positive rational k and re-encode."""
    A,B,k=exact(A),exact(B),exact(k)
    construct(A,B)
    if k<=0:
        raise ValueError("the length scale must be positive")
    return construct(k*k*A,k*k*B)
