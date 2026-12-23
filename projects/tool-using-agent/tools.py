# 仅开放明确指定的本地工具，不调用 eval 或执行命令行指令。
"""Explicit, local tools available to the agent. No eval or shell execution."""

import ast
import math
import operator
from datetime import datetime


# 将允许的语法树节点映射到运算函数。二元运算有左右两个操作数。
_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}
# 一元正负号只作用于一个操作数，例如 -5 中的负号。
_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _validate_number(value):
    # 精确检查类型，排除布尔值（bool 是 int 的子类）和复数。
    if type(value) not in (int, float):
        raise ValueError("Only real numbers are supported.")
    # 拒绝无穷大和非数值 NaN，再检查数值大小。
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("Non-finite numbers are not supported.")
    if abs(value) > 1e100:
        raise ValueError("Result is too large.")
    return value


def _evaluate_node(node):
    # 递归计算允许的节点。数字常量与每一步的中间结果都要经过数值校验。
    """Evaluate only a small, allowlisted arithmetic AST."""
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return _validate_number(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)
        # 先限制指数的绝对值，避免进入开销过大的幂运算。
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent is too large (maximum absolute value: 10).")
        result = _BINARY_OPERATORS[type(node.op)](left, right)
        return _validate_number(result)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        return _validate_number(_UNARY_OPERATORS[type(node.op)](_evaluate_node(node.operand)))
    # 函数调用、变量访问和未列出的运算符都会在这里被拒绝。
    raise ValueError("Only numbers and basic arithmetic operators are allowed.")


def calculate(expression):
    # 只解析算术表达式，禁止执行任意代码。
    """Calculate a basic arithmetic expression without executing arbitrary code."""
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Expression must be a non-empty string.")
    if len(expression) > 200:
        raise ValueError("Expression is too long.")
    try:
        # 这里的 eval 是解析模式，只生成单个表达式的语法树，不执行表达式。
        tree = ast.parse(expression, mode="eval")
        result = _evaluate_node(tree.body)
    except (SyntaxError, ZeroDivisionError, OverflowError) as exc:
        raise ValueError(f"Invalid arithmetic expression: {exc}") from exc
    return result


def get_current_time():
    # 返回本机当前日期和时间，精确到秒，包含时区偏移量。
    """Return the machine's current local time."""
    return datetime.now().astimezone().isoformat(timespec="seconds")


def run_tool(name, arguments):
    # 只分发已注册的工具，并在执行前检查参数。
    """Dispatch only registered tools and validate their arguments."""
    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be a JSON object.")

    if name == "calculate":
        # 要求字段集合完全相同，同时拒绝缺少参数和多余参数的情况。
        if set(arguments) != {"expression"}:
            raise ValueError("calculate expects exactly one argument: expression.")
        return str(calculate(arguments["expression"]))

    if name == "get_current_time":
        if arguments:
            raise ValueError("get_current_time takes no arguments.")
        return get_current_time()

    raise ValueError(f"Unknown tool: {name}")


# 下方的 JSON Schema 告诉模型如何调用工具。实际执行时仍由 run_tool 检查输入。
TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            # 计算基本算术表达式。需要准确计算时使用此工具。
            "description": "Evaluate a basic arithmetic expression. Use this for exact arithmetic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        # 算术表达式，例如 (18 + 24) / 7。
                        "description": "Arithmetic expression, for example (18 + 24) / 7",
                    }
                },
                "required": ["expression"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            # 获取运行本程序的计算机当前的本地日期和时间。
            "description": "Get the current local date and time of the machine running this program.",
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False,
            },
        },
    },
]
