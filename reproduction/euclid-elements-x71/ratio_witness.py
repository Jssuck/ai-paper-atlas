"""Exact decision certificate for the four outcomes of Elements X.71."""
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
    width_order: int
    side_type: str
    provenance: str
    gap_to_greater_squared: F


def classify(r,q):
    """Area r+sqrt(q) with rational part r>0 and medial radicand q>0."""
    r,q=exact(r),exact(q)
    if not (r>0 and q>0):
        raise ValueError("both areas must be positive")
    if is_square(q):
        raise ValueError("the second area must be medial")
    rho=abs(r*r-q)/max(r*r,q)
    commensurable=is_square(rho)
    if r*r > q:
        if commensurable:
            return Witness(1,"binomial","X.54",rho)
        return Witness(4,"major","X.57",rho)
    if commensurable:
        return Witness(2,"first bimedial","X.55",rho)
    return Witness(5,"side of rational plus medial area","X.58",rho)


def rescale(r,q,k):
    """Classify the new area after multiplying both summands by rational k>0."""
    r,q,k=exact(r),exact(q),exact(k)
    classify(r,q)
    if k<=0:
        raise ValueError("the area scale must be positive")
    return classify(r*k,q*k*k)
