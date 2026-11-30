"""Exact X.77 certificate for the squared difference."""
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
    square_sum_squared: F
    twice_rectangle: F
    square_gap_squared: F
    normalized_gap_squared: F


    def polynomial(self):
        """For z=(a−b)², return coefficients of z²+2qz−D."""
        return F(1),2*self.twice_rectangle,-self.square_gap_squared

    def evaluate(self,c,d):
        """Return rational and radical coefficients at c+d√T."""
        c,d=exact(c),exact(d)
        _,b,k=self.polynomial()
        return c*c+d*d*self.square_sum_squared+b*c+k,2*c*d+b*d


def construct(T,q):
    """T=(a²+b²)² and q=2ab in normalized ordered positive parts a>b."""
    T,q=exact(T),exact(q)
    if not (q>0 and q*q<T):
        raise ValueError("require q > 0 and T > q²")
    if is_square(T):
        raise ValueError("the sum of component squares must be medial")
    D=T-q*q
    if is_square(D/T):
        raise ValueError("the component squares must be incommensurable")
    return Witness(T,q,D,D/T)


def rescale(T,q,k):
    """Reconstruct the certificate after a positive rational length scaling."""
    T,q,k=exact(T),exact(q),exact(k)
    construct(T,q)
    if k<=0:
        raise ValueError("the length scale must be positive")
    return construct(T*k**4,q*k*k)
