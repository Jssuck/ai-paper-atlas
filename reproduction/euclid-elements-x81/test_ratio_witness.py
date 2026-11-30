from fractions import Fraction as F
import unittest
from ratio_witness import recover,encode,polynomial_key,from_polynomial


class SecondAnnexTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(recover(32,24),(F(3,4),F(1,4)))
        self.assertEqual(encode(3,1,2),(32,24))
        self.assertEqual(encode(F(3,2),F(1,2),8),(32,24))
        self.assertEqual(polynomial_key(32,24),(-112,64))
        self.assertEqual(from_polynomial(-112,64),(32,24))
        self.assertEqual(encode(F(27,4),F(9,4),2),(162,F(243,2)))

    def test_controls(self):
        for T,U,msg in [(50,32,"applied areas must be incommensurable"),
                        (5,2,"component squares"),(18,16,"medial"),
                        (5,5,"require"),(2,0,"require"),(2,3,"require")]:
            with self.subTest(T=T,U=U),self.assertRaisesRegex(ValueError,msg):
                recover(T,U)
        for p,c in ((0,32),(-112,2),(-112,0),(-4,16)):
            with self.subTest(p=p,c=c),self.assertRaises(ValueError):
                from_polynomial(p,c)
        for val in (True,32.0,"32"):
            with self.assertRaises(TypeError):
                recover(val,24)

    def test_independent_grid(self):
        squares={j*j for j in range(65)}
        keys=set()
        yes=no=0
        for T in range(2,65):
            for U in range(1,T):
                J=next((j for j in range(1,T) if j*j==T*(T-U)),None)
                if any(v in squares for v in (T,U,T*U)) or J is None:
                    with self.assertRaises(ValueError):
                        recover(T,U)
                    no+=1
                    continue
                yes+=1
                a,b=recover(T,U)
                self.assertEqual((a,b),(F(T+J,2*T),F(T-J,2*T)))
                self.assertEqual(a+b,1)
                self.assertEqual(4*a*b*T,U)
                self.assertEqual(encode(a,b,T),(T,U))
                key=polynomial_key(T,U)
                self.assertEqual(from_polynomial(*key),(T,U))
                self.assertNotIn(key,keys)
                keys.add(key)
        self.assertEqual((yes,no,len(keys)),(24,1992,24))
