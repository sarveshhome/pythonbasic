#READING THE DATA AND CONVERSION BACK INTO 'DATA' AND 'LABELS'
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs

file_data = np.loadtxt("squirrels.txt")
data = file_data[:,:-1]
labels = file_data[:,2:]
labels = labels.reshape((labels.shape[0]))
print(data[:7])
print(labels[:7])