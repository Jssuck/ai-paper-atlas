from fractions import Fraction as F
import unittest
from ratio_witness import Witness, construct, rescale

SCALES=(F(1,7),F(3,2),F(4),F(1))


class TwoMedialsTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(construct(11,2),Witness(11,2,3,F(3,11)))
        self.assertEqual(construct(44,2),Witness(44,2,36,F(9,11)))
        self.assertEqual(rescale(11,2,F(3,2)),
                         Witness(F(891,16),F(81,8),F(243,16),F(3,11)))

    def test_controls(self):
        for T,P,msg in [(32,2,"sum and rectangle must be incommensurable"),
                        (F(32,3),2,"component squares"),(9,2,"both"),
                        (11,1,"both"),(8,2,"require"),(1,0,"require")]:
            with self.subTest(T=T,P=P), self.assertRaisesRegex(ValueError,msg):
                construct(T,P)
        for k in (0,-1):
            with self.assertRaises(ValueError):
                rescale(11,2,k)
        for k in (True,"sqrt(2)",1.5):
            with self.assertRaises(TypeError):
                rescale(11,2,k)

    def test_same_type_not_converse(self):
        a,b=construct(11,2),construct(44,2)
        # For a rational multiple of the whole squares, the coefficient of
        # sqrt(11) calls for 2 while that of sqrt(2) calls for 1.
        self.assertEqual(b.square_sum_squared/a.square_sum_squared,4)
        self.assertEqual(b.rectangle_squared/a.rectangle_squared,1)
        self.assertNotEqual(b.square_sum_squared/a.square_sum_squared,
                            b.rectangle_squared/a.rectangle_squared)

    def test_independent_grid(self):
        squares={j*j for j in range(65)}
        yes=no=square_gap=0
        for T in range(2,65):
            for E in range(1,T):
                P,D=F(E,4),T-E
                if any(j in squares for j in (T,E,T*E,T*D)):
                    with self.assertRaises(ValueError):
                        construct(T,P)
                    no+=1
                    continue
                yes+=1
                square_gap+=D in squares
                w=construct(T,P)
                self.assertEqual(w.square_gap_squared,D)
                self.assertEqual((T-w.square_gap_squared)/4,w.rectangle_squared)
                for k in SCALES:
                    z=rescale(T,P,k)
                    self.assertEqual(z.square_sum_squared,w.square_sum_squared*k**4)
                    self.assertEqual(z.rectangle_squared,w.rectangle_squared*k**4)
                    self.assertEqual(z.square_gap_squared,w.square_gap_squared*k**4)
                    self.assertEqual(z.normalized_gap_squared,F(D,T))
        self.assertEqual((yes,no,square_gap),(1486, 530, 237))
