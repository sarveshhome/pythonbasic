import matplotlib.pyplot as plt
import numpy as np
colours = ('green', 'red', 'blue', 'magenta', 'yellow', 'cyan')
n_classes = 3
fig, ax = plt.subplots()

file_data = np.loadtxt("squirrels.txt")
data = file_data[:,:-1]
labels = file_data[:,2:]
labels = labels.reshape((labels.shape[0]))

for n_class in range(0, n_classes):
        ax.scatter(data[labels==n_class, 0], data[labels==n_class,1],
        
        c=colours[n_class], s=10, label=str(n_class))
ax.set(xlabel='Night Vision',
        ylabel='Fur color from sandish to black, 0 to 10 ',
        title='Sahara Virtual Squirrel')

ax.legend(loc='upper right')

plt.show()