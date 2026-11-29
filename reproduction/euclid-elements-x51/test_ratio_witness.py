from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct,recover


class TestX51(TestCase):
    def test_examples(self):
        w=Witness(F(2),F(8,5),F(12,5),(F(1),F(-4),F(12,5)))
        self.assertEqual(construct(5,2,3,2),w)
        self.assertEqual(construct(15,6,9,2),w)
        self.assertEqual(recover(4,F(8,5)),(5,2,3,F(2)))
        self.assertEqual(construct(2,1,1,F(3,2)).smaller_squared,F(9,8))

    def test_controls(self):
        for args in [(4,3,1,2),(4,1,3,2),(25,9,16,2),(4,3,1,0),
                     (5,2,3,-1),(5,2,3,2.0),(5,0,5,2),(5,5,0,2),
                     (5,2,2,2),(True,1,1,1)]:
            with self.assertRaises(ValueError):
                construct(*args)
        for args in [(2,1),(4,1),(4,3),(4,0),(4,4),(4,5),(1.0,0)]:
            with self.assertRaises(ValueError):
                recover(*args)

    def test_grid(self):
        squares={i*i for i in range(1,65)}
        yes=no=0
        for n in range(2,65):
            for a in range(1,n):
                b=n-a
                r=F(5,3)
                if n*a in squares or n*b in squares:
                    with self.assertRaises(ValueError):
                        construct(n,a,b,r)
                    no+=1
                    continue
                w=construct(n,a,b,r)
                self.assertEqual(n*w.smaller_squared,a*r*r)
                self.assertEqual(n*w.excess_squared,b*r*r)
                self.assertEqual(w.smaller_squared+w.excess_squared,r*r)
                self.assertEqual(construct(*recover(r*r,w.smaller_squared)),w)
                # Formally substitute r±sqrt(x) into the same quadratic.
                c2,c1,c0=w.sum_polynomial
                self.assertEqual(c2*(r*r+w.smaller_squared)+c1*r+c0,0)
                for sign in (-1,1):
                    self.assertEqual(sign*(2*c2*r+c1),0)
                self.assertGreater(r*r,w.smaller_squared)
                yes+=1
        self.assertEqual((yes,no),(1904,112))
        print(f"Grid: {yes+no} ordered inputs; accepted={yes}; rejected={no}")
