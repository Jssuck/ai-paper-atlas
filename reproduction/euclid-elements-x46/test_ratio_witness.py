from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,recover


class TestX46(TestCase):
    def test_examples(self):
        self.assertEqual(recover(1,2),Witness("X.40/X.46",F(2),F(1),F(1,4),
                                             (F(1),F(-2),F(-1)),(F(1),F(2),F(-1))))
        self.assertEqual(recover(4,18).kind,"X.37")
        self.assertEqual(recover(F(1,3),F(2,9)).product_of_squared_parts,F(1,36))

    def test_controls(self):
        with self.assertRaisesRegex(ValueError,"E must"):
            recover(1,4)
        for args in [(1,1),(2,3),(0,2),(-1,2),(1,-1),(True,1),(1,2.0)]:
            with self.assertRaises(ValueError):
                recover(*args)

    def test_grid(self):
        squares={i*i for i in range(1,65)}
        types={"X.40/X.46":0,"X.37":0,"rejected":0}
        for d in range(1,8):
            for e in range(d*d+1,65):
                if e in squares:
                    with self.assertRaises(ValueError):
                        recover(d,e)
                    types["rejected"]+=1
                    continue
                w=recover(d,e)
                delta=e-d*d
                expected="X.37" if e*delta in squares else "X.40/X.46"
                self.assertEqual(w.kind,expected)
                types[expected]+=1
                self.assertEqual(w.square_sum_squared,e)
                self.assertEqual(w.squared_parts_offset_radicand,delta)
                self.assertTrue(e>delta>0)
                self.assertEqual(w.product_of_squared_parts,F(e-delta,4))
                for offset,poly in [(d,w.sum_quartic),(-d,w.difference_quartic)]:
                    a,b,c=poly
                    for radical_sign in (-1,1):
                        self.assertEqual(a*(offset**2+e)+b*offset+c,0)
                        self.assertEqual(radical_sign*(2*a*offset+b),0)
                    # e>d² ensures positive radicals with +√e,
                    # while replacing √e by −√e makes both square coordinates negative.
                    self.assertGreater(e,offset**2)
        self.assertEqual(types,{"X.40/X.46":276,"X.37":4,"rejected":28})
        print(f"Grid: {sum(types.values())}; counts={types}")
