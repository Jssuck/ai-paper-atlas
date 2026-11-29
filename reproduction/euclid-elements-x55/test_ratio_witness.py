from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct


class TestX55(TestCase):
    def test_examples(self):
        self.assertEqual(construct(2,F(2,3)),Witness(F(36,5),(F(1,5),F(5)),F(1,5),F(1)))
        self.assertEqual(construct(F(3,2),F(1,2)),Witness(F(3),(F(3,16),F(27,16)),F(1,3),F(3,4)))

    def test_controls(self):
        for args in [(2,F(3,5)),(2,1),(2,0),(2,-1),(0,F(2,3)),(True,F(2,3)),(2,0.5)]:
            with self.assertRaises(ValueError):
                construct(*args)

    def test_grid(self):
        yes=no=0
        squares={i*i for i in range(1,65)}
        s=F(5,3)
        for n in range(2,65):
            for m in range(1,n):
                gap=n*n-m*m
                if gap in squares:
                    with self.assertRaises(ValueError):
                        construct(s,F(m,n))
                    no+=1
                    continue
                w=construct(s,F(m,n))
                p,q=w.component_fourths
                self.assertEqual(gap*p,s*s*F((n-m)**2,4))
                self.assertEqual(gap*q,s*s*F((n+m)**2,4))
                self.assertEqual(p*q,w.component_rectangle**4)
                # Squared sum of the squared components is p+q+2√(pq).
                self.assertEqual(p+q+2*w.component_rectangle**2,w.larger_input_squared)
                self.assertEqual(w.smaller_over_larger_squared*(n+m),n-m)
                ratio=w.smaller_over_larger_squared
                self.assertFalse(ratio.numerator in squares and ratio.denominator in squares)
                self.assertEqual(2*w.component_rectangle,s)
                yes+=1
        self.assertEqual((yes,no),(1962,54))
        print(f"Grid: {yes+no} integer representatives; constructed={yes}; excluded={no}")
