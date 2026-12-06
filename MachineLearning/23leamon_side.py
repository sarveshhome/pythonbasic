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
ax.scatter(lemons_x,
            lemons_y,
            c="y",
            label="lemons")

fruits = list(zip(oranges_x,
                oranges_y,
                repeat(0, len(oranges_x))))
fruits += list(zip(lemons_x,
                    lemons_y,
                    repeat(1, len(oranges_x))))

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

slope = adjust(learning_rate=0.2, slope=3)
ax.plot(X,
        slope * X,
        linewidth=2)
ax.legend()
ax.grid()
plt.show()
print(slope)


#summary: This code generates two sets of points representing oranges and lemons within circles, then uses a linear classifier to adjust the slope of a decision boundary based on the position of the points. The final slope is printed after plotting the decision boundary.


### The code implements a very basic form of perceptron-style learning for a linear classifier. 
# It repeatedly adjusts the slope of a line until the two clusters (oranges and lemons) 
# are reasonably separated by that line (the decision boundary).
