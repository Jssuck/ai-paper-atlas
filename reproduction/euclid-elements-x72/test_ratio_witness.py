from collections import Counter
from fractions import Fraction as F
import unittest
from ratio_witness import Witness,classify,rescale

SCALES=(F(1,7),F(3,2),F(4),F(1))


class TwoTypesTests(unittest.TestCase):
    def test_examples_and_fractions(self):
        self.assertEqual(classify(8,6),Witness(3,"second bimedial","X.56",F(1,4)))
        self.assertEqual(classify(8,3),
                         Witness(6,"side of the sum of two medial areas","X.59",F(5,8)))
        self.assertEqual(classify(F(2,3),F(1,2)),classify(8,6))
        self.assertEqual(classify(F(1,2),F(2,3)),classify(8,6))

    def test_controls(self):
        for x,y,msg in [(8,2,"incommensurable"),(8,8,"equal"),(9,2,"medial"),
                        (2,0,"positive"),(2,-3,"positive")]:
            for a,b in ((x,y),(y,x)):
                with self.subTest(a=a,b=b),self.assertRaisesRegex(ValueError,msg):
                    classify(a,b)
        for x in (True,8.0,"8"):
            with self.assertRaises(TypeError):
                classify(x,6)
        for h in (-1,0):
            with self.assertRaises(ValueError):
                rescale(8,6,h)

    def test_independent_grid(self):
        squares={j*j for j in range(65)}
        tally=Counter()
        for high in range(2,65):
            for low in range(1,high):
                # Clear denominators for the two ratio tests independently.
                if any(a in squares for a in (high,low,high*low)):
                    tally[0]+=1
                    for x,y in ((high,low),(low,high)):
                        with self.assertRaises(ValueError):
                            classify(x,y)
                    continue
                expected=3 if high*(high-low) in squares else 6
                tally[expected]+=1
                w=classify(high,low)
                self.assertEqual(w.width_order,expected)
                self.assertEqual(high*w.gap_to_greater_squared,high-low)
                self.assertEqual(classify(low,high),w)
                for h in SCALES:
                    self.assertEqual(rescale(high,low,h),w)
        self.assertEqual(dict(tally),{0:506,3:24,6:1486})
