import ast
import math
import operator

from app.validator import validate_expression

BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Pow: operator.pow,
}

UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def evaluate_node(node):
    if isinstance(node, ast.Expression):
        return evaluate_node(node.body)

    if isinstance(node, ast.Constant):
        return node.value

    if isinstance(node, ast.BinOp):
        left = evaluate_node(node.left)
        right = evaluate_node(node.right)

        result = BINARY_OPERATORS[type(node.op)](left, right)

        if isinstance(result, complex) or not math.isfinite(result):
            raise ValueError("Result is outside the supported range.")

        return result

    if isinstance(node, ast.UnaryOp):
        value = evaluate_node(node.operand)
        return UNARY_OPERATORS[type(node.op)](value)

    raise ValueError("Unsupported expression.")


def calculate(expression):
    try:
        tree = validate_expression(expression)
        result = evaluate_node(tree)

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return result

    except ZeroDivisionError:
        raise ValueError("Cannot divide by zero.")

    except OverflowError:
        raise ValueError("Result is too large.")

    except (TypeError, ArithmeticError):
        raise ValueError("Unable to calculate expression.")
