from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,recover


class TestX47(TestCase):
    def test_examples(self):
        self.assertEqual(recover(9,18),Witness("X.41/X.47",(F(6),F(3)),F(9),F(72),(F(1),F(-18),F(9))))
        self.assertEqual(recover(56,768).kind,"X.38")
        self.assertEqual(recover(F(9,49),F(18,2401)).area_squares,(F(6,49),F(3,49)))

    def test_controls(self):
        for args in [(10,16),(1,1),(2,1),(3,1),(4,0),(0,1),(8,-1),
                     (9.0,18),(True,2),(11,18)]:
            with self.assertRaises(ValueError):
                recover(*args)

    def test_grid(self):
        squares={n*n for n in range(1,65)}
        target=control=out=0
        for e in range(2,65):
            for f in range(1,e):
                a,p=e+f,e*f
                if any(n in squares for n in (e,f,p)):
                    with self.assertRaises(ValueError):
                        recover(a,p)
                    out+=1
                    continue
                w=recover(a,p)
                self.assertEqual(w.area_squares,(e,f))
                expected="X.38" if e*(e-f) in squares else "X.41/X.47"
                self.assertEqual(w.kind,expected)
                self.assertGreater(w.fourth_center**2,w.fourth_radicand)
                self.assertEqual(w.fourth_center,a)
                self.assertEqual(w.fourth_radicand,4*p)
                c8,c4,c0=w.octic
                for s in (-2,2):
                    # Substitute A+s√P, separating rational and radical coefficients.
                    self.assertEqual(c8*(a*a+s*s*p)+c4*a+c0,0)
                    self.assertEqual(s*(2*c8*a+c4),0)
                control+=expected=="X.38"
                target+=expected=="X.41/X.47"
        self.assertEqual((target,control,out),(1486,24,506))
        print(f"Grid: 2016; X.41/X.47={target}; X.38={control}; outside={out}")
