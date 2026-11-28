"""Exact area-square certificates for Euclid X.38."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _square(q):
    return isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator


@dataclass(frozen=True)
class Witness:
    square_sum_squared: F
    double_rectangle_squared: F
    width_squares: tuple[F,F,F]
    octic_coefficients: tuple[F,F,F]


def combine(a,k,base_squared=1):
    """Use a=(x/u)^4, k=(y/x)^2, b=(common base/u)^2."""
    if any(type(x) not in (int,F) or x<=0 for x in (a,k,base_squared)):
        raise ValueError("expected positive exact rational coordinates")
    a,k,b=map(F,(a,k,base_squared))
    for q,label in [(a,"a"),(k,"k"),(a*k,"a*k")]:
        if _square(q):
            raise ValueError(f"{label} must be a rational nonsquare")
    s,d=(1+k)**2*a,4*a*k
    return Witness(s,d,(s/b,d/b,(s-d)/b),(F(1),-2*(s+d),(s-d)**2))
