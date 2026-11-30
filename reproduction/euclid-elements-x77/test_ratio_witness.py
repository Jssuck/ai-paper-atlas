from fractions import Fraction as F
import unittest
from ratio_witness import Witness,construct,rescale

SCALES=(F(1,7),F(3,2),F(4),F(1))


class RationalToMedialTests(unittest.TestCase):
    def test_example_and_scale(self):
        w=construct(5,1)
        self.assertEqual(w,Witness(5,1,4,F(4,5)))
        self.assertEqual(w.polynomial(),(1,2,-4))
        self.assertEqual(w.evaluate(-1,1),(0,0))
        self.assertEqual(w.evaluate(-1,-1),(0,0))
        self.assertNotEqual(w.evaluate(1,1),(0,0))
        self.assertEqual(rescale(5,1,F(3,2)),Witness(F(405,16),F(9,4),F(81,4),F(4,5)))

    def test_controls(self):
        for T,q,msg in [(9,2,"medial"),(F(4,3),1,"incommensurable"),
                        (1,1,"require"),(1,2,"require"),(5,0,"require")]:
            with self.subTest(T=T,q=q),self.assertRaisesRegex(ValueError,msg):
                construct(T,q)
        for k in (-1,0):
            with self.assertRaises(ValueError):
                rescale(5,1,k)
        for k in (True,1.5,"3/2"):
            with self.assertRaises(TypeError):
                rescale(5,1,k)

    def test_independent_grid(self):
        squares={i*i for i in range(65)}
        yes=no=square_gap=0
        for q in range(1,8):
            for T in range(q*q+1,65):
                D=T-q*q
                if T in squares or T*D in squares:
                    with self.assertRaises(ValueError):
                        construct(T,q)
                    no+=1
                    continue
                yes+=1
                square_gap+=D in squares
                w=construct(T,q)
                self.assertEqual(w,Witness(T,q,D,F(D,T)))
                self.assertGreater(T,q*q)
                self.assertEqual(w.evaluate(-q,1),(0,0))
                self.assertEqual(w.evaluate(-q,-1),(0,0))
                for k in SCALES:
                    self.assertEqual(rescale(T,q,k),Witness(T*k**4,q*k*k,D*k**4,F(D,T)))
        self.assertEqual((yes,no,square_gap),(276,32,39))
