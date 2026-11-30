from collections import Counter
from fractions import Fraction as F
import unittest
from ratio_witness import Witness,classify,rescale

EXAMPLES=((3,5),(3,2),(1,F(4,3)),(1,2))
SCALES=(F(1,7),F(3,2),F(4),F(1))


class FourTypesTests(unittest.TestCase):
    def test_named_four_types(self):
        expected=((1,"binomial","X.54",F(4,9)),(4,"major","X.57",F(7,9)),
                  (2,"first bimedial","X.55",F(1,4)),
                  (5,"side of rational plus medial area","X.58",F(1,2)))
        for (r,q),w in zip(EXAMPLES,expected):
            self.assertEqual(classify(r,q),Witness(*w))

    def test_controls_and_types(self):
        for r,q,msg in [(3,9,"medial"),(3,4,"medial"),(1,F(4,9),"medial"),
                        (1,0,"positive"),(0,2,"positive"),(-1,2,"positive"),(1,-2,"positive")]:
            with self.subTest(r=r,q=q), self.assertRaisesRegex(ValueError,msg):
                classify(r,q)
        for r in (True,1.0,"1"):
            with self.assertRaises(TypeError):
                classify(r,2)
        for k in (0,-1):
            with self.assertRaises(ValueError):
                rescale(1,2,k)

    def test_independent_grid(self):
        squares={j*j for j in range(257)}
        tally=Counter()
        for r in range(1,9):
            for n in range(1,65):
                for d in range(1,5):
                    q=F(n,d)
                    if n*d in squares:
                        tally[0]+=1
                        with self.assertRaises(ValueError):
                            classify(r,q)
                        continue
                    r2=r*r*d
                    H,L=max(r2,n),min(r2,n)
                    # Independent integer test after clearing denominators.
                    gap_square=H*(H-L) in squares
                    expected={(True,True):1,(True,False):4,(False,True):2,(False,False):5}[r2>n,gap_square]
                    tally[expected]+=1
                    w=classify(r,q)
                    self.assertEqual(w.width_order,expected)
                    self.assertGreater(w.gap_to_greater_squared,0)
                    self.assertEqual(H*w.gap_to_greater_squared,H-L)
                    for k in SCALES:
                        self.assertEqual(rescale(r,q,k),w)
        self.assertEqual(dict(tally),{0: 200, 1: 78, 2: 16, 4: 1006, 5: 748})
