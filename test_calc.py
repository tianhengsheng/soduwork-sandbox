"""calc.py 的单元测试，使用 Python 标准库 unittest。"""

import unittest

import calc


class TestCalc(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calc.add(2, 3), 5)
        self.assertEqual(calc.add(-1, 1), 0)
        self.assertEqual(calc.add(0.5, 0.25), 0.75)

    def test_sub(self):
        self.assertEqual(calc.sub(5, 3), 2)
        self.assertEqual(calc.sub(0, 4), -4)

    def test_mul(self):
        self.assertEqual(calc.mul(3, 4), 12)
        self.assertEqual(calc.mul(-2, 5), -10)
        self.assertEqual(calc.mul(0, 100), 0)

    def test_div(self):
        self.assertEqual(calc.div(6, 3), 2)
        self.assertEqual(calc.div(5, 2), 2.5)

    def test_div_by_zero(self):
        with self.assertRaises(ValueError):
            calc.div(1, 0)


if __name__ == "__main__":
    unittest.main()
