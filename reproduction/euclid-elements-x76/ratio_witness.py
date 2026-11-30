"""Exact normalized certificates for the minor line of Elements X.76."""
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
    square_sum: F
    rectangle_squared: F
    square_gap_squared: F

    def polynomial(self):
        """Coefficients for z²−2Sz+D, where z is the difference squared."""
        return F(1),-2*self.square_sum,self.square_gap_squared

    def evaluate(self,a,b):
        """Exact evaluation at a+b√P, returned in the basis 1,√P."""
        a,b=exact(a),exact(b)
        _,c,d=self.polynomial()
        return a*a+b*b*self.rectangle_squared+c*a+d,2*a*b+c*b


def construct(S,p):
    """S=a²+b² and p=(ab)² for ordered normalized positive parts a>b."""
    S,p=exact(S),exact(p)
    if not (S>0 and 0<4*p<S*S):
        raise ValueError("require S > 0 and 0 < 4p < S²")
    if is_square(p):
        raise ValueError("the rectangle must be medial")
    D=S*S-4*p
    if is_square(D):
        raise ValueError("the component squares must be incommensurable")
    return Witness(S,p,D)


def rescale(S,p,k):
    """Return the exact certificate after multiplying both lengths by rational k>0."""
    S,p,k=exact(S),exact(p),exact(k)
    construct(S,p)
    if k<=0:
        raise ValueError("the length scale must be positive")
    return construct(S*k*k,p*k**4)
