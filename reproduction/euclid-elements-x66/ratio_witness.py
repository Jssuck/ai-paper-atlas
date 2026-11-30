"""Six binomial orders and invariance under rational length rescaling."""
from fractions import Fraction as F
from math import isqrt


def exact(x):
    if type(x) not in (int,F):
        raise TypeError("expected exact integer or Fraction")
    return F(x)


def is_square(q):
    return isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator


def order(A,B):
    """A>B are the squares of the ordered lengths, normalized to the fixed base."""
    A,B=exact(A),exact(B)
    if not 0<B<A:
        raise ValueError("require 0 < B < A")
    if is_square(B/A):
        raise ValueError("lengths must be commensurable in square only")
    slot=1 if is_square(A) else 2 if is_square(B) else 3
    return slot if is_square((A-B)/A) else slot+3


def rescale(A,B,k):
    """Return squared coordinates after a positive rational length scale."""
    A,B,k=exact(A),exact(B),exact(k)
    order(A,B)
    if k<=0:
        raise ValueError("length scale must be positive")
    return A*k*k,B*k*k
