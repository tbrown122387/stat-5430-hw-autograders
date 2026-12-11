import numpy as np
import pandas as pd

x_train = pd.read_csv("X_train.txt", sep=r"\s+", header=None)
y_train = pd.read_csv("y_train.txt", sep=r"\s+", header=None)


def standardize(arr):
    values = np.asarray(arr, dtype=float)
    return (values - values.mean()) / values.std(ddof=1)


x_train = x_train.apply(standardize)


def euclid_dist(arr1, arr2):
    return np.abs(np.asarray(arr1) - np.asarray(arr2)).sum()


# Deliberately wrong prediction. For the bundled data, the first row's label
# happens to equal the correct neighbor majority, so using it would let this
# failing sample pass q6 by coincidence.
my_predict = 1
