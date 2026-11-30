from fractions import Fraction as F
from itertools import product
import unittest
from ratio_witness import Witness,construct,rescale

SCALES=(F(1,7),F(3,2),F(4),F(1))


class SecondApotomeTests(unittest.TestCase):
    def test_example_and_scale(self):
        w=construct(3,1,2)
        self.assertEqual(w,Witness(32,6))
        self.assertEqual(w.polynomial(),(1,0,-112,0,64))
        self.assertEqual(w.evaluate_signs(1,-1),(0,0))
        self.assertEqual(rescale(3,1,2,F(3,2)),Witness(162,F(243,8)))
        with self.assertRaises(ValueError):
            w.evaluate_signs(0,1)

    def test_controls(self):
        for u,v,d,msg in [(2,1,2,"rectangle"),(4,1,2,"square only"),(2,1,12,"squarefree"),
                          (2,1,1,"squarefree"),(2,2,2,"require"),(1,2,2,"require"),
                          (2,0,2,"require")]:
            with self.subTest(u=u,v=v,d=d),self.assertRaisesRegex(ValueError,msg):
                construct(u,v,d)
        for k in (-1,0):
            with self.assertRaises(ValueError):
                rescale(3,1,2,k)
        for k in (True,1.5,"3/2"):
            with self.assertRaises(TypeError):
                rescale(3,1,2,k)

    def test_independent_grid(self):
        squarefree={2,3,5,6,7,10,11,13,14,15}
        squares={i*i for i in range(65)}
        yes=no=0
        for d in range(2,17):
            for u in range(2,17):
                for v in range(1,u):
                    if d not in squarefree or u*v in squares or u*v*d in squares:
                        with self.assertRaises(ValueError):
                            construct(u,v,d)
                        no+=1
                        continue
                    yes+=1
                    w=construct(u,v,d)
                    self.assertEqual(w.P,u*v*d)
                    self.assertEqual(w.T-4*w.P,(u-v)**2*d)
                    self.assertGreater(w.T,4*w.P)
                    # T/P=(u+v)²/(uv) and uv is nonsquare in the independent table.
                    self.assertEqual(w.T/w.P,F((u+v)**2,u*v))
                    for s,t in product((-1,1),repeat=2):
                        self.assertEqual(w.evaluate_signs(s,t),(0,0))
                    for k in SCALES:
                        self.assertEqual(rescale(u,v,d,k),Witness(w.T*k**4,w.P*k**4))
        self.assertEqual((yes,no),(1046,754))
