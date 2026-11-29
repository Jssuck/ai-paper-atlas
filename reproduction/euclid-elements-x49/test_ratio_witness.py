from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct,recover


class TestX49(TestCase):
    def test_examples(self):
        self.assertEqual(construct(1,F(2,3)),Witness(F(1),F(9,5),F(4,5)))
        self.assertEqual(construct(F(3,2),F(2,3)),Witness(F(3,2),F(81,20),F(9,5)))
        self.assertEqual(recover(F(9,5),1),construct(1,F(2,3)))

    def test_controls(self):
        for fn,args in [(construct,(1,F(3,5))),(construct,(1,0)),(construct,(1,1)),
                        (construct,(0,F(1,2))),(construct,(1,0.5)),
                        (recover,(2,1)),(recover,(2,2)),(recover,(1,2)),
                        (recover,(F(9,4),F(5,4))),(recover,(F(25,16),1))]:
            with self.assertRaises(ValueError):
                fn(*args)

    def test_grid(self):
        yes=no=0
        for n in range(2,65):
            sq={m*m for m in range(1,n)}
            for m in range(1,n):
                p=n*n-m*m
                if p in sq:
                    with self.assertRaises(ValueError):
                        construct(F(5,3),F(m,n))
                    no+=1
                    continue
                s=F(5,3)
                w=construct(s,F(m,n))
                # Independent scale from integer areas n², p and m².
                area=s*s/p
                self.assertEqual(w,Witness(s,n*n*area,m*m*area))
                self.assertEqual(recover(w.greater_squared,s*s),w)
                yes+=1
        self.assertEqual((yes,no),(1962,54))
        print(f"Grid: {yes+no} ordered representatives; round trips={yes}; excluded={no}")
