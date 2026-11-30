from fractions import Fraction as F
import unittest
from ratio_witness import Witness,construct,rescale

SCALES=(F(1,7), F(3,2), F(4), F(1))


class MinorTests(unittest.TestCase):
    def test_example_and_scaling(self):
        self.assertEqual(construct(3,F(1,2)),Witness(F(3),F(1,2),F(7)))
        self.assertEqual(rescale(3,F(1,2),F(3,2)),Witness(F(27,4),F(81,32),F(567,16)))

    def test_named_controls(self):
        for S,p,msg in [(3,1,"medial"),(3,2,"incommensurable"),(2,1,"require"),
                        (3,0,"require"),(-3,F(1,2),"require")]:
            with self.subTest(S=S,p=p),self.assertRaisesRegex(ValueError,msg):
                construct(S,p)
        for k in (0,-1):
            with self.assertRaises(ValueError):
                rescale(3,F(1,2),k)
        for k in (1.5,"sqrt(2)",True):
            with self.assertRaises(TypeError):
                rescale(3,F(1,2),k)

    def test_exact_branches(self):
        w=construct(3,F(1,2))
        self.assertEqual(w.polynomial(),(1,-6,7))
        self.assertEqual(w.evaluate(3,-2),(0,0))
        self.assertEqual(w.evaluate(3,2),(0,0))
        self.assertNotEqual(w.evaluate(3,0),(0,0))

    def test_independent_grid(self):
        squares={i*i for i in range(9)}
        yes=no=0
        for S in range(1,9):
            for E in range(1,S*S):
                p=F(E,4)
                if E in squares or S*S-E in squares:
                    with self.assertRaises(ValueError):
                        construct(S,p)
                    no+=1
                    continue
                yes+=1
                w=construct(S,p)
                self.assertEqual(w.square_gap_squared,S*S-E)
                self.assertGreater(S*S,4*p)
                self.assertEqual(w.evaluate(S,-2),(0,0))
                self.assertEqual(w.evaluate(S,2),(0,0))
                for k in SCALES:
                    z=rescale(S,p,k)
                    self.assertEqual(z.square_sum/w.square_sum,k*k)
                    self.assertEqual(z.rectangle_squared/w.rectangle_squared,k**4)
                    self.assertEqual(z.square_gap_squared/w.square_gap_squared,k**4)
                    self.assertEqual(z.evaluate(z.square_sum,-2),(0,0))
        self.assertEqual((yes,no),(142,54))
