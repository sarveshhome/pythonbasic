import numpy as np
import sklearn.datasets as ds
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs

data, labels = make_blobs(n_samples=100,
                cluster_std = 0.5,
                centers=[[1, 4] ,[4, 1]],
                random_state=1)

fig, ax = plt.subplots()

colours = ["orange", "green"]
label_name = ["Tigers", "Lions"]
for label in range(0, 2):
        ax.scatter(data[labels==label, 0], data[labels==label, 1],
        c=colours[label], s=40, label=label_name[label])

ax.set(xlabel='X',
        ylabel='Y',
        title='dataset')

ax.legend(loc='upper right')

plt.show()