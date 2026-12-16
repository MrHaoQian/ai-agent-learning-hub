import unittest

from tools import calculate, run_tool


class CalculatorTests(unittest.TestCase):
    def test_basic_arithmetic(self):
        self.assertEqual(calculate("(18 + 24) / 7"), 6)

    def test_operator_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)

    def test_unary_operators(self):
        self.assertEqual(calculate("-5 + +2"), -3)

    def test_rejects_code_execution(self):
        with self.assertRaises(ValueError):
            calculate("__import__('os').system('echo unsafe')")

    def test_rejects_unknown_syntax(self):
        with self.assertRaises(ValueError):
            calculate("2 // 3")

    def test_rejects_division_by_zero(self):
        with self.assertRaises(ValueError):
            calculate("1 / 0")

    def test_rejects_long_expression(self):
        with self.assertRaises(ValueError):
            calculate("1+" * 120 + "1")

    def test_tool_dispatch(self):
        self.assertEqual(run_tool("calculate", {"expression": "7 * 8"}), "56")

    def test_tool_argument_validation(self):
        with self.assertRaises(ValueError):
            run_tool("calculate", {"expression": "1+1", "extra": True})

    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            run_tool("run_shell", {})


if __name__ == "__main__":
    unittest.main()
