import unittest

from tools import calculate, run_tool


class CalculatorTests(unittest.TestCase):
    # 括号中的加法应先于外层除法执行。
    def test_basic_arithmetic(self):
        self.assertEqual(calculate("(18 + 24) / 7"), 6)

    # 没有括号时，乘法优先于加法。
    def test_operator_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)

    # 区分数字前的正负号与两个数字之间的加减运算。
    def test_unary_operators(self):
        self.assertEqual(calculate("-5 + +2"), -3)

    # 这段字符串只作为测试输入，计算器应拒绝其中的函数调用。
    def test_rejects_code_execution(self):
        with self.assertRaises(ValueError):
            calculate("__import__('os').system('echo unsafe')")

    # 整除符号 // 属于 Python 语法，但不在计算器允许的运算符中。
    def test_rejects_unknown_syntax(self):
        with self.assertRaises(ValueError):
            calculate("2 // 3")

    # 除零错误应转换为统一的 ValueError。
    def test_rejects_division_by_zero(self):
        with self.assertRaises(ValueError):
            calculate("1 / 0")

    # 在解析前拒绝超过 200 个字符的表达式。
    def test_rejects_long_expression(self):
        with self.assertRaises(ValueError):
            calculate("1+" * 120 + "1")

    # 通过工具入口调用计算器时，结果应转换为字符串。
    def test_tool_dispatch(self):
        self.assertEqual(run_tool("calculate", {"expression": "7 * 8"}), "56")

    # 即使必填字段合法，也不允许传入额外字段。
    def test_tool_argument_validation(self):
        with self.assertRaises(ValueError):
            run_tool("calculate", {"expression": "1+1", "extra": True})

    # 拒绝未注册的工具名称。
    def test_unknown_tool(self):
        with self.assertRaises(ValueError):
            run_tool("run_shell", {})


if __name__ == "__main__":
    unittest.main()
