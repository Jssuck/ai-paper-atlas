"""Euclid X.55 exact equally-area square-side certificate."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _square(x):
    return isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator


@dataclass(frozen=True)
class Witness:
    larger_input_squared: F
    component_fourths: tuple[F,F]
    smaller_over_larger_squared: F
    component_rectangle: F


def construct(s,t):
    """s=ED/AB, t=H/AE for H²=AE²−ED², 0<t<1."""
    if any(type(x) not in (int,F) for x in (s,t)):
        raise ValueError("expected exact rational parameters")
    s,t=F(s),F(t)
    if not (s>0 and 0<t<1):
        raise ValueError("require s>0 and 0<t<1")
    q=1-t*t
    if _square(q):
        raise ValueError("input components must be length-incommensurable")
    a=s*s/q
    return Witness(a,(a*(1-t)**2/4,a*(1+t)**2/4),(1-t)/(1+t),s/2)
