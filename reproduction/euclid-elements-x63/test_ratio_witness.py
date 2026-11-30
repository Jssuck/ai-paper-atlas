from fractions import Fraction as F
import unittest

from ratio_witness import construct, recover


class FourthBinomialTests(unittest.TestCase):
    def test_main_and_fraction(self):
        w = recover(3,2)
        self.assertEqual((w.center,w.offset_squared),(F(3,2),F(7,4)))
        self.assertEqual((w.square_sum,w.rectangle_squared),(3,F(1,2)))
        z = recover(F(3,2),F(1,2))
        self.assertEqual((z.center,z.offset_squared,z.rectangle_squared),(F(3,4),F(7,16),F(1,8)))

    def test_controls(self):
        for a,E,msg in [(5,24,"excess"),(3,5,"excess"),(3,4,"smaller"),(3,9,"require"),
                         (3,0,"require"),(0,2,"require"),(-3,2,"require"),(1,2,"require")]:
            with self.subTest(a=a,E=E), self.assertRaisesRegex(ValueError,msg):
                recover(a,E)
        for a in (True,3.0,"3"):
            with self.assertRaises(TypeError):
                recover(a,2)

    def test_bounded_independent_oracle(self):
        integer_squares = {k*k for k in range(9)}
        valid = rejected = 0
        for a in range(1,9):
            for E in range(1,a*a):
                expected = E not in integer_squares and a*a-E not in integer_squares
                if not expected:
                    with self.assertRaises(ValueError):
                        recover(a,E)
                    rejected += 1
                    continue
                valid += 1
                w = recover(a,E)
                self.assertEqual(construct(a,a*a-E),w)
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


    def test_forward_controls_and_examples(self):
        self.assertEqual(construct(3,7),recover(3,2))
        self.assertEqual(construct(3,6),recover(3,3))
        self.assertEqual(construct(F(3,2),F(7,4)),recover(F(3,2),F(1,2)))
        for a,D,msg in [(3,5,"rectangle"),(3,1,"incommensurable"),(3,0,"require"),(3,9,"require")]:
            with self.subTest(a=a,D=D), self.assertRaisesRegex(ValueError,msg):
                construct(a,D)
