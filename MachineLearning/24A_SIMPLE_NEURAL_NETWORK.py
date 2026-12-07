import os

import importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("leamon_side", os.path.join(os.path.dirname(__file__), "23leamon_side.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

oranges_x = mod.oranges_x
oranges_y = mod.oranges_y
lemons_x = mod.lemons_x
lemons_y = mod.lemons_y

class Perceptron:
    def __init__(self, weights):
        """
        'weights' can be a numpy array, list or a tuple with the
        actual values of the weights. The number of input values
        is indirectly defined by the length of 'weights'
        """
        self.weights = np.array(weights)

    def __call__(self, in_data):
        weighted_input = self.weights * in_data
        weighted_sum = weighted_input.sum()
        return weighted_sum


p = Perceptron(weights=[-0.45, 0.5])
for point in zip(oranges_x[:10], oranges_y[:10]):
    res = p(point)
print(res, end=", ")
for point in zip(lemons_x[:10], lemons_y[:10]):
    res = p(point)
print(res, end=", ")

### summary: This code imports the previously defined module `23leamon_side.py`, 
# retrieves the generated points for oranges and lemons, 
# and defines a simple Perceptron class that takes weights as input. 
# The perceptron computes a weighted sum of the input data and prints 
# the results for the first 10 points of both oranges and lemons.