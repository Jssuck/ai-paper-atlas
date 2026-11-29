"""Exact rational certificates for Euclid X.41 and a separate cut comparison."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _exact(*xs):
    if any(type(x) not in (int,F) for x in xs):
        raise ValueError("expected exact rational coordinates")
    return tuple(map(F,xs))


def _square(q):
    return (isqrt(q.numerator)**2,isqrt(q.denominator)**2)==(q.numerator,q.denominator)


@dataclass(frozen=True)
class Witness:
    kind: str
    fourth_center: F
    fourth_radical_squared: F
    octic_coefficients: tuple[F,F,F]


def classify(e,f):
    """E=S², F=D²; fourth powers of absolute sum/difference use ± radicals."""
    e,f=_exact(e,f)
    if not 0<f<e:
        raise ValueError("expected 0 < F < E")
    if any(_square(q) for q in (e,f,f/e)):
        raise ValueError("E, F and F/E must be rational nonsquares")
    kind="X.38" if _square((e-f)/e) else "X.41"
    return Witness(kind,e+f,4*e*f,(F(1),-2*(e+f),(e-f)**2))


def cut_difference(length,c,d):
    """S(c)−S(d), where S(z)=z²+(length−z)², for any two internal cuts."""
    length,c,d=_exact(length,c,d)
    if not (0<c<length and 0<d<length):
        raise ValueError("expected two internal cuts")
    return 2*(c-d)*(c+d-length)
