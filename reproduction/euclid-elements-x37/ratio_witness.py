"""Euclid X.37: exact coefficient data for a sum of two medial lines."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


@dataclass(frozen=True)
class Witness:
    x_fourth: F
    y_fourth: F
    square_sum_squared: F
    double_rectangle: F
    quartic_even_coefficients: tuple[F,F,F]


def combine(r,k):
    """From r=xy/u², k=(y/x)², return data for ((x+y)/u)²=2r+√s."""
    if any(type(v) not in (int,F) or v <= 0 for v in (r,k)):
        raise ValueError("expected positive exact rational coordinates")
    r,k=F(r),F(k)
    if isqrt(k.numerator)**2==k.numerator and isqrt(k.denominator)**2==k.denominator:
        raise ValueError("the ratio squared must not be a rational square")
    a,b=r*r/k,r*r*k
    s=(a+b)+2*r*r
    d=2*r
    return Witness(a,b,s,d,(F(1),-2*d,d*d-s))
