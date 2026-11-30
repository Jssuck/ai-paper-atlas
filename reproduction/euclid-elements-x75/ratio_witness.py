"""Exact arithmetic for Elements X.75, a second apotome of a medial line."""
from fractions import Fraction as F
from dataclasses import dataclass
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def is_square(q):
    return isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator


@dataclass(frozen=True)
class Witness:
    T: F
    P: F

    def polynomial(self):
        """Coefficients in descending degree of the polynomial for z=(a−b)²."""
        return F(1),F(0),-2*(self.T+4*self.P),F(0),(self.T-4*self.P)**2

    def evaluate_signs(self,s,t):
        """Evaluate at s√T+2t√P for s,t∈{−1,1}; basis 1,√(TP)."""
        if s not in (-1,1) or t not in (-1,1):
            raise ValueError("expected two signs")
        # First square z, then expand z⁴ + b z² + c in that basis.
        U,V=self.T+4*self.P,4*s*t
        _,_,b,_,c=self.polynomial()
        return U*U+V*V*self.T*self.P+b*U+c,2*U*V+b*V


def construct(u,v,d):
    """Accept ordered normalized component squares u√d>v√d."""
    u,v=exact(u),exact(v)
    if type(d) is not int or d<=1 or any(d%(i*i)==0 for i in range(2,isqrt(d)+1)):
        raise ValueError("d must be a squarefree integer greater than one")
    if not 0<v<u:
        raise ValueError("require 0 < v < u")
    if is_square(u/v):
        raise ValueError("lengths must be commensurable in square only")
    P=u*v*d
    if is_square(P):
        raise ValueError("the rectangle must be medial")
    return Witness((u+v)**2*d,P)


def rescale(u,v,d,k):
    """Multiply both normalized component lengths by positive rational k."""
    u,v,k=exact(u),exact(v),exact(k)
    construct(u,v,d)
    if k<=0:
        raise ValueError("require positive scale")
    return construct(k*k*u,k*k*v,d)
