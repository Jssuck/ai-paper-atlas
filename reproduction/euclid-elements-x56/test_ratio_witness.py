from fractions import Fraction as F
import unittest

from ratio_witness import construct, rational_root


class ThirdBinomialTests(unittest.TestCase):
    def test_worked_and_rescaling(self):
        w = construct(8, 6)
        self.assertEqual(tuple(vars(w).values()), (F(1,2), F(1,2), F(9,2), 3, F(3,2)))
        z = construct(F(8,9), F(2,3))
        self.assertEqual(z.larger_component_fourth, F(1,2))
        self.assertEqual(z.smaller_component_fourth, F(1,18))
        self.assertEqual(z.rectangle_squared, F(1,6))
        self.assertEqual(z.squared_component_ratio, 3)

    def test_named_controls(self):
        for a, b, msg in [(4,3,"both input"), (F(4,3),1,"both input"),
                          (50,18,"square only"), (3,2,"excess length"),
                          (6,6,"require"), (6,0,"require"), (2,3,"require")]:
            with self.subTest(a=a, b=b), self.assertRaisesRegex(ValueError, msg):
                construct(a, b)
        for a in (True, 2.0, "8"):
            with self.assertRaises(TypeError):
                construct(a, 1)

    def test_bounded_independent_oracle(self):
        squares = {i*i for i in range(65)}
        yes = no = 0
        for a in range(2, 65):
            for b in range(1, a):
                roots = [j for j in range(1, a) if j*j == a*(a-b)]
                oracle = bool(roots) and all(v not in squares for v in (a, b, a*b))
                if not oracle:
                    with self.assertRaises(ValueError):
                        construct(a, b)
                    no += 1
                    continue
                yes += 1
                j = roots[0]
                w = construct(a,b)
                p, q = w.larger_component_fourth, w.smaller_component_fourth
                self.assertEqual(w.excess_length_ratio, F(j,a))
                self.assertEqual(4*a*p, (a+j)**2)
                self.assertEqual(4*a*q, (a-j)**2)
                self.assertEqual(2*(p+q), 2*a-b)
                self.assertEqual(p*q, w.rectangle_squared**2)
                self.assertEqual(p/q, w.squared_component_ratio**2)
                for v in (p,q,w.squared_component_ratio,w.rectangle_squared):
                    self.assertIsNone(rational_root(v))
        self.assertEqual((yes,no), (24,1992))
