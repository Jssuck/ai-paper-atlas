from fractions import Fraction as F
import unittest
from ratio_witness import Breadth, construct, recover


class ThirdBinomialTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(construct(3,2),Breadth(F(32,3),F(8),F(1,2)))
        self.assertEqual(recover(F(32,3),8),(3,2))
        self.assertEqual(construct(F(3,2),F(1,2)),Breadth(F(25,12),F(2),F(1,5)))
        self.assertEqual(recover(F(25,12),2),(F(3,2),F(1,2)))

    def test_controls(self):
        for f,x,y,msg in [(construct,4,2,"square only"),(construct,3,4,"rectangle"),
                          (construct,2,8,"component lengths must be medial"),
                          (construct,1,2,"require"),(construct,3,0,"require"),
                          (recover,4,3,"both breadth"),(recover,3,1,"both breadth"),
                          (recover,50,32,"square only"),(recover,3,2,"excess"),
                          (recover,3,3,"require"),(recover,3,0,"require")]:
            with self.subTest(f=f.__name__,x=x,y=y),self.assertRaisesRegex(ValueError,msg):
                f(x,y)
        for f in (construct,recover):
            with self.assertRaises(TypeError):
                f(3.0,2)

    def test_forward_grid(self):
        squares={n*n for n in range(17)}
        yes=no=0
        for q in range(2,17):
            for m in range(1,17):
                if any(v in squares for v in (q,m,q*m)):
                    with self.assertRaises(ValueError):
                        construct(q,m)
                    no+=1
                    continue
                yes+=1
                w=construct(q,m)
                X,Y=m*q,F(m,q)
                self.assertEqual(w.large_squared,X+Y+2*m)
                self.assertEqual(w.large_squared*w.excess_to_large**2,X+Y-2*m)
                self.assertEqual(w.small_squared,4*m)
                self.assertEqual(recover(w.large_squared,w.small_squared),(q,m))
        self.assertEqual((yes,no), (128, 112))

    def test_inverse_grid(self):
        squares={j*j for j in range(65)}
        yes=no=0
        for D in range(2,65):
            for E in range(1,D):
                J=next((j for j in range(1,D) if j*j==D*(D-E)),None)
                if any(v in squares for v in (D,E,D*E)) or J is None:
                    with self.assertRaises(ValueError):
                        recover(D,E)
                    no+=1
                    continue
                yes+=1
                q,m=recover(D,E)
                self.assertEqual((q,m),(F(D+J,D-J),F(E,4)))
                self.assertEqual(construct(q,m),Breadth(F(D),F(E),F(J,D)))
        self.assertEqual((yes,no), (24,1992))
