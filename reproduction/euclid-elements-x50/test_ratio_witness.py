from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct,recover


class TestX50(TestCase):
    def test_examples(self):
        w=Witness(F(8),F(6),F(2),(F(1),F(-28),F(4)))
        self.assertEqual(construct(16,12,4,2),w)
        self.assertEqual(construct(64,48,16,8),w)
        self.assertEqual(construct(*recover(8,6)),w)

    def test_controls(self):
        for args in [(8,6,2,1),(8,6,2,8),(8,6,2,6),(5,3,2,7),
                     (25,16,9,2),(8,6,3,7),(8,0,8,7),(8,6,2,2.0)]:
            with self.assertRaises(ValueError):
                construct(*args)

    def test_grid(self):
        squares={i*i for i in range(1,33)}
        yes=no=0
        for n in range(2,33):
            for a in range(1,n):
                b=n-a
                for d in range(1,33):
                    expected=n*b in squares and not any(q in squares for q in (n*a,d,d*n,d*a))
                    if not expected:
                        with self.assertRaises(ValueError):
                            construct(n,a,b,d)
                        no+=1
                        continue
                    w=construct(n,a,b,d)
                    x,y,z=w.greater_squared,w.lesser_squared,w.excess_squared
                    self.assertEqual((d*x,d*y,d*z),(n,a,b))
                    self.assertEqual(x-y,z)
                    self.assertEqual(construct(*recover(x,y)),w)
                    u,v,c=w.quartic
                    for sign in (-1,1):
                        self.assertEqual(u*((x+y)**2+4*x*y)+v*(x+y)+c,0)
                        self.assertEqual(sign*(2*u*(x+y)+v),0)
                    yes+=1
        self.assertEqual((yes,no),(467,15405))
        print(f"Grid: {yes+no} integer certificates; accepted={yes}; rejected={no}")
