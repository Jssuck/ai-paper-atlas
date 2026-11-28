"""Euclid X.36: exact certificate for a binomial, with no floating roots."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


@dataclass(frozen=True)
class Witness:
    constant: F
    radicand: F
    quartic_even_coefficients: tuple[F,F,F]


def combine(a,b):
    """Represent ((x+y)/u)²=S+√d from squared input coordinates a,b."""
    if any(type(v) not in (int,F) or v<=0 for v in (a,b)):
        raise ValueError("expected positive exact rational squares")
    a,b=F(a),F(b)
    q=a*b
    if isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator:
        raise ValueError("inputs must be incommensurable in length")
    s,d=a+b,4*q
    return Witness(s,d,(F(1),-2*s,(a-b)**2))
