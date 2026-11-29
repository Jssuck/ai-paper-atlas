"""X.52: exact coordinates with the shorter length fixed."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _root(q):
    m,n=isqrt(q.numerator),isqrt(q.denominator)
    return F(m,n) if (m*m,n*n)==(q.numerator,q.denominator) else None


@dataclass(frozen=True)
class Witness:
    smaller: F
    larger_squared: F
    excess_squared: F
    sum_quadratic: tuple[F,F,F]
    difference_quadratic: tuple[F,F,F]


def construct(n,a,b,s):
    if any(type(v) is not int or v<=0 for v in (n,a,b)) or n!=a+b:
        raise ValueError("require positive integers and N=A+B")
    if type(s) not in (int,F) or s<=0:
        raise ValueError("require positive exact rational smaller length")
    if any(_root(F(x,n)) is not None for x in (a,b)):
        raise ValueError("both A/N and B/N must be rational nonsquares")
    s=F(s)
    x=s*s*F(n,a)
    return Witness(s,x,s*s*F(b,a),(F(1),-2*s,s*s-x),(F(1),2*s,s*s-x))


def recover(larger_squared,smaller_squared):
    if any(type(v) not in (int,F) for v in (larger_squared,smaller_squared)) or not 0<smaller_squared<larger_squared:
        raise ValueError("require exact positive strictly ordered squares")
    x,y=F(larger_squared),F(smaller_squared)
    s=_root(y)
    if s is None:
        raise ValueError("require rational smaller length")
    a,n=(y/x).as_integer_ratio()
    construct(n,a,n-a,s)
    return n,a,n-a,s
