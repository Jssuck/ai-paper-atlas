"""Exact certificate for the unique annex of a minor (Elements X.82)."""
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
    S: F
    P: F
    D: F

    def polynomial_key(self):
        """Linear and constant coefficients of the monic polynomial of Y=(a−b)²."""
        return -2*self.S,self.D

    def ordered_component_squares(self):
        """A and B are center ± √offset_squared; plus is A and minus is B."""
        return self.S/2,self.D/4

    def evaluate(self,c,k):
        """Evaluate Y²−2SY+D at Y=c+k√P, in the basis 1,√P."""
        c,k=exact(c),exact(k)
        b,d=self.polynomial_key()
        return c*c+k*k*self.P+b*c+d,2*c*k+b*k


def construct(S,P):
    """Use S=a²+b² and P=(ab)² for normalized, ordered positive lengths."""
    S,P=exact(S),exact(P)
    if not (S>0 and 0<4*P<S*S):
        raise ValueError("require S > 0 and 0 < 4P < S²")
    if is_square(P):
        raise ValueError("the rectangle must be medial")
    D=S*S-4*P
    if is_square(D):
        raise ValueError("the component squares must be incommensurable")
    return Witness(S,P,D)


def from_polynomial(b,d):
    """Recover the certificate from the coefficients of Y²+bY+d."""
    b,d=exact(b),exact(d)
    S=-b/2
    return construct(S,(S*S-d)/4)
