from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct,recover


class TestX48(TestCase):
    def test_examples(self):
        self.assertEqual(construct(1,F(2,3)),Witness(F(1),F(5,9),F(2,3)))
        self.assertEqual(construct(F(3,2),F(2,3)),Witness(F(3,2),F(5,4),F(1)))
        self.assertEqual(recover(F(9,4),F(5,4)),construct(F(3,2),F(2,3)))

    def test_controls(self):
        for fn,args in [(construct,(1,F(3,5))),(construct,(1,0)),(construct,(1,1)),
                        (construct,(0,F(1,2))),(construct,(1,0.5)),(construct,(True,F(1,2))),
                        (recover,(2,1)),(recover,(4,1)),(recover,(4,2)),
                        (recover,(2,2)),(recover,(1,2))]:
            with self.assertRaises(ValueError):
                fn(*args)

    def test_grid(self):
        nvalid=bad=0
        for n in range(2,65):
            squares={j*j for j in range(1,n)}
            for m in range(1,n):
                if n*n-m*m in squares:
                    with self.assertRaises(ValueError):
                        construct(F(3,2),F(m,n))
                    bad+=1
                    continue
                w=construct(F(3,2),F(m,n))
                self.assertEqual(w.greater**2-w.lesser_squared,w.excess_side**2)
                self.assertEqual(w.excess_side*n,w.greater*m)
                self.assertEqual(recover(w.greater**2,w.lesser_squared),w)
                nvalid+=1
        self.assertEqual((nvalid,bad),(1962,54))
        print(f"Grid: {nvalid+bad} ordered square representatives; constructed/recovered={nvalid}; excluded={bad}")
