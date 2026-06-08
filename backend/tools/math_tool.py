from langchain_core.tools import tool
from sympy import sympify


@tool
def math_solver(expression: str) -> str:
    """
    Solve mathematical expressions using SymPy.
    """

    try:
        result = sympify(expression)

        if hasattr(result, "evalf"):
            return str(result.evalf())

        return str(result)

    except Exception as e:
        return f"Error: {str(e)}"