from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,combine


class TestX40(TestCase):
    def test_examples(self):
        self.assertEqual(combine(1,2),Witness("X.40",F(2),F(1),F(-1),(F(1),F(-2),F(-1)),(F(1),F(2),F(-1))))
        self.assertEqual(combine(4,18),Witness("X.37",F(18),F(4),F(-4),(F(1),F(-8),F(-2)),(F(1),F(8),F(-2))))
        self.assertEqual(combine(F(1,3),F(2,9)).kind,"X.40")

    def test_invalid(self):
        for args in [(1,4),(1,1),(2,3),(0,2),(-1,2),(1,0),(1,2.0),(True,2)]:
            with self.assertRaises(ValueError):
                combine(*args)

    def test_grid(self):
        squares={j*j for j in range(1,65)}
        x40=x37=excluded=0
        for d in range(1,8):
            for e in range(d*d+1,65):
                if e in squares:
                    with self.assertRaises(ValueError):
                        combine(d,e)
                    excluded+=1
                    continue
                w=combine(d,e)
                self.assertEqual(w.kind,"X.37" if e*(e-d*d) in squares else "X.40")
                self.assertGreater(w.radicand,w.difference_square_offset**2)
                for offset,poly in [(w.sum_square_offset,w.sum_quartic),
                                    (w.difference_square_offset,w.difference_quartic)]:
                    a,b,c=poly
                    # Substitute z=T²=√e+offset in a*z²+b*z+c.
                    self.assertEqual(a*(offset*offset+e)+b*offset+c,0)
                    self.assertEqual(2*a*offset+b,0)
                x40+=w.kind=="X.40"
                x37+=w.kind=="X.37"
        self.assertEqual((x40,x37,excluded),(276,4,28))
        print(f"Grid: {x40+x37+excluded}; X.40={x40}; X.37={x37}; rejected={excluded}")
