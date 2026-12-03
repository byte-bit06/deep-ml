import numpy as np

def activation_derivatives(x: float) -> dict[str, float]:
	"""
	Compute the derivatives of Sigmoid, Tanh, and ReLU at a given point x.
	
	Args:
		x: Input value
		
	Returns:
		Dictionary with keys 'sigmoid', 'tanh', 'relu' and their derivative values
	"""
	dic = {
		"sigmoid": 0,
		"tanh": 0,
		"relu": 0
	}
	sigmoid = lambda x: 1 / (1 + np.exp(-x))
	dsigmoid = lambda x: sigmoid(x) * (1 - sigmoid(x))

	tanh = lambda x: 1-np.tanh(x)**2

	relu_derivative = lambda x: 1 if x > 0 else 0

	dic['sigmoid'] = dsigmoid(x)

	dic['tanh'] = tanh(x)

	dic['relu'] = relu_derivative(x)

	return dic