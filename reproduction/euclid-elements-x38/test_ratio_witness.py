from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from ratio_witness import Witness,combine


def tag(q):
    n=q.numerator*q.denominator
    i=2
    while i*i<=n:
        while n%(i*i)==0:
            n//=i*i
        i+=1
    return n


class TestX38(TestCase):
    def test_examples(self):
        self.assertEqual(combine(2,3),Witness(F(32),F(24),(F(32),F(24),F(8)),
                                              (F(1),F(-112),F(64))))
        self.assertEqual(combine(F(2,3),F(5,2),F(4,7)).width_squares,
                         (F(343,24),F(35,3),F(21,8)))
        self.assertEqual(combine(18,F(1,3)),combine(2,3))

    def test_controls(self):
        for a,k,label in [(4,3,"a"),(2,4,"k"),(2,2,r"a\*k")]:
            with self.assertRaisesRegex(ValueError,f"^{label} must"):
                combine(a,k)
        for args in [(0,1),(2,0),(2,3,0),(2,-3),(True,3),(2,3.0)]:
            with self.assertRaises(ValueError):
                combine(*args)

    def test_grid(self):
        reps=[F(p,q) for p,q in product(range(1,9),repeat=2)]
        yes=no=0
        for a,k in product(reps,repeat=2):
            ta,tk=tag(a),tag(k)
            if 1 in (ta,tk) or ta==tk:
                with self.assertRaises(ValueError):
                    combine(a,k)
                no+=1
                continue
            b=F(7,3)
            w=combine(a,k,b)
            s,d=w.square_sum_squared,w.double_rectangle_squared
            p,q,r=w.width_squares
            self.assertNotEqual(tag(s),1)
            self.assertNotEqual(tag(d),1)
            self.assertEqual(p*b,s)
            self.assertEqual(q*b,d)
            self.assertGreater(r,0)
            self.assertEqual(p-q,r)
            # Substitute T⁴ = S²+D²+2√(S²D²) formally.
            one,c,e=w.octic_coefficients
            self.assertEqual(one*((s+d)**2+4*s*d)+c*(s+d)+e,0)
            self.assertEqual(4*one*(s+d)+2*c,0)
            yes+=1
        self.assertEqual((yes,no),(2392,1704))
        print(f"Grid: {yes+no}; accepted={yes}; rejected={no}")
