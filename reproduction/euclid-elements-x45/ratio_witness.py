"""Exact reconstruction of an X.45 pair in normalized coordinates."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _square(q):
    return (isqrt(q.numerator)**2,isqrt(q.denominator)**2)==(q.numerator,q.denominator)


@dataclass(frozen=True)
class Witness:
    component_center: F
    component_offset_squared: F
    rectangle_squared: F
    total_quartic: tuple[F,F,F]


def recover(s,f):
    """From T²=s+√f, return the squared components as center ± √offset²."""
    if any(type(x) not in (int,F) for x in (s,f)):
        raise ValueError("expected exact rational coordinates")
    s,f=F(s),F(f)
    if not (s>0 and 0<f<s*s):
        raise ValueError("require S>0 and 0<F<S²")
    if _square(f):
        raise ValueError("F must not be a rational square")
    delta=s*s-f
    if _square(delta):
        raise ValueError("S²−F must not be a rational square (X.36 control)")
    return Witness(s/2,delta/4,f/4,(F(1),-2*s,delta))
