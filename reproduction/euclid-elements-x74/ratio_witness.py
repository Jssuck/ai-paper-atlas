"""First apotome of a medial line: exact X.74 teaching certificate."""
from fractions import Fraction as F
from dataclasses import dataclass
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def rational_root(q):
    n,m=isqrt(q.numerator),isqrt(q.denominator)
    return F(n,m) if n*n==q.numerator and m*m==q.denominator else None


@dataclass(frozen=True)
class Witness:
    d: int
    sum_coefficient: F
    rectangle: F

    def difference_square(self):
        """Coefficients of (a−b)² in the basis 1,sqrt(d)."""
        return -2*self.rectangle,self.sum_coefficient

    def polynomial(self):
        return F(1),4*self.rectangle,4*self.rectangle**2-self.sum_coefficient**2*self.d

    def evaluate(self,u,v):
        """Evaluate the polynomial at u+v sqrt(d) without approximating sqrt(d)."""
        u,v=exact(u),exact(v)
        _,b,c=self.polynomial()
        return u*u+v*v*self.d+b*u+c,2*u*v+b*v


def construct(u,v,d):
    """Accept component squares u*sqrt(d)>v*sqrt(d)>0."""
    u,v=exact(u),exact(v)
    if type(d) is not int or d<=1 or any(d%(i*i)==0 for i in range(2,isqrt(d)+1)):
        raise ValueError("d must be a squarefree integer greater than one")
    if not 0<v<u:
        raise ValueError("require 0 < v < u")
    if rational_root(u/v) is not None:
        raise ValueError("lengths must be commensurable in square only")
    R=rational_root(u*v*d)
    if R is None:
        raise ValueError("the rectangle must be rational")
    return Witness(d,u+v,R)


def rescale(u,v,d,k):
    """Multiply both input lengths by positive rational k."""
    u,v,k=exact(u),exact(v),exact(k)
    construct(u,v,d)
    if k<=0:
        raise ValueError("require positive scale")
    return construct(k*k*u,k*k*v,d)
