from typing import Callable

def compute_hessian(
    f: Callable[[list[float]], float],
    point: list[float],
    h: float = 1e-5
) -> list[list[float]]:

    n = len(point)

    # Create an n x n matrix
    H = [[0.0 for _ in range(n)] for _ in range(n)]

    # Evaluate f at the original point once
    f0 = f(point)

    # ------------------------
    # Diagonal entries
    # ------------------------
    for i in range(n):

        plus = point.copy()
        minus = point.copy()

        plus[i] += h
        minus[i] -= h

        H[i][i] = (
            f(plus)
            - 2 * f0
            + f(minus)
        ) / (h * h)

    # ------------------------
    # Off-diagonal entries
    # ------------------------
    for i in range(n):
        for j in range(i + 1, n):

            pp = point.copy()
            pm = point.copy()
            mp = point.copy()
            mm = point.copy()

            # x_i + h, x_j + h
            pp[i] += h
            pp[j] += h

            # x_i + h, x_j - h
            pm[i] += h
            pm[j] -= h

            # x_i - h, x_j + h
            mp[i] -= h
            mp[j] += h

            # x_i - h, x_j - h
            mm[i] -= h
            mm[j] -= h

            value = (
                f(pp)
                - f(pm)
                - f(mp)
                + f(mm)
            ) / (4 * h * h)

            H[i][j] = value
            H[j][i] = value   # Hessian is symmetric

    return H