from fractions import Fraction as F
from math import gcd
import unittest
from ratio_witness import Witness,construct,from_polynomial


class SecondApotomeTests(unittest.TestCase):
    def test_worked_example_and_labels(self):
        w=construct(5,3,2)
        self.assertEqual(w,Witness(5,45,20,(3,2)))
        self.assertEqual(w.polynomial(),(1,10,-20))
        self.assertEqual(w.evaluate(-5,1),(0,0))
        self.assertEqual(w.evaluate(-5,-1),(0,0))
        self.assertEqual(from_polynomial(10,-20),w)
        self.assertEqual(construct(5,9,6),w)
        self.assertEqual(construct(F(15,2),3,2),Witness(F(15,2),F(405,4),45,(3,2)))

    def test_controls(self):
        for b,p,q,msg in [(5,5,3,"nonsquare"),(5,10,6,"nonsquare"),(5,3,3,"require"),
                           (5,2,3,"require"),(5,3,0,"require"),(0,3,2,"require")]:
            with self.subTest(b=b,p=p,q=q),self.assertRaisesRegex(ValueError,msg):
                construct(b,p,q)
        for c,e,msg in [(2,-2,"normalized"),(2,-3,"whole"),(-2,-2,"require"),(2,0,"require")]:
            with self.subTest(c=c,e=e),self.assertRaisesRegex(ValueError,msg):
                from_polynomial(c,e)
        for b,p,q in ((5.0,3,2),(5,F(3),2),(5,3,True)):
            with self.assertRaises(TypeError):
                construct(b,p,q)

    def test_independent_grid(self):
        squares={j*j for j in range(65)}
        reduced=set()
        yes=no=0
        for p in range(2,65):
            for q in range(1,p):
                d=p*p-q*q
                if d in squares:
                    with self.assertRaises(ValueError):
                        construct(1,p,q)
                    no+=1
                    continue
                yes+=1
                w=construct(1,p,q)
                g=gcd(p,q)
                self.assertEqual(w.canonical_labels,(p//g,q//g))
                self.assertEqual(w.whole_squared*d,p*p)
                self.assertEqual(w.gap_squared*d,q*q)
                self.assertGreater(w.whole_squared,1)
                self.assertEqual(w.evaluate(-1,1),(0,0))
                self.assertEqual(w.evaluate(-1,-1),(0,0))
                self.assertEqual(from_polynomial(*w.polynomial()[1:]),w)
                self.assertEqual(construct(1,2*p,2*q),w)
                self.assertEqual(construct(1,p//g,q//g),w)
                scaled=construct(F(3,2),p,q)
                self.assertEqual(scaled.whole_squared,F(9,4)*w.whole_squared)
                self.assertEqual(scaled.gap_squared,F(9,4)*w.gap_squared)
                reduced.add(w.canonical_labels)
        self.assertEqual((yes,no,len(reduced)),(1962,54,1241))
