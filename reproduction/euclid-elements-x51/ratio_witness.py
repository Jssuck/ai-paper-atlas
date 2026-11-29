"""X.51 exact squared-coordinate construction."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _root(q):
    m,n=isqrt(q.numerator),isqrt(q.denominator)
    return F(m,n) if (m*m,n*n)==(q.numerator,q.denominator) else None


@dataclass(frozen=True)
class Witness:
    larger_length: F
    smaller_squared: F
    excess_squared: F
    sum_polynomial: tuple[F,F,F]


def construct(n,a,b,r):
    if any(type(v) is not int or v<=0 for v in (n,a,b)) or n!=a+b:
        raise ValueError("require positive integers and N=A+B")
    if type(r) not in (int,F) or r<=0:
        raise ValueError("require positive exact rational larger length")
    if any(_root(q) is not None for q in (F(a,n),F(b,n))):
        raise ValueError("both area ratios must be rational nonsquares")
    r=F(r)
    x,y=r*r*F(a,n),r*r*F(b,n)
    return Witness(r,x,y,(F(1),-2*r,r*r-x))


def recover(larger_squared,smaller_squared):
    """Return a primitive integer representative and exact larger length."""
    if any(type(v) not in (int,F) for v in (larger_squared,smaller_squared)) or not 0<smaller_squared<larger_squared:
        raise ValueError("require positive strictly decreasing exact squares")
    r=_root(F(larger_squared))
    if r is None:
        raise ValueError("larger length must be rational")
    q=F(smaller_squared)/F(larger_squared)
    a,n=q.numerator,q.denominator
    construct(n,a,n-a,r)
    return n,a,n-a,r
