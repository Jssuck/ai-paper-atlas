from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct


class TestX54(TestCase):
    def test_examples(self):
        self.assertEqual(construct(5,24),Witness(F(1),(F(2),F(3))))
        self.assertEqual(construct(3,5),Witness(F(2),(F(1,2),F(5,2))))
        self.assertEqual(construct(F(3,2),F(5,4)),Witness(F(1),(F(1,4),F(5,4))))

    def test_controls(self):
        for args in [(5,16),(3,2),(3,9),(3,10),(3,0),(-1,1),(3,5.0),(True,1)]:
            with self.assertRaises(ValueError):
                construct(*args)

    def test_grid(self):
        sq={i*i for i in range(1,9)}
        yes=no=0
        for g in range(1,9):
            for b in range(1,g*g):
                options=[(F(i,2), F(2*g-i,2)) for i in range(1,g)
                         if i*(2*g-i)==b]
                if b in sq or not options:
                    with self.assertRaises(ValueError):
                        construct(g,b)
                    no+=1
                    continue
                w=construct(g,b)
                self.assertEqual(options,[w.square_side_component_squares])
                p,q=w.square_side_component_squares
                self.assertEqual(p+q,g)
                self.assertEqual(4*p*q,b)
                self.assertEqual(q-p,w.excess_side)
                yes+=1
        self.assertEqual((yes,no),(26,170))
        print(f"Grid: {yes+no} strict integer inputs; constructed={yes}; rejected={no}")
