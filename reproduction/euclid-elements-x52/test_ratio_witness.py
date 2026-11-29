from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct,recover


class TestX52(TestCase):
    def test_examples(self):
        w=Witness(F(2),F(10),F(6),(F(1),F(-4),F(-6)),(F(1),F(4),F(-6)))
        self.assertEqual(construct(5,2,3,2),w)
        self.assertEqual(construct(15,6,9,2),w)
        self.assertEqual(recover(10,4),(5,2,3,F(2)))
        self.assertEqual(construct(2,1,1,F(3,2)).larger_squared,F(9,2))

    def test_controls(self):
        for args in [(4,3,1,2),(4,1,3,2),(25,9,16,2),(5,2,2,2),
                     (5,0,5,2),(5,2,3,0),(5,2,3,-1),(5,2,3,2.0)]:
            with self.assertRaises(ValueError):
                construct(*args)
        for args in [(4,2),(4,4),(4,5),(4,0),(4,1),(1.0,0)]:
            with self.assertRaises(ValueError):
                recover(*args)

    def test_grid(self):
        squares={v*v for v in range(1,65)}
        yes=no=0
        for n in range(2,65):
            for a in range(1,n):
                b=n-a
                if n*a in squares or n*b in squares:
                    with self.assertRaises(ValueError):
                        construct(n,a,b,1)
                    no+=1
                    continue
                s=F(3,2)
                w=construct(n,a,b,s)
                self.assertEqual(a*w.larger_squared,n*s*s)
                self.assertEqual(w.larger_squared-s*s,w.excess_squared)
                self.assertEqual(construct(*recover(w.larger_squared,s*s)),w)
                for center,poly in [(s,w.sum_quadratic),(-s,w.difference_quadratic)]:
                    u,v,c=poly
                    self.assertEqual(u*(center*center+w.larger_squared)+v*center+c,0)
                    for sign in (-1,1):
                        self.assertEqual(sign*(2*u*center+v),0)
                    self.assertLess(center*center,w.larger_squared)
                yes+=1
        self.assertEqual((yes,no),(1904,112))
        print(f"Grid: {yes+no} ordered inputs; accepted={yes}; rejected={no}")
