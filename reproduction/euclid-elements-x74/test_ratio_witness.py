from fractions import Fraction as F
import unittest
from ratio_witness import Witness,construct,rescale

SCALES=(F(1,7),F(3,2),F(4),F(1))


class FirstApotomeTests(unittest.TestCase):
    def test_example_and_scale(self):
        w=construct(2,1,2)
        self.assertEqual(w,Witness(2,3,2))
        self.assertEqual(w.difference_square(),(-4,3))
        self.assertEqual(w.polynomial(),(1,8,-2))
        self.assertEqual(w.evaluate(-4,3),(0,0))
        self.assertEqual(w.evaluate(-4,-3),(0,0))
        self.assertNotEqual(w.evaluate(4,3),(0,0))
        self.assertEqual(rescale(2,1,2,F(3,2)),Witness(2,F(27,4),F(9,2)))

    def test_controls(self):
        for u,v,d,msg in [(3,1,2,"rectangle"),(4,1,2,"square only"),(2,1,12,"squarefree"),
                          (2,1,1,"squarefree"),(2,2,2,"require"),(1,2,2,"require"),
                          (2,0,2,"require")]:
            with self.subTest(u=u,v=v,d=d),self.assertRaisesRegex(ValueError,msg):
                construct(u,v,d)
        for k in (-1,0):
            with self.assertRaises(ValueError):
                rescale(2,1,2,k)
        for k in (True,1.5,"3/2"):
            with self.assertRaises(TypeError):
                rescale(2,1,2,k)

    def test_independent_grid(self):
        squarefree={2,3,5,6,7,10,11,13,14,15}
        roots={j*j:j for j in range(65)}
        yes=no=0
        for d in range(2,17):
            for u in range(2,17):
                for v in range(1,u):
                    if d not in squarefree or u*v in roots or u*v*d not in roots:
                        with self.assertRaises(ValueError):
                            construct(u,v,d)
                        no+=1
                        continue
                    yes+=1
                    R=roots[u*v*d]
                    w=construct(u,v,d)
                    self.assertEqual(w,Witness(d,u+v,R))
                    self.assertGreater((u+v)**2*d,4*R*R)
                    self.assertEqual(w.polynomial()[-1],-(u-v)**2*d)
                    self.assertEqual(w.evaluate(-2*R,u+v),(0,0))
                    self.assertEqual(w.evaluate(-2*R,-(u+v)),(0,0))
                    for k in SCALES:
                        self.assertEqual(rescale(u,v,d,k),Witness(d,(u+v)*k*k,R*k*k))
        self.assertEqual((yes,no),(74,1726))
