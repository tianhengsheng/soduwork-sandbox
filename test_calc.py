"""calc.py 的单元测试，使用 Python 标准库 unittest。"""

import unittest

import calc

BINARY_FUNCS = (calc.add, calc.sub, calc.mul, calc.div, calc.power)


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
        self.assertEqual(calc.power(2, 0), 1)
        self.assertEqual(calc.power(2, -1), 0.5)
        self.assertEqual(calc.power(3, 2), 9)

    def test_avg(self):
        self.assertEqual(calc.avg([1, 2, 3]), 2.0)
        self.assertEqual(calc.avg([2, 4]), 3.0)
        self.assertEqual(calc.avg((1, 2, 3, 4)), 2.5)
        # avg 恒返回 float（2 == 2.0 为真，必须显式断言类型才能证伪返回 int）
        for nums in ([1, 2, 3], [2, 4], (1, 2, 3, 4), [3]):
            with self.subTest(nums=nums):
                self.assertIsInstance(calc.avg(nums), float)

    def test_avg_float_elements(self):
        result = calc.avg([1.5, 2.5])
        self.assertEqual(result, 2.0)
        self.assertIsInstance(result, float)
        result = calc.avg((0.5, 1.0, 2.5))
        self.assertEqual(result, 4.0 / 3)
        self.assertIsInstance(result, float)

    def test_avg_non_leading_bool_raises_type_error(self):
        with self.assertRaises(TypeError):
            calc.avg([1, True])
        with self.assertRaises(TypeError):
            calc.avg([1, 2, True])
        with self.assertRaises(TypeError):
            calc.avg([1.0, 2.0, True])

    def test_avg_empty_list(self):
        with self.assertRaises(ValueError) as ctx:
            calc.avg([])
        self.assertEqual(str(ctx.exception), "列表不能为空")
        with self.assertRaises(ValueError) as ctx:
            calc.avg(())
        self.assertEqual(str(ctx.exception), "列表不能为空")

    def test_bool_input_raises_type_error(self):
        bool_pairs = ((True, 1), (1, False), (True, False))
        for func in BINARY_FUNCS:
            for a, b in bool_pairs:
                with self.subTest(func=func.__name__, a=a, b=b):
                    with self.assertRaises(TypeError):
                        func(a, b)
        with self.assertRaises(TypeError):
            calc.avg([True, 1])

    def test_string_input_raises_type_error(self):
        str_pairs = (("1", 1), (1, "1"), ("a", "b"))
        for func in BINARY_FUNCS:
            for a, b in str_pairs:
                with self.subTest(func=func.__name__, a=a, b=b):
                    with self.assertRaises(TypeError):
                        func(a, b)
        with self.assertRaises(TypeError):
            calc.avg(["1", "2"])

    def test_other_invalid_input_raises_type_error(self):
        other_pairs = ((None, 1), ([1], 1))
        for func in BINARY_FUNCS:
            for a, b in other_pairs:
                with self.subTest(func=func.__name__, a=a, b=b):
                    with self.assertRaises(TypeError):
                        func(a, b)
        with self.assertRaises(TypeError):
            calc.avg([1, None])

    def test_avg_non_sequence_raises_type_error(self):
        for bad in ("123", 123, None, {"a": 1}):
            with self.subTest(nums=bad):
                with self.assertRaises(TypeError):
                    calc.avg(bad)

    def test_median_odd_length(self):
        self.assertEqual(calc.median([3, 1, 2]), 2)
        self.assertEqual(calc.median((5,)), 5)

    def test_median_even_length_returns_float(self):
        result = calc.median([1, 2, 3, 4])
        self.assertEqual(result, 2.5)
        self.assertIsInstance(result, float)

    def test_median_float_elements(self):
        self.assertEqual(calc.median([0.5, 1.5, 2.5]), 1.5)
        result = calc.median([0.5, 1.5, 2.5, 3.5])
        self.assertEqual(result, 2.0)
        self.assertIsInstance(result, float)

    def test_median_mixed_int_float(self):
        result = calc.median([1, 2, 3.0, 4])
        self.assertEqual(result, 2.5)
        self.assertIsInstance(result, float)
        result = calc.median((0.5, 1, 2))
        self.assertEqual(result, 1)
        # 奇数长度原样返回中间元素（混合 int/float 时不强转类型）

    def test_median_empty_list_raises_value_error(self):
        with self.assertRaises(ValueError) as ctx:
            calc.median([])
        self.assertEqual(str(ctx.exception), "列表不能为空")
        with self.assertRaises(ValueError) as ctx:
            calc.median(())
        self.assertEqual(str(ctx.exception), "列表不能为空")

    def test_median_bool_element_raises_type_error(self):
        with self.assertRaises(TypeError):
            calc.median([1, True, 2])
        with self.assertRaises(TypeError):
            calc.median((True,))
        with self.assertRaises(TypeError):
            calc.median([1, 2, True])
        with self.assertRaises(TypeError):
            calc.median([1.0, 2.0, True])

    def test_median_string_element_raises_type_error(self):
        with self.assertRaises(TypeError):
            calc.median(["1", "2"])
        with self.assertRaises(TypeError):
            calc.median("123")

    def test_median_non_sequence_raises_type_error(self):
        for bad in ("123", 123, None, {"a": 1}):
            with self.subTest(nums=bad):
                with self.assertRaises(TypeError):
                    calc.median(bad)

    def test_median_does_not_mutate_input(self):
        nums = [3, 1, 2]
        calc.median(nums)
        self.assertEqual(nums, [3, 1, 2])
        # 偶数长度、含重复、较长乱序的列表同样不得被篡改
        nums = [9, 2, 7, 2, -1, 4, 100, 4]
        snapshot = list(nums)
        calc.median(nums)
        self.assertEqual(nums, snapshot)
        # tuple 输入不报错且语义一致
        self.assertEqual(calc.median((3, 1, 2)), 2)


if __name__ == "__main__":
    unittest.main()
