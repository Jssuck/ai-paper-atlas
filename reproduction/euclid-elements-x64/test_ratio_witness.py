from fractions import Fraction as F
import unittest

from ratio_witness import construct, recover


class FifthBinomialTests(unittest.TestCase):
    def test_examples_and_rational_scaling(self):
        w=recover(2,1)
        z=recover(F(1,2),F(1,2))
        self.assertEqual((w.sum_squared,w.difference_squared,w.rectangle), (2,1,F(1,2)))
        self.assertEqual((w.ratio_rational_part,w.ratio_radical_radicand), (3,8))
        self.assertEqual((z.sum_squared,z.difference_squared,z.rectangle), (F(1,2),F(1,4),F(1,4)))
        self.assertEqual((z.ratio_rational_part,z.ratio_radical_radicand), (3,8))

    def test_controls(self):
        for D,b,msg in [(9,1,"larger"),(12,3,"excess"),(9,3,"require"),
                        (8,3,"require"),(3,0,"require"),(3,-1,"require"),(0,1,"require")]:
            with self.subTest(D=D,b=b), self.assertRaisesRegex(ValueError,msg):
                recover(D,b)
        for D in (True,2.0,"2"):
            with self.assertRaises(TypeError):
                recover(D,1)

    def test_bounded_independent_oracle(self):
        squares={k*k for k in range(65)}
        accepted=rejected=0
        for D in range(2,65):
            for b in range(1,8):
                if b*b>=D:
                    continue
                delta=D-b*b
                # D*delta square iff delta/D square, tested here by a table.
                if D in squares or D*delta in squares:
                    with self.assertRaises(ValueError):
                        recover(D,b)
                    rejected += 1
                    continue
                accepted += 1
                w=recover(D,b)
                self.assertEqual(construct(D,delta),w)
                self.assertGreater(w.sum_squared,w.difference_squared)
                self.assertEqual(w.sum_squared,D)
                self.assertEqual(w.difference_squared,delta)
                self.assertEqual(4*w.rectangle*w.rectangle,D-delta)
                # Verify rational and radical parts of
                # (sqrt(D)-sqrt(delta)) * (r+s*sqrt(D*delta)) = sqrt(D)+sqrt(delta).
                r=w.ratio_rational_part
                s=F(2,b*b)
                self.assertEqual(w.ratio_radical_radicand,s*s*D*delta)
                self.assertEqual(r-s*delta,1)
                self.assertEqual(s*D-r,1)
        self.assertEqual((accepted,rejected), (276, 32))


    def test_forward_examples_and_exclusions(self):
        self.assertEqual(construct(2,1), recover(2,1))
        self.assertEqual(construct(F(1,2),F(1,4)),recover(F(1,2),F(1,2)))
        for D,G,msg in [(9,8,"medial"),(12,3,"incommensurable"),
                        (3,1,"rectangle"),(9,0,"require"),(2,3,"require")]:
            with self.subTest(D=D,G=G),self.assertRaisesRegex(ValueError,msg):
                construct(D,G)
        with self.assertRaises(TypeError):
            construct(2.0,1)
