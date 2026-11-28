from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from ratio_witness import Witness,combine


class TestX37(TestCase):
    def test_examples(self):
        self.assertEqual(combine(1,2),Witness(F(1,2),F(2),F(9,2),F(2),(F(1),F(-4),F(-1,2))))
        self.assertEqual(combine(F(2,3),F(3,2)),
                         Witness(F(8,27),F(2,3),F(50,27),F(4,3),(F(1),F(-8,3),F(-2,27))))
        w,v=combine(3,F(2,5)),combine(3,F(5,2))
        self.assertEqual((w.x_fourth,w.y_fourth),(v.y_fourth,v.x_fourth))
        self.assertEqual(w.quartic_even_coefficients,v.quartic_even_coefficients)

    def test_invalid(self):
        for args in [(2,4),(1,F(9,16)),(1,1),(0,2),(2,0),(1,-2),(True,2),(1,2.0)]:
            with self.assertRaises(ValueError):
                combine(*args)

    def test_grid(self):
        accepted=0
        roots={n*n for n in range(1,65)}
        for m,n in product(range(1,65),repeat=2):
            k=F(m,n)
            r=F(2,3)
            if m*n in roots:
                with self.assertRaises(ValueError):
                    combine(r,k)
                continue
            w=combine(r,k)
            # Construct the two fourth powers independently via a shared
            # fourth-power multiplier lambda so their product equals r^4.
            scale=r*r/(m*n)
            self.assertEqual((w.x_fourth,w.y_fourth),(n*n*scale,m*m*scale))
            self.assertEqual(w.x_fourth*w.y_fourth,r**4)
            self.assertEqual(w.square_sum_squared,(m+n)**2*scale)
            one,b,c=w.quartic_even_coefficients
            for sign in (-1,1):
                d,s=w.double_rectangle,w.square_sum_squared
                self.assertEqual(one*(d*d+s)+b*d+c,0)
                self.assertEqual(sign*(2*one*d+b),0)
            self.assertLess(w.double_rectangle**2,w.square_sum_squared)
            accepted+=1
        self.assertEqual(accepted,3916)
        print(f"Grid: 4096 ordered ratio representatives; accepted={accepted}; square controls={4096-accepted}")
