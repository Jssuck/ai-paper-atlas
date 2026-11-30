from fractions import Fraction as F
import unittest
from ratio_witness import Witness,construct,rescale

SCALES=(F(1,7), F(3,2), F(4), F(1))


class RationalPlusMedialTests(unittest.TestCase):
    def test_example_and_scaling(self):
        # D is itself a square, but D/T is not.
        self.assertEqual(construct(8,1),Witness(8,1,4,F(1,2)))
        self.assertEqual(rescale(8,1,F(3,2)),Witness(F(81,2),F(9,4),F(81,4),F(1,2)))

    def test_named_controls(self):
        for T,r,msg in [(F(25,4),1,"medial"),(F(16,3),1,"incommensurable"),
                        (9,1,"medial"),(4,1,"require"),(5,0,"require"),(9,-1,"require")]:
            with self.subTest(T=T,r=r), self.assertRaisesRegex(ValueError,msg):
                construct(T,r)
        for k in (0,-1):
            with self.assertRaises(ValueError):
                rescale(8,1,k)
        for k in (1.5,"sqrt(2)",True):
            with self.assertRaises(TypeError):
                rescale(8,1,k)

    def test_independent_grid(self):
        squares={i*i for i in range(65)}
        yes=no=square_gap=0
        for h in range(1,8):
            for T in range(h*h+1,65):
                r=F(h,2)
                D=T-h*h
                if T in squares or D*T in squares:
                    with self.assertRaises(ValueError):
                        construct(T,r)
                    no+=1
                    continue
                yes+=1
                square_gap+=D in squares
                w=construct(T,r)
                self.assertEqual(w.square_gap_squared,D)
                self.assertEqual((T-w.square_gap_squared)/4,w.rectangle**2)
                self.assertGreater(T,D)
                for k in SCALES:
                    z=rescale(T,r,k)
                    self.assertEqual(z.square_sum_squared/T,k**4)
                    self.assertEqual(z.rectangle/r,k*k)
                    self.assertEqual(z.square_gap_squared/D,k**4)
                    self.assertEqual(z.normalized_gap_squared,F(D,T))
        self.assertEqual((yes,no,square_gap), (276, 32, 39))
