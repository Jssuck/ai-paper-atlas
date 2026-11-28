from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from ratio_witness import Witness,combine


class TestX36(TestCase):
    def test_examples(self):
        self.assertEqual(combine(2,3),Witness(F(5),F(24),(F(1),F(-10),F(1))))
        self.assertEqual(combine(F(2,3),F(8,5)),Witness(F(34,15),F(64,15),(F(1),F(-68,15),F(196,225))))
        self.assertEqual(combine(2,3),combine(3,2))
        self.assertEqual(combine(4,6),Witness(F(10),F(96),(F(1),F(-20),F(4))))

    def test_invalid(self):
        for args in [(2,8),(F(2,3),F(8,3)),(3,3),(0,1),(-1,1),(1,0),(True,1),(1,2.0)]:
            with self.assertRaises(ValueError):
                combine(*args)

    def test_grid(self):
        squares={i*i for i in range(1,65)}
        accepted=0
        for a,b in product(range(1,65),repeat=2):
            # Rational sqrt(integer) must be integer: generate all candidates.
            if a*b in squares:
                with self.assertRaises(ValueError):
                    combine(a,b)
                continue
            w=combine(a,b)
            one,linear,const=w.quartic_even_coefficients
            self.assertEqual(one,1)
            # Expand formally with z=S+sqrt(d), using the basis 1,sqrt(d).
            self.assertEqual(w.constant**2+w.radicand+linear*w.constant+const,0)
            self.assertEqual(2*w.constant+linear,0)
            self.assertEqual(w.constant,a+b)
            self.assertEqual(w.radicand,4*a*b)
            accepted+=1
        self.assertEqual(accepted,3916)
        print(f"Grid: 4096 ordered pairs; accepted={accepted}; square controls={4096-accepted}")
