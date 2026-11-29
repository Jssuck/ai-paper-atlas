"""Exact normalized coordinates for Euclid X.49."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _root(x):
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    return F(a,b) if (a*a,b*b)==(x.numerator,x.denominator) else None


def _exact(*args):
    if any(type(v) not in (int,F) for v in args):
        raise ValueError("expected exact rational inputs")
    return tuple(map(F,args))


@dataclass(frozen=True)
class Witness:
    smaller: F
    greater_squared: F
    excess_squared: F


def construct(s,t):
    """Use s=S/reference and t=H/L, where H²=L²−S²."""
    s,t=_exact(s,t)
    if not (s>0 and 0<t<1):
        raise ValueError("require s>0 and 0<t<1")
    q=1-t*t
    if _root(q) is not None:
        raise ValueError("the complement must not be a rational square")
    a=s*s/q
    return Witness(s,a,a-s*s)


def recover(greater_squared,smaller_squared):
    """Modern inverse for positive ordered squared coordinates."""
    a,b=_exact(greater_squared,smaller_squared)
    if not 0<b<a:
        raise ValueError("require 0<smaller_squared<greater_squared")
    s,t=_root(b),_root(1-b/a)
    if s is None or t is None:
        raise ValueError("require rational smaller length and excess/greater ratio")
    return construct(s,t)
