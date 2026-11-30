from fractions import Fraction as F
from itertools import product
import unittest
from ratio_witness import Witness,construct,rescale

SCALES=(F(1,7),F(3,2),F(4),F(1))


class MedialToMedialTests(unittest.TestCase):
    def test_example_and_scale(self):
        w=construct(5,2)
        self.assertEqual(w,Witness(5,2,3,F(3,5)))
        self.assertEqual(w.polynomial(), (1,0,-14,0,9))
        for a,b in product((-1,1),repeat=2):
            self.assertEqual(w.evaluate_signs(a,b),(0,0))
        with self.assertRaises(ValueError):
            w.evaluate_signs(0,1)
        self.assertEqual(rescale(5,2,F(3,2)),
                         Witness(F(405,16),F(81,8),F(243,16),F(3,5)))

    def test_controls(self):
        for T,U,msg in [(8,2,"sum and doubled rectangle must be incommensurable"),
                        (2,F(3,2),"component squares"),(9,2,"both"),
                        (11,1,"both"),(5,5,"require"),(1,0,"require")]:
            with self.subTest(T=T,U=U),self.assertRaisesRegex(ValueError,msg):
                construct(T,U)
        for k in (0,-1):
            with self.assertRaises(ValueError):
                rescale(5,2,k)
        for k in (True,"sqrt(2)",1.5):
            with self.assertRaises(TypeError):
                rescale(5,2,k)

    def test_independent_grid(self):
        squares={j*j for j in range(65)}
        yes=no=0
        for T in range(2,65):
            for U in range(1,T):
                D=T-U
                if any(j in squares for j in (T,U,T*U,T*D)):
                    with self.assertRaises(ValueError):
                        construct(T,U)
                    no+=1
                    continue
                yes+=1
                w=construct(T,U)
                self.assertEqual(w,Witness(T,U,D,F(D,T)))
                self.assertGreater(T,U)
                for a,b in product((-1,1),repeat=2):
                    self.assertEqual(w.evaluate_signs(a,b),(0,0))
                for k in SCALES:
                    self.assertEqual(rescale(T,U,k),Witness(T*k**4,U*k**4,D*k**4,F(D,T)))
        self.assertEqual((yes,no),(1486,530))
