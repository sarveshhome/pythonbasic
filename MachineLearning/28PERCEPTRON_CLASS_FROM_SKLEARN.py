import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
n_samples = 50
data, labels = make_blobs(n_samples=n_samples,
    centers=([1.1, 3], [4.5, 6.9]),
    random_state=0)

colours = ('green', 'orange')
fig, ax = plt.subplots()

for n_class in range(2):
    ax.scatter(data[labels==n_class][:, 0],
        data[labels==n_class][:, 1],
        c=colours[n_class],
        s=50,
        label=str(n_class))