from sklearn.model_selection import train_test_split
datasets = train_test_split(iris.data,
    iris.target,
    test_size=0.2)
train_data, test_data, train_labels, test_labels = datasets
