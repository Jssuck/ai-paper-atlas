from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,recover


class TestX45(TestCase):
    def test_examples(self):
        self.assertEqual(recover(2,2),Witness(F(1),F(1,2),F(1,2),(F(1),F(-4),F(2))))
        self.assertEqual(recover(F(2,3),F(2,9)),
                         Witness(F(1,3),F(1,18),F(1,18),(F(1),F(-4,3),F(2,9))))

    def test_controls(self):
        with self.assertRaisesRegex(ValueError,"X.36"):
            recover(3,8)
        with self.assertRaisesRegex(ValueError,"F must"):
            recover(2,1)
        for args in [(2,4),(2,5),(0,1),(-2,2),(1,0),(1,-1),(True,1),(2,2.0)]:
            with self.assertRaises(ValueError):
                recover(*args)

    def test_grid(self):
        sq={i*i for i in range(1,9)}
        good=x36=rational=0
        for s in range(1,9):
            for f in range(1,s*s):
                if f in sq or s*s-f in sq:
                    with self.assertRaises(ValueError):
                        recover(s,f)
                    rational+=f in sq
                    x36+=f not in sq
                    continue
                w=recover(s,f)
                self.assertEqual(2*w.component_center,s)
                self.assertGreater(w.component_center**2,w.component_offset_squared)
                self.assertEqual(w.component_center**2-w.component_offset_squared,w.rectangle_squared)
                self.assertEqual(4*w.rectangle_squared,f)
                a,b,c=w.total_quartic
                # Substitute the formal radical branch S+√F.
                self.assertEqual(a*(s*s+f)+b*s+c,0)
                self.assertEqual(2*a*s+b,0)
                good+=1
        self.assertEqual((good,x36,rational),(142,26,28))
        print(f"Grid: {good+x36+rational}; recovered={good}; X.36 controls={x36}; square F={rational}")
