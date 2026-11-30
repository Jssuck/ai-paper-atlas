from fractions import Fraction as F
import unittest

from ratio_witness import construct,recover,Breadth


class FirstBinomialTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(construct(3,2), Breadth(F(5),F(24),F(1)))
        self.assertEqual(recover(5,24),(3,2))
        self.assertEqual(construct(F(3,4),F(1,2)), Breadth(F(5,4),F(3,2),F(1,4)))
        self.assertEqual(recover(F(5,4),F(3,2)),(F(3,4),F(1,2)))

    def test_controls(self):
        for a,E,msg in [(3,2,"excess"),(5,16,"small term"),(3,9,"require"),(-5,24,"require"),(5,0,"require")]:
            with self.subTest(a=a,E=E), self.assertRaisesRegex(ValueError,msg):
                recover(a,E)
        for U,V,msg in [(4,1,"square only"),(1,1,"require"),(1,2,"require"),(4,0,"require")]:
            with self.subTest(U=U,V=V), self.assertRaisesRegex(ValueError,msg):
                construct(U,V)
        for func in (construct,recover):
            with self.assertRaises(TypeError):
                func(3.0,2)

    def test_independent_forward_grid(self):
        squares={k*k for k in range(65)}
        yes=no=0
        for U in range(2,65):
            for V in range(1,U):
                if U*V in squares:
                    with self.assertRaises(ValueError):
                        construct(U,V)
                    no+=1
                    continue
                yes+=1
                w=construct(U,V)
                self.assertEqual(w.rational_part,U+V)
                self.assertEqual(w.small_square,4*U*V)
                self.assertEqual(w.rational_part**2-w.small_square,w.excess_side**2)
                self.assertEqual(recover(w.rational_part,w.small_square),(U,V))
        self.assertEqual((yes,no), (1958, 58))

    def test_independent_inverse_grid(self):
        squares={k*k for k in range(9)}
        yes=no=0
        for a in range(1,9):
            for E in range(1,a*a):
                # Independently enumerate positive doubled components i,j with i+j=2a and ij=E.
                witnesses=[(F(2*a-j,2),F(j,2)) for j in range(1,a) if j*(2*a-j)==E]
                if E in squares or not witnesses:
                    with self.assertRaises(ValueError):
                        recover(a,E)
                    no+=1
                    continue
                yes+=1
                self.assertEqual(len(witnesses),1)
                U,V=recover(a,E)
                self.assertEqual((U,V),witnesses[0])
                self.assertEqual(construct(U,V),Breadth(F(a),F(E),U-V))
        self.assertEqual((yes,no),(26, 170))
