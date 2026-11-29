from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,forward,inverse


class TestX44(TestCase):
    def test_examples(self):
        self.assertEqual(forward(32,24),(56,3072))
        self.assertEqual(inverse(56,3072,F(2,3)),Witness((32,24),(2,18),(48,36)))
        self.assertEqual(inverse(*forward(F(32,49),F(24,49))).component_fourths,
                         (F(2,49),F(18,49)))

    def test_controls(self):
        for args in [(9,72),(10,64),(2,4),(2,3),(2,2),(0,1),(2,0),(3,2,0),(True,1),(2,3.0)]:
            with self.assertRaises(ValueError):
                inverse(*args)

    def test_grid(self):
        sq={n*n for n in range(1,65)}
        good=other=outside=0
        for e in range(2,65):
            for f in range(1,e):
                a,b=e+f,4*e*f
                if e in sq or f in sq or e*f in sq or e*(e-f) not in sq:
                    with self.assertRaises(ValueError):
                        inverse(a,b)
                    if all(n not in sq for n in (e,f,e*f)):
                        other+=1
                    else:
                        outside+=1
                    continue
                w=inverse(a,b,F(3,2))
                self.assertEqual(w.area_squares,(e,f))
                p,q=w.component_fourths
                self.assertGreater(p,0)
                self.assertGreater(q,p)
                self.assertEqual(16*p*q,f*f)
                self.assertEqual(p+q,F(2*e-f,2))
                self.assertEqual(tuple(x*F(3,2) for x in w.width_squares),(e,f))
                self.assertEqual(forward(e,f),(a,b))
                good+=1
        self.assertEqual((good,other,outside),(24,1486,506))
        print(f"Grid: {good+other+outside}; X.44={good}; X.41 controls={other}; outside={outside}")
