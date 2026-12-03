import numpy as np

def softmax_derivative(x: list[float]) -> list[list[float]]:
	"""
	Compute the Jacobian matrix of the softmax function.
	
	Args:
		x: Input vector of real numbers
		
	Returns:
		Jacobian matrix J where J[i][j] = d(softmax_i)/d(x_j)
	"""
	softmax = lambda x: np.exp(x) / np.sum(np.exp(x))

	softmax_array = softmax(x)

	J = [[0 for _ in range(len(x))] for _ in range(len(x))]

	for i in range(0,len(x)):
		for j in range(0,len(x)):
			if i == j:
				J[i][j] = softmax_array[i] * (1 - softmax_array[i])
			else:
				J[i][j] = -softmax_array[i] * softmax_array[j]


	return J