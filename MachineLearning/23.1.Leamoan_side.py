import numpy as np
import matplotlib.pyplot as plt
from itertools import repeat
from random import shuffle

def points_within_circle(radius, center=(0, 0), number_of_points=100):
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

ax.scatter(oranges_x, oranges_y, c="orange", label="oranges")
ax.scatter(lemons_x, lemons_y, c="y", label="lemons")

fruits = list(zip(oranges_x, oranges_y, repeat(0, len(oranges_x))))
fruits += list(zip(lemons_x, lemons_y, repeat(1, len(lemons_x))))

def adjust(learning_rate=0.2, slope=3, epochs=50):
    for epoch in range(epochs):
        shuffle(fruits) # हर चक्कर में क्रम बदलो
        mistakes = 0
        for x, y, label in fruits:
                res = slope * x - y
        if label == 0 and res < 0:
                slope += learning_rate
                mistakes += 1
        elif label == 1 and res > 0:
                slope -= learning_rate
                mistakes += 1
        if mistakes == 0: # कोई गलती नहीं, तो रुक जाओ
                print("रुक गया, epoch:", epoch + 1)
        break
    return slope

slope = adjust(learning_rate=0.2, slope=3, epochs=50)

ax.plot(X, slope * X, linewidth=2, label="final line")
ax.legend()
ax.grid()
plt.show()
print(slope)