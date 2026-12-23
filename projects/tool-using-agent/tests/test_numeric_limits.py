import unittest

from tools import calculate


class NumericLimitTests(unittest.TestCase):
    def test_non_finite_literal(self):
        with self.assertRaises(ValueError):
            calculate("1e999")

    def test_oversized_literal(self):
        with self.assertRaises(ValueError):
            calculate("1e101")

    def test_complex_result(self):
        with self.assertRaises(ValueError):
            calculate("(-1)**0.5")

    def test_overflow(self):
        with self.assertRaises(ValueError):
            calculate("1e99 ** 5")

    def test_normal_calculation(self):
        self.assertAlmostEqual(calculate("2**0.5"), 2**0.5)
