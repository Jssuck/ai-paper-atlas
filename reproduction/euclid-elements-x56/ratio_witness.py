"""Exact teaching certificate for the square root of a third-binomial area."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def rational_root(q):
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    if a*a == q.numerator and b*b == q.denominator:
        return F(a, b)
    return None


@dataclass(frozen=True)
class Witness:
    excess_length_ratio: F
    smaller_component_fourth: F
    larger_component_fourth: F
    squared_component_ratio: F
    rectangle_squared: F


def construct(a, b):
    """Inputs are (AE/AB)^2 and (ED/AB)^2; all outputs normalized to AB."""
    if type(a) not in (int, F) or type(b) not in (int, F):
        raise TypeError("expected integers or Fractions")
    a, b = F(a), F(b)
    if not 0 < b < a:
        raise ValueError("require 0 < b < a")
    if rational_root(a) is not None or rational_root(b) is not None:
        raise ValueError("both input lengths must be incommensurable with AB")
    if rational_root(b/a) is not None:
        raise ValueError("inputs must be commensurable in square only")
    t = rational_root(1-b/a)
    if t is None:
        raise ValueError("excess length must be commensurable with AE")
    return Witness(t, a*((1-t)/2)**2, a*((1+t)/2)**2, (1+t)/(1-t), b/4)
