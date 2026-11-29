from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct,recover


class TestX53(TestCase):
    def test_examples(self):
        w=Witness(F(5,7),F(2,7),F(3,7),(F(1),F(-2),F(9,49)))
        self.assertEqual(construct(5,2,3,7),w)
        self.assertEqual(construct(20,8,12,28),w)
        self.assertEqual(construct(*recover(F(5,7),F(2,7))),w)

    def test_controls(self):
        for args in [(8,6,2,7),(8,2,6,7),(5,2,3,1),(5,2,3,5),
                     (5,2,3,2),(5,2,2,7),(5,0,5,7),(5,2,3,7.0)]:
            with self.assertRaises(ValueError):
                construct(*args)

    def test_appendix(self):
        count=0
        for i in range(1,17):
            for j in range(1,17):
                a,b=F(i,3),F(j,5)
                for x,y in [(a,b),(a+b,b)]:
                    A,B,C=x*x,x*y,y*y
                    self.assertEqual(A/B,B/C)
                    self.assertEqual(B*B,A*C)
                    count+=1
        self.assertEqual(count,512)
        print(f"Appendix: {count} exact geometric progressions")

    def test_grid(self):
        squares={i*i for i in range(1,33)}
        yes=no=0
        for n in range(2,33):
            for a in range(1,n):
                b=n-a
                for d in range(1,33):
                    expected=n*b in squares or any(q in squares for q in (n*a,d,d*n,d*a))
                    if expected:
                        with self.assertRaises(ValueError):
                            construct(n,a,b,d)
                        no+=1
                        continue
                    w=construct(n,a,b,d)
                    x,y,z=w.greater_squared,w.lesser_squared,w.excess_squared
                    self.assertEqual((d*x,d*y,d*z),(n,a,b))
                    self.assertEqual(x-y,z)
                    self.assertEqual(construct(*recover(x,y)),w)
                    u,v,c=w.quartic
                    for sign in (-1,1):
                        self.assertEqual(u*((x+y)**2+4*x*y)+v*(x+y)+c,0)
                        self.assertEqual(sign*(2*u*(x+y)+v),0)
                    yes+=1
        self.assertEqual((yes,no),(10828,5044))
        print(f"Grid: {yes+no} integer certificates; accepted={yes}; rejected={no}")
