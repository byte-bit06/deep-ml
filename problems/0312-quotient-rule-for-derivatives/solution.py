import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
        
    Raises:
        ZeroDivisionError: If h(x) == 0.
    """
    # Evaluate g(x) and h(x)
    g = np.polyval(g_coeffs, x)
    h = np.polyval(h_coeffs, x)

    if np.isclose(h, 0):
        raise ZeroDivisionError("The denominator evaluates to zero at x.")

    # Compute derivative coefficients
    g_prime_coeffs = np.polyder(g_coeffs)
    h_prime_coeffs = np.polyder(h_coeffs)

    # Evaluate derivatives
    g_prime = np.polyval(g_prime_coeffs, x)
    h_prime = np.polyval(h_prime_coeffs, x)

    # Quotient rule: (g'h - gh') / h^2
    return (g_prime * h - g * h_prime) / (h ** 2)