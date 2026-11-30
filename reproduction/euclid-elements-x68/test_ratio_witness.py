from fractions import Fraction as F
import unittest
from ratio_witness import Witness,construct,rescale

SCALES=(F(1,7), F(3,2), F(4), F(1))


class MajorTests(unittest.TestCase):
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

    def test_same_type_not_converse(self):
        a=construct(3,F(1,2))
        b=construct(3,F(3,2))
        self.assertEqual((a.square_sum,b.square_sum),(3,3))
        self.assertEqual((a.total_square_radicand,b.total_square_radicand),(2,6))
        # If 3+sqrt(6)=t(3+sqrt(2)) with rational t>0, squaring
        # sqrt(6)=3(t−1)+t*sqrt(2) forces radical coefficient 6t(t−1)=0.
        # The only positive candidate is 1; the remaining equation fails.
        t=F(1)
        self.assertNotEqual(a.total_square_radicand*t*t,b.total_square_radicand)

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
                for k in SCALES:
                    z=rescale(S,p,k)
                    self.assertEqual(z.square_sum/w.square_sum,k*k)
                    self.assertEqual(z.rectangle_squared/w.rectangle_squared,k**4)
                    self.assertEqual(z.square_gap_squared/w.square_gap_squared,k**4)
                    self.assertEqual(z.total_square_radicand,w.total_square_radicand*k**4)
        self.assertEqual((yes,no),(142,54))
