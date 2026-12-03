import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    """

    # Start from the innermost function input
    val = x
    grad = 1.0

    for f in reversed(functions):
        if f == "square":
            grad = 2 * val * grad
            val = val ** 2

        elif f == "sin":
            grad = np.cos(val) * grad
            val = np.sin(val)

        elif f == "exp":
            grad = np.exp(val) * grad
            val = np.exp(val)

        elif f == "log":
            grad = (1 / val) * grad
            val = np.log(val)

        else:
            raise ValueError(f"Unknown function: {f}")

    return grad