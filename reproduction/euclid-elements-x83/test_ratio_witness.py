from fractions import Fraction as F
import unittest
from ratio_witness import Witness,construct,rescale,from_polynomial

SCALES=(F(1,7),F(3,2),F(4),F(1))


class AnnexTests(unittest.TestCase):
    def test_example_and_scale(self):
        w=construct(13,2)
        self.assertEqual(w,Witness(13,2,9,F(9,13)))
        self.assertEqual(w.polynomial(),(1,4,-9))
        self.assertEqual(w.ordered_component_radicands(),(13,9))
        self.assertEqual(w.evaluate(-2,1),(0,0))
        self.assertEqual(w.evaluate(-2,-1),(0,0))
        self.assertNotEqual(w.evaluate(2,1),(0,0))
        self.assertEqual(from_polynomial(4,-9),w)
        self.assertEqual(rescale(13,2,F(3,2)),Witness(F(1053,16),F(9,2),F(729,16),F(9,13)))
        self.assertEqual(from_polynomial(9,F(-729,16)),rescale(13,2,F(3,2)))

    def test_controls(self):
        for T,q,msg in [(18,4,"incommensurable"),(9,2,"medial"),(F(4,3),1,"incommensurable"),
                        (1,1,"require"),(1,2,"require"),(5,0,"require")]:
            with self.subTest(T=T,q=q),self.assertRaisesRegex(ValueError,msg):
                construct(T,q)
        for b,c in ((-4,-9),(4,0),(8,-2),(4,-5)):
            with self.subTest(b=b,c=c),self.assertRaises(ValueError):
                from_polynomial(b,c)
        for k in (-1,0):
            with self.assertRaises(ValueError):
                rescale(5,1,k)
        for k in (True,1.5,"3/2"):
            with self.assertRaises(TypeError):
                rescale(5,1,k)

    def test_independent_grid(self):
        squares={i*i for i in range(65)}
        yes=no=square_gap=0
        keys=set()
        for q in range(1,8):
            for T in range(q*q+1,65):
                D=T-q*q
                if T in squares or T*D in squares:
                    with self.assertRaises(ValueError):
                        construct(T,q)
                    no+=1
                    continue
                yes+=1
                square_gap+=D in squares
                w=construct(T,q)
                self.assertEqual(w,Witness(T,q,D,F(D,T)))
                self.assertGreater(T,q*q)
                key=w.polynomial()[1:]
                self.assertEqual(key,(2*q,-D))
                self.assertNotIn(key,keys)
                keys.add(key)
                self.assertEqual(from_polynomial(*key),w)
                A,B=w.ordered_component_radicands()
                self.assertEqual(A-B,q*q)
                self.assertEqual(w.evaluate(-q,1),(0,0))
                self.assertEqual(w.evaluate(-q,-1),(0,0))
                for k in SCALES:
                    self.assertEqual(rescale(T,q,k),Witness(T*k**4,q*k*k,D*k**4,F(D,T)))
        self.assertEqual((yes,no,square_gap,len(keys)),(276,32,39,276))
