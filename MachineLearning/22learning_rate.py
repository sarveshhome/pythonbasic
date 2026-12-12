import numpy as np
import matplotlib.pyplot as plt
from itertools import repeat
from random import shuffle

## Machine Learning में Linear Classifier और Decision Boundary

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

X = np.arange(0, 8)
fig, ax = plt.subplots()
ax.scatter(oranges_x,
            oranges_y,
            c="orange",
            label="oranges")
ax.scatter(lemons_x,lemons_y,
                    c="y",
                    label="lemons")


fruits = list(zip(oranges_x,
                oranges_y,
                repeat(0, len(oranges_x))))
fruits += list(zip(lemons_x,
                    lemons_y,
                    repeat(1, len(oranges_x))))
shuffle(fruits)

def adjust(learning_rate=0.3, slope=0.3):
    line = None
    counter = 0
    for x, y, label in fruits:
        res = slope * x - y
        #print(label, res)
        if label == 0 and res < 0:
            # point is above line but should be below
            # => increment slope
            slope += learning_rate
            counter += 1
            ax.plot(X, slope * X,linewidth=2, label=str(counter))
        elif label == 1 and res > 0:
            # point is below line but should be above
            # => decrement slope
            #print(res, label)
            slope -= learning_rate
            counter += 1
            ax.plot(X, slope * X,
            linewidth=2, label=str(counter))
    return slope

slope = adjust()
ax.plot(X,
    slope * X,
    linewidth=2)
ax.legend()
ax.grid()
plt.show()

# summary: This code generates two classes of random data points (oranges and lemons) and implements a simple Perceptron-like algorithm to classify them. It initializes a linear decision boundary and iteratively adjusts the slope based on misclassified points, ultimately drawing the final decision boundary that separates the two classes.

##This example demonstrates a simple Perceptron-like classification algorithm. 
# We generate two classes of random data points, assign labels to them, and initialize a linear decision boundary. 
# The algorithm checks each point and adjusts the slope based on misclassification. 
# Finally, it draws a decision boundary to separate the two classes.

### key points: Perceptron algorithm, learning_rate up, learning_rate down, slope up, slope down, 
                # decision boundary, classification, random data points, oranges and lemons, 
                # linear classifier, iterative adjustment


