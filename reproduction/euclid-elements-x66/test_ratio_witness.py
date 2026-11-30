from fractions import Fraction as F
import unittest

from ratio_witness import order,rescale

EXAMPLES=((25,24),(12,9),(8,6),(9,2),(2,1),(3,2))
SCALES=(F(1,7), F(3,2), F(4), F(1))


class BinomialOrderTests(unittest.TestCase):
    def test_six_examples(self):
        for expected,(A,B) in enumerate(EXAMPLES,1):
            with self.subTest(expected=expected):
                self.assertEqual(order(A,B),expected)
                self.assertEqual(order(*rescale(A,B,F(3,2))),expected)

    def test_controls(self):
        for A,B in ((8,2),(9,4),(3,3),(3,0),(2,3)):
            with self.subTest(A=A,B=B), self.assertRaises(ValueError):
                order(A,B)
        for k in (0,-1):
            with self.assertRaises(ValueError):
                rescale(9,2,k)
        for k in (True,"sqrt(2)",1.5):
            with self.assertRaises(TypeError):
                rescale(9,2,k)

    def test_irrational_control(self):
        # Multiply the two squared lengths by 2: length scale sqrt(2).
        self.assertEqual(order(9,2),4)
        self.assertEqual(order(18,4),5)
        self.assertEqual(F(2,9),F(4,18))
        self.assertEqual(F(9-2,9),F(18-4,18))

    def test_independent_grid(self):
        squares={n*n for n in range(65)}
        counts=[0]*6
        rejected=0
        for A in range(2,65):
            for B in range(1,A):
                if A*B in squares:
                    with self.assertRaises(ValueError):
                        order(A,B)
                    rejected+=1
                    continue
                # Independent integer square predicates, clearing the denominators.
                flags=(A in squares,B in squares)
                slot={(True,False):1,(False,True):2,(False,False):3}[flags]
                expected=slot if A*(A-B) in squares else slot+3
                counts[expected-1]+=1
                self.assertEqual(order(A,B),expected)
                for k in SCALES:
                    C,D=rescale(A,B,k)
                    self.assertEqual(C/A,D/B)
                    self.assertEqual(C/A,k*k)
                    self.assertEqual(order(C,D),expected)
        self.assertEqual((counts,rejected), ([26, 4, 24, 142, 276, 1486], 58))
