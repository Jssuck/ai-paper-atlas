from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,combine


class TestX39(TestCase):
    def test_examples(self):
        self.assertEqual(combine(2,2),Witness("X.39",F(2),F(2),F(1),F(2),(F(1),F(-4),F(2))))
        self.assertEqual(combine(3,8),Witness("X.36",F(3),F(8),F(3,2),F(1),(F(1),F(-6),F(1))))
        self.assertEqual(combine(F(2,3),F(2,9)).component_radicand,F(2,9))

    def test_invalid(self):
        for args in [(2,1),(2,4),(2,5),(2,0),(-2,2),(2,-1),(2,2.0),(True,1)]:
            with self.assertRaises(ValueError):
                combine(*args)

    def test_grid(self):
        squares={j*j for j in range(1,9)}
        x39=x36=excluded=0
        for s in range(1,9):
            for d in range(1,s*s):
                if d in squares:
                    with self.assertRaises(ValueError):
                        combine(s,d)
                    excluded+=1
                    continue
                w=combine(s,d)
                target="X.36" if s*s-d in squares else "X.39"
                self.assertEqual(w.kind,target)
                self.assertEqual(w.component_center*2,s)
                self.assertLess(w.component_radicand,s*s)
                self.assertEqual(w.component_center**2-w.component_radicand/4,F(d,4))
                a,b,c=w.quartic_coefficients
                self.assertEqual(a*(s*s+d)+b*s+c,0)
                self.assertEqual(2*a*s+b,0)
                x39+=w.kind=="X.39"
                x36+=w.kind=="X.36"
        self.assertEqual((x39,x36,excluded),(142,26,28))
        print(f"Grid: {x39+x36+excluded}; X.39={x39}; X.36={x36}; rejected={excluded}")
