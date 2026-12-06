import numpy as np
import sklearn.datasets as ds
data, labels = ds.make_moons(n_samples=150,
                            shuffle=True,
                            noise=0.19,
                            random_state=None)

data += np.array(-np.ndarray.min(data[:,0]),
-np.ndarray.min(data[:,1]))

print(np.ndarray.min(data[:,0]), np.ndarray.min(data[:,1]))


import matplotlib.pyplot as plt
fig, ax = plt.subplots()

ax.scatter(data[labels==0, 0], data[labels==0, 1],
c='orange', s=40, label='oranges')

ax.scatter(data[labels==1, 0], data[labels==1, 1],
c='blue', s=40, label='blues')

ax.set(xlabel='X',
        ylabel='Y',
        title='Moons')

#ax.legend(loc='upper right');

plt.show()