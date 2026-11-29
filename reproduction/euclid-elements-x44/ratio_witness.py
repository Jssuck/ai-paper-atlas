"""Euclid X.44: exact inverse of normalized fourth-power data."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _positive(*xs):
    if any(type(x) not in (int,F) or x<=0 for x in xs):
        raise ValueError("expected positive exact rational coordinates")
    return tuple(map(F,xs))


def _root(q):
    m,n=isqrt(q.numerator),isqrt(q.denominator)
    return F(m,n) if (m*m,n*n)==(q.numerator,q.denominator) else None


def _areas(e,f):
    if not 0<f<e or any(_root(q) is not None for q in (e,f,f/e)):
        raise ValueError("require 0<F<E and nonsquare E, F, F/E")
    j=_root(e*(e-f))
    if j is None:
        raise ValueError("E(E−F) must be a rational square")
    return j


@dataclass(frozen=True)
class Witness:
    area_squares: tuple[F,F]
    component_fourths: tuple[F,F]
    width_squares: tuple[F,F]


def forward(e,f):
    """Encode the larger and smaller area squares as A,B."""
    e,f=_positive(e,f)
    _areas(e,f)
    return e+f,4*e*f


def inverse(a,b,base_squared=1):
    """Read T⁴=A+√B and return ascending fourth powers of its two parts."""
    a,b,v=_positive(a,b,base_squared)
    if b>=a*a or _root(b) is not None:
        raise ValueError("require nonsquare B < A²")
    gap=_root(a*a-b)
    if gap is None:
        raise ValueError("A²−B must be a rational square")
    e,f=(a+gap)/2,(a-gap)/2
    j=_areas(e,f)
    t=(2*e-f)/4
    return Witness((e,f),(t-j/2,t+j/2),(e/v,f/v))
