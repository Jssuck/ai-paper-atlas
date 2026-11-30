from fractions import Fraction as F
from math import gcd
import unittest
from ratio_witness import Witness,construct,from_polynomial


class FirstApotomeConstructionTests(unittest.TestCase):
    def test_worked_example_and_labels(self):
        w=construct(3,3,2)
        self.assertEqual(w,Witness(F(3),F(5),F(4),(3,2)))
        self.assertEqual(w.polynomial(),(1,-6,4))
        self.assertEqual(w.evaluate(3,-1),(0,0))
        self.assertEqual(w.evaluate(3,1),(0,0))
        self.assertEqual(from_polynomial(-6,4),w)
        self.assertEqual(construct(3,9,6),w)
        self.assertEqual(construct(F(9,2),3,2),Witness(F(9,2),F(45,4),F(9),(3,2)))

    def test_controls(self):
        for L,p,q,msg in [(3,5,3,"nonsquare"),(3,10,6,"nonsquare"),(3,3,3,"require"),
                           (3,2,3,"require"),(3,3,0,"require"),(0,3,2,"require")]:
            with self.subTest(L=L,p=p,q=q),self.assertRaisesRegex(ValueError,msg):
                construct(L,p,q)
        for b,c in ((6,4),(-6,9),(-6,0),(-6,2),(-10,9)):
            with self.subTest(b=b,c=c),self.assertRaises(ValueError):
                from_polynomial(b,c)
        for L,p,q in ((3.0,3,2),(3,F(3),2),(3,3,True)):
            with self.assertRaises(TypeError):
                construct(L,p,q)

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
                self.assertEqual(w.removed_squared*p*p,d)
                self.assertEqual(w.gap_squared*p*p,q*q)
                self.assertLess(w.removed_squared,1)
                self.assertEqual(w.evaluate(1,-1),(0,0))
                self.assertEqual(from_polynomial(*w.polynomial()[1:]),w)
                self.assertEqual(construct(1,2*p,2*q),w)
                self.assertEqual(construct(1,p//g,q//g),w)
                scaled=construct(F(3,2),p,q)
                self.assertEqual(scaled.removed_squared,F(9,4)*w.removed_squared)
                self.assertEqual(scaled.gap_squared,F(9,4)*w.gap_squared)
                reduced.add(w.canonical_labels)
        self.assertEqual((yes,no,len(reduced)),(1962, 54, 1241))
