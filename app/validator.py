import ast
import math
import re

ALLOWED_OPERATORS = (
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.FloorDiv,
    ast.Pow,
)

MAX_EXPRESSION_LENGTH = 200
MAX_AST_NODES = 100


def normalize_expression(expression):
    expression = expression.replace("×", "*").replace("÷", "/").replace("−", "-")

    expression = re.sub(
        r"(?<=[0-9)])\s*%(?=\s*(?:[+\-*/()]|$))",
        "/100",
        expression
    )

    return expression


def validate_expression(expression):
    if not expression or not expression.strip():
        raise ValueError("Expression cannot be empty.")

    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise ValueError("Expression is too long.")

    normalized = normalize_expression(expression)

    try:
        tree = ast.parse(normalized, mode="eval")
    except (SyntaxError, ValueError, TypeError):
        raise ValueError("Invalid mathematical expression.")

    if sum(1 for _ in ast.walk(tree)) > MAX_AST_NODES:
        raise ValueError("Expression is too complex.")

    def check_node(node):
        if isinstance(node, ast.Expression):
            check_node(node.body)

        elif isinstance(node, ast.Constant):
            if isinstance(node.value, bool):
                raise ValueError("Invalid numerical value.")

            if not isinstance(node.value, (int, float)):
                raise ValueError("Only numbers are allowed.")

            if not math.isfinite(node.value):
                raise ValueError("Invalid numerical value.")

        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, ALLOWED_OPERATORS):
                raise ValueError("Unsupported mathematical operator.")

            check_node(node.left)
            check_node(node.right)

            if isinstance(node.op, ast.Pow):
                if not isinstance(node.right, ast.Constant):
                    raise ValueError("Complex powers are not supported.")

                if abs(node.right.value) > 100:
                    raise ValueError("Exponent is too large.")

        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, (ast.UAdd, ast.USub)):
                raise ValueError("Invalid unary operator.")

            check_node(node.operand)

        else:
            raise ValueError("Invalid mathematical expression.")

    check_node(tree)
    return tree

