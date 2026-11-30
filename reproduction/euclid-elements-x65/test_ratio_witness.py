from fractions import Fraction as F
import unittest

from ratio_witness import construct, recover


class SixthBinomialTests(unittest.TestCase):
    def test_examples_and_rational_scaling(self):
        w=recover(3,2)
        z=recover(F(3,4),F(1,2))
        self.assertEqual((w.sum_squared,w.difference_squared,w.rectangle_squared), (3,1,F(1,2)))
        self.assertEqual((w.ratio_rational_part,w.ratio_radical_radicand), (2,3))
        self.assertEqual((z.sum_squared,z.difference_squared,z.rectangle_squared), (F(3,4),F(1,4),F(1,8)))
        self.assertEqual((z.ratio_rational_part,z.ratio_radical_radicand), (2,3))

    def test_controls(self):
        for D,E,msg in [(4,3,"both input"),(3,1,"both input"),(50,32,"square only"),
                        (32,24,"excess"),(2,2,"require"),(2,3,"require"),
                        (3,0,"require"),(3,-1,"require"),(0,1,"require")]:
            with self.subTest(D=D,E=E), self.assertRaisesRegex(ValueError,msg):
                recover(D,E)
        for D in (True,2.0,"2"):
            with self.assertRaises(TypeError):
                recover(D,1)

    def test_bounded_independent_oracle(self):
        squares={k*k for k in range(65)}
        accepted=rejected=0
        for D in range(2,65):
            for E in range(1,D):
                delta=D-E
                if any(v in squares for v in (D,E,D*E,D*delta)):
                    with self.assertRaises(ValueError):
                        recover(D,E)
                    with self.assertRaises(ValueError):
                        construct(D,delta)
                    rejected += 1
                    continue
                accepted += 1
                w=recover(D,E)
                self.assertEqual(construct(D,delta),w)
                self.assertGreater(w.sum_squared,w.difference_squared)
                self.assertEqual(w.sum_squared,D)
                self.assertEqual(w.difference_squared,delta)
                self.assertEqual(4*w.rectangle_squared,D-delta)
                # Coefficient identities for exact rationalization:
                # (sqrt(D)-sqrt(delta)) * (r+s*sqrt(D*delta)) = sqrt(D)+sqrt(delta).
                r=w.ratio_rational_part
                s=F(2,E)
                self.assertEqual(w.ratio_radical_radicand,s*s*D*delta)
                self.assertEqual(r-s*delta,1)
                self.assertEqual(s*D-r,1)
        self.assertEqual((accepted,rejected), (1486,530))


    def test_forward_and_type_boundaries(self):
        self.assertEqual(construct(3,1),recover(3,2))
        self.assertEqual(construct(F(3,4),F(1,4)),recover(F(3,4),F(1,2)))
        for D,G,msg in [(4,1,"both be medial"),(3,2,"both be medial"),
                        (50,18,"sum and rectangle"),(32,8,"component squares"),
                        (2,0,"require"),(3,3,"require")]:
            with self.subTest(D=D,G=G),self.assertRaisesRegex(ValueError,msg):
                construct(D,G)
        with self.assertRaises(TypeError):
            construct(3.0,1)
