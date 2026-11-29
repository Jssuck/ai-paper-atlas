from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import forward,inverse


class TestX42(TestCase):
    def test_examples(self):
        self.assertEqual(forward(2,3),(F(5),F(24)))
        self.assertEqual(inverse(5,24),(F(2),F(3)))
        self.assertEqual(inverse(*forward(F(8,5),F(2,3))),(F(2,3),F(8,5)))

    def test_controls(self):
        for fn,args in [(forward,(2,8)),(forward,(2,2)),(forward,(0,2)),
                        (inverse,(2,2)),(inverse,(2,4)),(inverse,(2,5)),
                        (inverse,(3,4)),(inverse,(0,1)),(inverse,(1.0,1)),
                        (inverse,(True,1))]:
            with self.assertRaises(ValueError):
                fn(*args)

    def test_grid(self):
        squares={r*r for r in range(1,65)}
        certificates={}
        excluded=0
        for a in range(1,65):
            for b in range(a+1,65):
                if a*b in squares:
                    with self.assertRaises(ValueError):
                        forward(a,b)
                    excluded+=1
                    continue
                s,f=forward(a,b)
                self.assertEqual(forward(b,a),(s,f))
                # Independent fixed-sum integer divisor search.
                hits=[(p,int(s)-p) for p in range(1,int(s+1)//2)
                      if 4*p*(int(s)-p)==f]
                self.assertEqual(hits,[(a,b)])
                self.assertEqual(inverse(s,f),(a,b))
                self.assertNotIn((s,f),certificates)
                certificates[s,f]=(a,b)
        self.assertEqual((len(certificates),excluded),(1958,58))
        print(f"Grid: 2016 strict pairs; unique certificates={len(certificates)}; rejected={excluded}")
