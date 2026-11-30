from fractions import Fraction as F
import unittest
from ratio_witness import Breadth, construct, recover


class SecondBinomialTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(construct(2,2), Breadth(F(18),F(4),F(1,3)))
        self.assertEqual(recover(18,4),(2,2))
        self.assertEqual(construct(F(3,2),F(1,2)), Breadth(F(25,24),F(1),F(1,5)))
        self.assertEqual(recover(F(25,24),1),(F(3,2),F(1,2)))

    def test_controls(self):
        for f,x,y,msg in [(construct,4,1,"square only"),(construct,1,1,"require"),
                          (construct,2,0,"require"),(recover,2,1,"excess"),
                          (recover,9,2,"large"),(recover,9,3,"require"),
                          (recover,9,0,"require")]:
            with self.subTest(f=f.__name__,x=x,y=y), self.assertRaisesRegex(ValueError,msg):
                f(x,y)
        for f in construct,recover:
            with self.assertRaises(TypeError):
                f(4.0,1)

    def test_forward_grid(self):
        intsquares={j*j for j in range(17)}
        yes=no=0
        for m in range(2,17):
            for n in range(1,m):
                for r in range(1,5):
                    k=F(m,n)
                    if m*n in intsquares:
                        with self.assertRaises(ValueError):
                            construct(k,r)
                        no+=1
                        continue
                    yes+=1
                    w=construct(k,r)
                    X,Y=r*r*k,r*r/k
                    self.assertEqual(w.large_squared,X+Y+2*r*r)
                    self.assertEqual(w.large_squared*w.excess_to_large**2,X+Y-2*r*r)
                    self.assertEqual(w.small,2*r)
                    self.assertEqual(recover(w.large_squared,w.small),(k,r))
        self.assertEqual((yes,no),(448, 32))

    def test_inverse_grid(self):
        squares={j*j for j in range(65)}
        yes=no=0
        for b in range(1,8):
            for D in range(b*b+1,65):
                # Integer J²=D(D−b²) is an independent test of the excess ratio.
                J2=D*(D-b*b)
                J=next((j for j in range(1,D) if j*j==J2),None)
                if D in squares or J is None:
                    with self.assertRaises(ValueError):
                        recover(D,b)
                    no+=1
                    continue
                yes+=1
                k,r=recover(D,b)
                self.assertEqual(k,F(D+J,D-J))
                self.assertEqual(r,F(b,2))
                self.assertEqual(construct(k,r),Breadth(F(D),F(b),F(J,D)))
        self.assertEqual((yes,no),(4, 304))
