"""Exact integer certificates for Euclid X.50."""
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt,lcm


def square(q):
    q=F(q)
    return isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator


@dataclass(frozen=True)
class Witness:
    greater_squared: F
    lesser_squared: F
    excess_squared: F
    quartic: tuple[F,F,F]


def construct(n,a,b,d):
    if any(type(x) is not int or x<=0 for x in (n,a,b,d)) or n!=a+b:
        raise ValueError("require positive integers and N=A+B")
    if not square(F(n,b)) or any(square(q) for q in (F(n,a),d,F(d,n),F(d,a))):
        raise ValueError("square-class premises fail")
    x,y,z=F(n,d),F(a,d),F(b,d)
    return Witness(x,y,z,(F(1),-2*(x+y),(x-y)**2))


def recover(x,y):
    """Recover one integer certificate from normalized squared coordinates."""
    if any(type(v) not in (int,F) for v in (x,y)) or not 0<y<x:
        raise ValueError("require exact positive decreasing squares")
    x,y=F(x),F(y)
    d=lcm(x.denominator,y.denominator)
    if square(d):
        d*=2
    n,a=int(d*x),int(d*y)
    construct(n,a,n-a,d)
    return n,a,n-a,d


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for label in "nabd":
        parser.add_argument(label,type=int)
    args=parser.parse_args()
    try:
        print(construct(args.n,args.a,args.b,args.d))
    except ValueError as exc:
        parser.error(str(exc))
