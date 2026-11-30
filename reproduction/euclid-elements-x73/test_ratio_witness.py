from fractions import Fraction as F
import unittest
from ratio_witness import Witness,construct,rescale

SCALES=(F(1,7),F(3,2),F(4),F(1))


class ApotomeTests(unittest.TestCase):
    def test_named_examples(self):
        w=construct(2,1)
        self.assertEqual(w,Witness(3,2,1))
        self.assertEqual(w.coefficients(),(1,-6,1))
        self.assertEqual(w.evaluate(3,-2),(0,0))
        self.assertEqual(w.evaluate(3,2),(0,0))
        self.assertEqual(rescale(2,1,F(3,2)),Witness(F(27,4),F(81,8),F(81,16)))
        self.assertEqual(construct(F(8,9),F(4,9)),Witness(F(4,3),F(32,81),F(16,81)))

    def test_controls(self):
        for A,B,msg in [(9,4,"square only"),(3,3,"require"),(2,3,"require"),
                        (-3,-4,"require"),(3,0,"require")]:
            with self.subTest(A=A,B=B),self.assertRaisesRegex(ValueError,msg):
                construct(A,B)
        for val in (True,"3",3.0):
            with self.assertRaises(TypeError):
                construct(val,2)
        for k in (-1,0):
            with self.assertRaises(ValueError):
                rescale(2,1,k)

    def test_independent_grid(self):
        squares={j*j for j in range(65)}
        yes=no=0
        for A in range(2,65):
            for B in range(1,A):
                if A*B in squares:
                    with self.assertRaises(ValueError):
                        construct(A,B)
                    no+=1
                    continue
                yes+=1
                w=construct(A,B)
                self.assertGreater(w.S*w.S,4*w.P)
                self.assertEqual((w.S*w.S-4*w.P,0),(w.constant,0))
                for sign in (-2,2):
                    self.assertEqual(w.evaluate(w.S,sign),(0,0))
                for k in SCALES:
                    y=rescale(A,B,k)
                    self.assertEqual(y.S,w.S*k*k)
                    self.assertEqual(y.P,w.P*k**4)
                    self.assertEqual(y.constant,w.constant*k**4)
        self.assertEqual((yes,no),(1958,58))
