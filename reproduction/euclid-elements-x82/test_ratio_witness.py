from fractions import Fraction as F
import unittest
from ratio_witness import Witness,construct,from_polynomial


class MinorAnnexTests(unittest.TestCase):
    def test_example_and_fractional_scaling(self):
        w=construct(3,F(1,2))
        self.assertEqual(w,Witness(3,F(1,2),7))
        self.assertEqual(w.polynomial_key(),(-6,7))
        self.assertEqual(w.ordered_component_squares(),(F(3,2),F(7,4)))
        self.assertEqual(w.evaluate(3,-2),(0,0))
        self.assertEqual(w.evaluate(3,2),(0,0))
        self.assertEqual(from_polynomial(-6,7),w)
        z=construct(F(27,4),F(81,32))
        self.assertEqual(z,Witness(F(27,4),F(81,32),F(567,16)))
        self.assertEqual(from_polynomial(*z.polynomial_key()),z)

    def test_controls(self):
        for S,P,msg in [(3,1,"medial"),(3,2,"incommensurable"),(2,1,"require"),
                        (3,0,"require"),(-3,F(1,2),"require")]:
            with self.subTest(S=S,P=P),self.assertRaisesRegex(ValueError,msg):
                construct(S,P)
        for b,d in ((6,7),(-6,9),(-6,5),(-6,1),(0,0)):
            with self.subTest(b=b,d=d),self.assertRaises(ValueError):
                from_polynomial(b,d)
        for val in (True,3.0,"3"):
            with self.assertRaises(TypeError):
                construct(val,F(1,2))

    def test_independent_grid(self):
        squares={i*i for i in range(9)}
        seen=set()
        yes=no=0
        for S in range(1,9):
            for E in range(1,S*S):
                D=S*S-E
                if E in squares or D in squares:
                    with self.assertRaises(ValueError):
                        construct(S,F(E,4))
                    no+=1
                    continue
                yes+=1
                w=construct(S,F(E,4))
                c,d=w.ordered_component_squares()
                self.assertGreater(c*c,d)
                self.assertEqual(2*c,S)
                self.assertEqual(c*c-d,F(E,4))
                self.assertEqual(w.evaluate(S,-2),(0,0))
                self.assertEqual(w.evaluate(S,2),(0,0))
                key=w.polynomial_key()
                self.assertEqual(key,(-2*S,D))
                self.assertNotIn(key,seen)
                seen.add(key)
                self.assertEqual(from_polynomial(*key),w)
        self.assertEqual((yes,no,len(seen)),(142,54,142))
