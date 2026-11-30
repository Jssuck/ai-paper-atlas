"""Exact polynomial and annex certificate for X.84."""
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
    square_sum_squared: F
    twice_rectangle_squared: F
    square_gap_squared: F
    normalized_gap_squared: F


    def polynomial(self):
        """Return the coefficients for the polynomial of z=(a−b)²."""
        return (F(1),F(0),-2*(self.square_sum_squared+self.twice_rectangle_squared),
                F(0),self.square_gap_squared**2)

    def component_radicands(self):
        """Whole and annex squares are (√T+√D)/2 and (√T−√D)/2."""
        return self.square_sum_squared,self.square_gap_squared

    def ordered_root_signs(self):
        """On T>U>0, list sign pairs of s√T+t√U from smallest to largest."""
        return ((-1,-1),(-1,1),(1,-1),(1,1))

    def evaluate_signs(self,s,t):
        """Evaluate at s√T+t√U, and return coefficients in 1,√(TU)."""
        if s not in (-1,1) or t not in (-1,1):
            raise ValueError("expected two signs")
        A,B=self.square_sum_squared+self.twice_rectangle_squared,2*s*t
        _,_,c,_,e=self.polynomial()
        return A*A+B*B*self.square_sum_squared*self.twice_rectangle_squared+c*A+e,2*A*B+c*B


def construct(T,U):
    """T=(a²+b²)² and U=(2ab)² for normalized lengths a>b>0."""
    T,U=exact(T),exact(U)
    if not 0<U<T:
        raise ValueError("require 0 < U < T")
    if is_square(T) or is_square(U):
        raise ValueError("both the square sum and doubled rectangle must be medial")
    if is_square(T/U):
        raise ValueError("the square sum and doubled rectangle must be incommensurable")
    D=T-U
    if is_square(D/T):
        raise ValueError("the component squares must be incommensurable")
    return Witness(T,U,D,D/T)


def rescale(T,U,k):
    T,U,k=exact(T),exact(U),exact(k)
    construct(T,U)
    if k<=0:
        raise ValueError("the length scale must be positive")
    return construct(T*k**4,U*k**4)


def from_polynomial(b,c):
    """Recover the normalized witness from z⁴+bz²+c."""
    b,c=exact(b),exact(c)
    if not (b<0 and c>0):
        raise ValueError("require b < 0 and c > 0")
    if not is_square(c):
        raise ValueError("the constant coefficient must be a rational square")
    D=F(isqrt(c.numerator),isqrt(c.denominator))
    S=-b/2
    return construct((S+D)/2,(S-D)/2)
