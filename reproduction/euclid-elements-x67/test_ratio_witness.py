from fractions import Fraction as F
import unittest
from ratio_witness import Witness,classify,rescale,first_total_square

SCALES=(F(1,7),F(3,2),F(4),F(1))


class BimedialTests(unittest.TestCase):
    def test_two_examples(self):
        self.assertEqual(classify(2,1,2),Witness(1,F(4),F(2)))
        self.assertEqual(classify(3,1,2),Witness(2,F(6),F(3)))
        self.assertEqual(rescale(2,1,2,F(3,2)),(F(9,2),F(9,4),2))
        self.assertEqual(classify(*rescale(3,1,2,F(3,2))).rectangle_squared,F(243,8))

    def test_domain_controls(self):
        for u,v,d in ((4,1,2),(1,1,2),(1,2,3),(2,0,2),(2,1,1),(2,1,4),(2,1,12)):
            with self.subTest(u=u,v=v,d=d),self.assertRaises(ValueError):
                classify(u,v,d)
        for k in (0,-1):
            with self.assertRaises(ValueError):
                rescale(2,1,2,k)
        for k in (1.5,"sqrt(2)",True):
            with self.assertRaises(TypeError):
                rescale(2,1,2,k)

    def test_same_order_not_converse(self):
        a,h=first_total_square(2,1,2)
        b,j=first_total_square(8,1,2)
        self.assertEqual((a,h,b,j),(4,3,8,9))
        self.assertNotEqual(a*j,b*h)

    def test_independent_grid(self):
        squarefree={2,3,5,6,7,10,11,13,14,15}
        squares={n*n for n in range(65)}
        counts=[0,0]
        rejected=0
        for d in range(2,17):
            for u in range(2,17):
                for v in range(1,u):
                    if d not in squarefree or u*v in squares:
                        with self.assertRaises(ValueError):
                            classify(u,v,d)
                        rejected+=1
                        continue
                    order=1 if d*u*v in squares else 2
                    counts[order-1]+=1
                    self.assertEqual(classify(u,v,d),Witness(order,F(d*u*v),F(u,v)))
                    for k in SCALES:
                        U,V,D=rescale(u,v,d,k)
                        self.assertEqual((U/u,V/v,D),(k*k,k*k,d))
                        self.assertEqual(classify(U,V,D),Witness(order,k**4*d*u*v,F(u,v)))
        self.assertEqual((counts,rejected),([74, 1046], 680))
