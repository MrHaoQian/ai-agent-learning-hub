"""Explicit, local tools available to the agent. No eval or shell execution."""

import ast
import math
import operator
from datetime import datetime


_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}
_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _validate_number(value):
    if type(value) not in (int, float):
        raise ValueError("Only real numbers are supported.")
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("Non-finite numbers are not supported.")
    if abs(value) > 1e100:
        raise ValueError("Result is too large.")
    return value


def _evaluate_node(node):
    """Evaluate only a small, allowlisted arithmetic AST."""
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return _validate_number(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent is too large (maximum absolute value: 10).")
        result = _BINARY_OPERATORS[type(node.op)](left, right)
        return _validate_number(result)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        return _validate_number(_UNARY_OPERATORS[type(node.op)](_evaluate_node(node.operand)))
    raise ValueError("Only numbers and basic arithmetic operators are allowed.")


def calculate(expression):
    """Calculate a basic arithmetic expression without executing arbitrary code."""
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Expression must be a non-empty string.")
    if len(expression) > 200:
        raise ValueError("Expression is too long.")
    try:
        tree = ast.parse(expression, mode="eval")
        result = _evaluate_node(tree.body)
    except (SyntaxError, ZeroDivisionError, OverflowError) as exc:
        raise ValueError(f"Invalid arithmetic expression: {exc}") from exc
    return result


def get_current_time():
    """Return the machine's current local time."""
    return datetime.now().astimezone().isoformat(timespec="seconds")


def run_tool(name, arguments):
    """Dispatch only registered tools and validate their arguments."""
    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be a JSON object.")

    if name == "calculate":
        if set(arguments) != {"expression"}:
            raise ValueError("calculate expects exactly one argument: expression.")
        return str(calculate(arguments["expression"]))

    if name == "get_current_time":
        if arguments:
            raise ValueError("get_current_time takes no arguments.")
        return get_current_time()

    raise ValueError(f"Unknown tool: {name}")


TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluate a basic arithmetic expression. Use this for exact arithmetic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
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
            "description": "Get the current local date and time of the machine running this program.",
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False,
            },
        },
    },
]
