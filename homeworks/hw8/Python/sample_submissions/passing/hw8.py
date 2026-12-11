import numpy as np
import pandas as pd
from collections import Counter

x_train = pd.read_csv("X_train.txt", sep=r"\s+", header=None)
y_train = pd.read_csv("y_train.txt", sep=r"\s+", header=None)


def standardize(arr):
    values = np.asarray(arr, dtype=float)
    return (values - values.mean()) / values.std(ddof=0)


x_train = x_train.apply(standardize)


def euclid_dist(arr1, arr2):
    difference = np.asarray(arr1) - np.asarray(arr2)
    return np.sqrt(np.sum(difference ** 2))


distances = x_train.apply(
    lambda row: euclid_dist(x_train.iloc[0], row), axis=1
)
nearest_rows = distances.iloc[1:].nsmallest(5).index
my_predict = Counter(y_train.iloc[nearest_rows, 0]).most_common(1)[0][0]
