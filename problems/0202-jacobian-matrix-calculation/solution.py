import numpy as np

def jacobian_matrix(f, x: list[float], h: float = 1e-5) -> list[list[float]]:
    # Evaluate the function at the original point
    original = f(x)

    m = len(original)   # Number of outputs
    n = len(x)          # Number of inputs

    # Create an m x n matrix filled with zeros
    J = [[0.0 for _ in range(n)] for _ in range(m)]

    # Compute one column at a time
    for j in range(n):

        # Make a copy of the input point
        x_new = x.copy()

        # Perturb only the j-th variable
        x_new[j] += h

        # Evaluate the function at the perturbed point
        new_output = f(x_new)

        # Compute the partial derivatives
        for i in range(m):
            J[i][j] = (new_output[i] - original[i]) / h

    return J