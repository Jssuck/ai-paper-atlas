from fractions import Fraction as F
from unittest import TestCase
from ratio_witness import Witness,construct


class TestX35(TestCase):
    def test_examples(self):
        self.assertEqual(construct(6,3),Witness(F(3,2),F(3,4),F(6),F(3,4)))
        self.assertEqual(construct(10,3),Witness(F(5,2),F(7,4),F(10),F(3,4)))
        self.assertEqual(construct(F(6,49),F(3,49)),Witness(F(3,98),F(3,196),F(6,49),F(3,196)))

    def test_invalid(self):
        for args,label in [((4,2),"s"),((6,1),"t"),((8,2),"k"),((6, F(9,2)),"1−k")]:
            with self.assertRaisesRegex(ValueError, f"^{label} must"):
                construct(*args)
        for args in [(1,1),(2,3),(2,0),(2,-1),(True,1),(2,1.0)]:
            with self.assertRaises(ValueError):
                construct(*args)

    def test_grid(self):
        sq={i*i for i in range(1,65)}
        count=excluded=0
        for s in range(2,65):
            for t in range(1,s):
                if any(n in sq for n in (s,t,s*t,s*(s-t))):
                    with self.assertRaises(ValueError):
                        construct(s,t)
                    excluded+=1
                    continue
                w=construct(s,t)
                self.assertGreater(w.center_squared,w.offset_squared)
                self.assertGreater(w.offset_squared,0)
                self.assertEqual(w.center_squared*4,s)
                self.assertEqual(w.center_squared-w.offset_squared,F(t,4))
                self.assertEqual(w.sum_squared,s)
                self.assertEqual(w.rectangle_squared,F(t,4))
                count+=1
        self.assertEqual((count,excluded),(1486,530))
        print(f"Grid: {count+excluded}; accepted={count}; rejected={excluded}")
