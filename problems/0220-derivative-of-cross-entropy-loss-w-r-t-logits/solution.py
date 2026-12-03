import numpy as np

def softmax(logits):
    """
    Compute the softmax probabilities from a list or NumPy array of logits.

    Args:
        logits: List or NumPy array of raw scores.

    Returns:
        NumPy array of probabilities.
    """
    logits = np.array(logits)

    # Numerical stability: subtract the maximum logit
    exp_values = np.exp(logits - np.max(logits))

    return exp_values / np.sum(exp_values)

def minus(array1,array2):

	results = []

	for i in range(0,len(array1)):
		results.append(array1[i]-array2[i])

	return results

def cross_entropy_derivative(logits: list[float], target: int) -> list[float]:
	"""
	Compute the derivative of cross-entropy loss with respect to logits.
	
	Args:
		logits: Raw model outputs (before softmax)
		target: Index of the true class (0-indexed)
		
	Returns:
		Gradient vector where gradient[i] = dL/d(logits[i])
	"""
	results = []
	for i in range(0,len(logits)):
		if i == target:
			results.append(1)
		else:
			results.append(0)
	
	return minus(softmax(logits), results)

	