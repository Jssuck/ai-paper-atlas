from fractions import Fraction as F
import unittest
from ratio_witness import encode,recover,same_difference


class MedialAnnexTests(unittest.TestCase):
    def test_main_and_equivalent_encodings(self):
        self.assertEqual(recover(18,4),(F(2,3),F(1,3)))
        self.assertEqual(encode(2,1,2),(18,4))
        self.assertEqual(encode(1,F(1,2),8),(18,4))
        self.assertEqual(encode(F(9,2),F(9,4),2),(F(729,8),9))
        self.assertTrue(same_difference(encode(2,1,2),encode(1,F(1,2),8)))
        self.assertFalse(same_difference((18,4),(12,3)))

    def test_controls(self):
        for T,q,msg in [(5,1,"commensurable"),(25,4,"medial"),(16,4,"require"),
                        (5,0,"require"),(5,-1,"require"),(4,5,"require")]:
            with self.subTest(T=T,q=q),self.assertRaisesRegex(ValueError,msg):
                recover(T,q)
        for u,v,d in ((4,1,2),(3,1,2),(2,2,2),(2,1,0)):
            with self.subTest(u=u,v=v,d=d),self.assertRaises(ValueError):
                encode(u,v,d)
        for value in (True,18.0,"18"):
            with self.assertRaises(TypeError):
                recover(value,4)

    def test_independent_grid(self):
        squares={i*i for i in range(65)}
        yes=no=0
        for q in range(1,8):
            for T in range(q*q+1,65):
                candidates=[j for j in range(1,T) if j*j==T*(T-q*q)]
                if T in squares or not candidates:
                    with self.assertRaises(ValueError):
                        recover(T,q)
                    no+=1
                    continue
                yes+=1
                self.assertEqual(len(candidates),1)
                J=candidates[0]
                a,b=recover(T,q)
                self.assertEqual((a,b),(F(T+J,2*T),F(T-J,2*T)))
                self.assertEqual(a+b,1)
                self.assertEqual(a*b*T,F(q*q,4))
                self.assertEqual(encode(a,b,T),(T,q))
        self.assertEqual((yes,no),(4,304))
