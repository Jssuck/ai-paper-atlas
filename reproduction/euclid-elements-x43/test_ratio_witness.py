from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,forward,inverse


class TestX43(TestCase):
    def test_examples(self):
        self.assertEqual(forward(2,F(1,2)),(4,18))
        self.assertEqual(inverse(4,18),Witness(F(2),F(1,2),(F(2),F(8))))
        r,k=F(2,3),F(2,5)
        self.assertEqual(inverse(*forward(r,k)),Witness(r,k,(F(8,45),F(10,9))))

    def test_controls(self):
        for fn,args in [(inverse,(1,2)),(inverse,(1,4)),(inverse,(1,1)),
                        (inverse,(2,1)),(inverse,(0,2)),(inverse,(True,2)),
                        (forward,(1,F(1,4))),(forward,(1,1)),(forward,(1,2)),
                        (forward,(0,F(1,2))),(forward,(1,0.5))]:
            with self.assertRaises(ValueError):
                fn(*args)

    def test_ratio_grid(self):
        squares={m*m for m in range(1,65)}
        yes=no=0
        for n in range(2,65):
            for m in range(1,n):
                k=F(m,n)
                for r in (F(1),F(2,3)):
                    if m*n in squares:
                        with self.assertRaises(ValueError):
                            forward(r,k)
                        no+=1
                        continue
                    d,e=forward(r,k)
                    w=inverse(d,e)
                    self.assertEqual(w.rectangle,r)
                    self.assertEqual(w.smaller_over_larger_squared,k)
                    # Independently scale two integer fourth powers to product R^4.
                    scale=r*r/(m*n)
                    self.assertEqual(w.component_fourths,(m*m*scale,n*n*scale))
                    yes+=1
        self.assertEqual((yes,no),(3916,116))
        print(f"Ratio grid: {yes+no} inputs; round trips={yes}; excluded={no}")

    def test_area_grid(self):
        squares={m*m for m in range(1,65)}
        yes=no=0
        for d in range(1,8):
            for e in range(d*d+1,65):
                if e in squares or e*(e-d*d) not in squares:
                    with self.assertRaises(ValueError):
                        inverse(d,e)
                    no+=1
                    continue
                w=inverse(d,e)
                self.assertEqual(forward(w.rectangle,w.smaller_over_larger_squared),(d,e))
                yes+=1
        self.assertEqual((yes,no),(4,304))
        print(f"Area grid: {yes+no} inputs; inverses={yes}; excluded={no}")
