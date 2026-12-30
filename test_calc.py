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
        # div 返回 float，2.0 与 2 在数值上相等
        self.assertEqual(calc.div(6, 3), 2.0)
        self.assertEqual(calc.div(5, 2), 2.5)
        self.assertEqual(calc.div(-6, 3), -2.0)

    def test_div_by_zero(self):
        with self.assertRaises(ValueError) as ctx:
            calc.div(1, 0)
        self.assertEqual(str(ctx.exception), "除数不能为 0")

    def test_div_type_check_before_zero(self):
        # 类型校验先于除零校验：div(1, True) 抛 TypeError（不是 ValueError）
        with self.assertRaises(TypeError):
            calc.div(1, True)
        with self.assertRaises(TypeError):
            calc.div(True, 0)

    def test_power(self):
        self.assertEqual(calc.power(2, 3), 8)
        self.assertEqual(calc.power(5, 0), 1)
        self.assertEqual(calc.power(9, 0.5), 3.0)
        self.assertEqual(calc.power(2, -1), 0.5)
        self.assertEqual(calc.power(-2, 3), -8)
        self.assertEqual(calc.power(2, 0), 1)  # 验收标准 1 示例

    def test_power_bool_rejected(self):
        # 验收标准 4 示例
        with self.assertRaises(TypeError):
            calc.power(True, 2)
        with self.assertRaises(TypeError):
            calc.power(2, False)

    def test_avg(self):
        self.assertEqual(calc.avg([1, 2, 3]), 2.0)  # 验收标准 2 示例
        self.assertEqual(calc.avg([1, 2]), 1.5)     # 验收标准 2 示例
        self.assertEqual(calc.avg([1, 2, 3, 4]), 2.5)
        self.assertEqual(calc.avg([10]), 10.0)
        self.assertEqual(calc.avg((1, 2)), 1.5)
        self.assertEqual(calc.avg([0.5, 1.5]), 1.0)
        self.assertEqual(calc.avg([-1, 1]), 0.0)    # 负数混合

    def test_avg_empty_list(self):
        with self.assertRaises(ValueError) as ctx:
            calc.avg([])
        self.assertEqual(str(ctx.exception), "列表不能为空")
        # 空元组同样适用
        with self.assertRaises(ValueError) as ctx:
            calc.avg(())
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
        # 验收标准 5 示例：全字符串列表
        with self.assertRaises(TypeError):
            calc.avg(["1", "2"])
        # bool 元素在任意位置都应拒绝
        with self.assertRaises(TypeError):
            calc.avg([False, 1, 2])
        with self.assertRaises(TypeError):
            calc.avg([1, 2, True])

    def test_bool_rejected(self):
        for func in (calc.add, calc.sub, calc.mul, calc.div, calc.power):
            with self.assertRaises(TypeError):
                func(True, 1)
            with self.assertRaises(TypeError):
                func(1, False)
            with self.assertRaises(TypeError):
                func(False, 1)
            with self.assertRaises(TypeError):
                func(1, True)
            with self.assertRaises(TypeError):
                func(True, True)
        # 验收标准 4 显式示例
        with self.assertRaises(TypeError):
            calc.add(True, 1)
        with self.assertRaises(TypeError):
            calc.div(1, True)

    def test_string_rejected(self):
        for func in (calc.add, calc.sub, calc.mul, calc.div, calc.power):
            with self.assertRaises(TypeError):
                func("1", 1)
            with self.assertRaises(TypeError):
                func(1, "2")
        # 验收标准 6 显式示例：mul("ab", 2) 必须抛 TypeError 而非返回 "abab"
        with self.assertRaises(TypeError):
            calc.mul("ab", 2)
        with self.assertRaises(TypeError):
            calc.add("1", 2)

    def test_other_invalid_types_rejected(self):
        # 非 int/float 的其他常见类型也应抛 TypeError
        for bad in (None, [1], {"a": 1}, complex(1, 2), object()):
            with self.assertRaises(TypeError):
                calc.add(bad, 1)
            with self.assertRaises(TypeError):
                calc.add(1, bad)


if __name__ == "__main__":
    unittest.main()
