from fractions import Fraction as F
import unittest

from ratio_witness import construct


class FourthBinomialTests(unittest.TestCase):
    def test_main_and_fraction(self):
        w = construct(3,2)
        self.assertEqual((w.center,w.offset_squared),(F(3,2),F(7,4)))
        self.assertEqual((w.square_sum,w.rectangle_squared),(3,F(1,2)))
        z = construct(F(3,2),F(1,2))
        self.assertEqual((z.center,z.offset_squared,z.rectangle_squared),(F(3,4),F(7,16),F(1,8)))

    def test_controls(self):
        for a,E,msg in [(5,24,"excess"),(3,4,"smaller"),(3,9,"require"),
                         (3,0,"require"),(0,2,"require"),(-3,2,"require"),(1,2,"require")]:
            with self.subTest(a=a,E=E), self.assertRaisesRegex(ValueError,msg):
                construct(a,E)
        for a in (True,3.0,"3"):
            with self.assertRaises(TypeError):
                construct(a,2)

    def test_bounded_independent_oracle(self):
        integer_squares = {k*k for k in range(9)}
        valid = rejected = 0
        for a in range(1,9):
            for E in range(1,a*a):
                expected = E not in integer_squares and a*a-E not in integer_squares
                if not expected:
                    with self.assertRaises(ValueError):
                        construct(a,E)
                    rejected += 1
                    continue
                valid += 1
                w = construct(a,E)
                self.assertGreater(w.center*w.center,w.offset_squared)
                self.assertEqual(2*w.center,w.square_sum)
                self.assertEqual(w.square_sum,a)
                self.assertEqual(w.center*w.center-w.offset_squared,w.rectangle_squared)
                self.assertEqual(w.total_square_rational_part,a)
                self.assertEqual(4*w.rectangle_squared,w.total_square_radical_radicand)
                self.assertEqual(w.total_square_radical_radicand,E)
                # Both formal conjugates satisfy z²−az+E/4; radical coefficient cancels.
                self.assertEqual(2*w.center-a,0)
                self.assertEqual(w.center*w.center+w.offset_squared-a*w.center+F(E,4),0)
        self.assertEqual((valid,rejected), (142, 54))
