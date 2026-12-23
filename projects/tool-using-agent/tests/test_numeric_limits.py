import unittest

from tools import calculate


class NumericLimitTests(unittest.TestCase):
    # 浮点数字面量超出表示范围后会变成无穷大。
    def test_non_finite_literal(self):
        with self.assertRaises(ValueError):
            calculate("1e999")

    # 即使数字有限，超过计算器设定的大小上限也应拒绝。
    def test_oversized_literal(self):
        with self.assertRaises(ValueError):
            calculate("1e101")

    # 负数的平方根会产生复数，超出了实数计算范围。
    def test_complex_result(self):
        with self.assertRaises(ValueError):
            calculate("(-1)**0.5")

    # 底数与指数分别合法，但幂运算可能造成浮点溢出。
    def test_overflow(self):
        with self.assertRaises(ValueError):
            calculate("1e99 ** 5")

    # 验证正常的平方根计算，比较时允许浮点舍入误差。
    def test_normal_calculation(self):
        self.assertAlmostEqual(calculate("2**0.5"), 2**0.5)
