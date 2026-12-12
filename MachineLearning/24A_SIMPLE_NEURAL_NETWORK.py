import os

import importlib.util
import numpy as np
import matplotlib.pyplot as plt


def points_within_circle(radius,
    center=(0, 0),
    number_of_points=100):
    center_x, center_y = center
    r = radius * np.sqrt(np.random.random((number_of_points,)))
    theta = np.random.random((number_of_points,)) * 2 * np.pi
    x = center_x + r * np.cos(theta)
    y = center_y + r * np.sin(theta)
    return x, y

X = np.arange(0, 8)
fig, ax = plt.subplots()
oranges_x, oranges_y = points_within_circle(1.6, (5, 2), 100)
lemons_x, lemons_y = points_within_circle(1.9, (2, 5), 100)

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