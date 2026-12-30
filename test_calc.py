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

    def test_power(self):
        self.assertEqual(calc.power(2, 3), 8)
        self.assertEqual(calc.power(5, 0), 1)
        self.assertEqual(calc.power(9, 0.5), 3.0)
        self.assertEqual(calc.power(2, -1), 0.5)

    def test_avg(self):
        self.assertEqual(calc.avg([1, 2, 3, 4]), 2.5)
        self.assertEqual(calc.avg([10]), 10)
        self.assertEqual(calc.avg((1, 2)), 1.5)
        self.assertEqual(calc.avg([0.5, 1.5]), 1.0)

    def test_avg_empty_list(self):
        with self.assertRaises(ValueError) as ctx:
            calc.avg([])
        self.assertEqual(str(ctx.exception), "列表不能为空")

    def test_avg_invalid_container(self):
        with self.assertRaises(TypeError):
            calc.avg("123")
        with self.assertRaises(TypeError):
            calc.avg(5)

    def test_avg_invalid_element(self):
        with self.assertRaises(TypeError):
            calc.avg([1, "2"])
        with self.assertRaises(TypeError):
            calc.avg([1, True])

    def test_bool_rejected(self):
        for func in (calc.add, calc.sub, calc.mul, calc.div, calc.power):
            with self.assertRaises(TypeError):
                func(True, 1)
            with self.assertRaises(TypeError):
                func(1, False)

    def test_string_rejected(self):
        for func in (calc.add, calc.sub, calc.mul, calc.div, calc.power):
            with self.assertRaises(TypeError):
                func("1", 1)
            with self.assertRaises(TypeError):
                func(1, "2")


if __name__ == "__main__":
    unittest.main()
