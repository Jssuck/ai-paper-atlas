from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,classify,cut_difference


class TestX41(TestCase):
    def test_examples(self):
        self.assertEqual(classify(6,3),Witness("X.41",F(9),F(72),(F(1),F(-18),F(9))))
        self.assertEqual(classify(32,24),Witness("X.38",F(56),F(3072),(F(1),F(-112),F(64))))
        self.assertEqual(classify(F(6,49),F(3,49)).kind,"X.41")

    def test_invalid(self):
        for pair in [(8,2),(9,2),(8,1),(2,2),(2,3),(2,0),(2,-1),(2.0,1),(True,1)]:
            with self.assertRaises(ValueError):
                classify(*pair)

    def test_grid(self):
        sq={n*n for n in range(1,65)}
        x41=x38=rejected=0
        for e in range(2,65):
            for f in range(1,e):
                if e in sq or f in sq or e*f in sq:
                    with self.assertRaises(ValueError):
                        classify(e,f)
                    rejected+=1
                    continue
                w=classify(e,f)
                self.assertEqual(w.kind,"X.38" if e*(e-f) in sq else "X.41")
                m,r=w.fourth_center,w.fourth_radical_squared
                self.assertGreater(m*m,r)
                a,b,c=w.octic_coefficients
                for sign in (-1,1):
                    self.assertEqual(a*(m*m+r)+b*m+c,0)
                    self.assertEqual(sign*(2*a*m+b),0)
                x41+=w.kind=="X.41"
                x38+=w.kind=="X.38"
        self.assertEqual((x41,x38,rejected),(1486,24,506))
        print(f"Area grid: 2016; X.41={x41}; X.38={x38}; rejected={rejected}")

    def test_lemma(self):
        self.assertEqual(cut_difference(10,7,5),8)
        self.assertEqual(cut_difference(10,5,7),-8)
        self.assertEqual(cut_difference(10,7,3),0)
        n=0
        for length in range(2,17):
            for i in range(1,2*length):
                for j in range(1,2*length):
                    c,d=F(i,2),F(j,2)
                    expected=c*c+(length-c)**2-d*d-(length-d)**2
                    self.assertEqual(cut_difference(length,c,d),expected)
                    if c>d and c+d>length:
                        self.assertGreater(expected,0)
                    n+=1
        self.assertEqual(n,5455)
        print(f"Cut grid: {n} ordered internal-cut pairs")
        with self.assertRaises(ValueError):
            cut_difference(10,10,5)
