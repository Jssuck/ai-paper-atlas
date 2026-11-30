from fractions import Fraction as F
import unittest
from ratio_witness import encode,recover,same_difference


class AnnexTests(unittest.TestCase):
    def test_main_and_scaled(self):
        self.assertEqual(encode(2,1),(3,8))
        self.assertEqual(recover(3,8),(2,1))
        self.assertEqual(encode(F(9,2),F(9,4)),(F(27,4),F(81,2)))
        self.assertEqual(recover(F(27,4),F(81,2)),(F(9,2),F(9,4)))
        self.assertTrue(same_difference((3,8),(F(3),F(8))))
        self.assertFalse(same_difference(encode(3,1),encode(3,2)))
        self.assertFalse(same_difference(encode(2,1),encode(4,F(1,2))))

    def test_outside_domain(self):
        # (a,b)=(2,1),(3,2) both yield a-b=1, but both products are square.
        self.assertEqual((2-1)**2,(3-2)**2)
        for A,B in ((4,1),(9,4),(2,2),(1,2),(2,0),(-2,-3)):
            with self.subTest(A=A,B=B),self.assertRaises(ValueError):
                encode(A,B)
        for S,C in ((3,2),(3,4),(3,9),(3,0),(-3,8)):
            with self.subTest(S=S,C=C),self.assertRaises(ValueError):
                recover(S,C)
        with self.assertRaises(ValueError):
            same_difference((5,16),(13,144))
        for x in (True,"3",3.0):
            with self.assertRaises(TypeError):
                encode(x,1)

    def test_independent_grid(self):
        squares={j*j for j in range(65)}
        seen={}
        yes=no=0
        for A in range(2,65):
            for B in range(1,A):
                if A*B in squares:
                    with self.assertRaises(ValueError):
                        encode(A,B)
                    no+=1
                    continue
                yes+=1
                S,C=encode(A,B)
                self.assertEqual(recover(S,C),(A,B))
                # Scan all choices for the smaller squared component on this integer slice.
                candidates=[(S-j,j) for j in range(1,int(S+1)//2) if 4*j*(S-j)==C]
                self.assertEqual(candidates,[(A,B)])
                self.assertNotIn((S,C),seen)
                seen[S,C]=(A,B)
        self.assertEqual((yes,no,len(seen)),(1958,58,1958))
