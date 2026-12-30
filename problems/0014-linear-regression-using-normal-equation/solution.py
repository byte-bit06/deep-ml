import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    XT = np.transpose(X)

    theta = np.linalg.inv(XT @ X)@XT @ y

    return theta