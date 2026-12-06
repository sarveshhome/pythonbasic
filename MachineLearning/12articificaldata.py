import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.model_selection import train_test_split

# Data generate karna
n_classes = 4
data, labels = make_blobs(n_samples=1000,
                          centers=n_classes,
                          random_state=100)

# Train-test split
data_sets = train_test_split(data,
                             labels,
                             train_size=0.8,
                             test_size=0.2,
                             random_state=42
                             )  
                    # guarantees same output for every run

train_data, test_data, train_labels, test_labels = data_sets

# Shapes check karne ke liye (optional)
print("Train data shape:", train_data.shape)
print("Test data shape:", test_data.shape)
print("Train labels shape:", train_labels.shape)
print("Test labels shape:", test_labels.shape)


# import model
from sklearn.neighbors import KNeighborsClassifier
# create classifier
knn = KNeighborsClassifier(n_neighbors=8)
# train
knn.fit(train_data, train_labels)
# test on test data:
calculated_labels = knn.predict(test_data)
calculated_labels

print("Calculated labels:", calculated_labels)

from sklearn import metrics
print("Accuracy:", metrics.accuracy_score(test_labels, calculated_labels))