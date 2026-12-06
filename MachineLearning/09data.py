

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs

a = np.array( [[1, 2], [3, 4]])
b = np.array( [5, 6])
b = b.reshape((b.shape[0], 1))
print(b)

x = np.concatenate( (a, b), axis=1)
x
print(x)
centers = [[2, 3], [4, 5], [7, 9]]
data, labels = make_blobs(n_samples=1000,
                centers=np.array(centers),
                random_state=1)

labels = labels.reshape((labels.shape[0],1))
all_data = np.concatenate((data, labels), axis=1)
print(all_data[:7])

np.savetxt("squirrels.txt",all_data,fmt=['%.3f', '%.3f', '%1d'])
all_data[:10]

