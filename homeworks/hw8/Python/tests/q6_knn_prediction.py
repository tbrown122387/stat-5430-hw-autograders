OK_FORMAT = True

test = {
    "name": "q6_knn_prediction",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> import numpy as np
                    >>> from collections import Counter
                    >>> values = x_train.to_numpy()
                    >>> distances = np.linalg.norm(values - values[0], axis=1)
                    >>> distances[0] = np.inf
                    >>> nearest_rows = np.argsort(distances)[:5]
                    >>> neighbor_labels = y_train.iloc[nearest_rows, 0].tolist()
                    >>> counts = Counter(neighbor_labels)
                    >>> most_common_count = max(counts.values())
                    >>> modes = {label for label, count in counts.items() if count == most_common_count}
                    >>> np.isscalar(my_predict) and my_predict in modes
                    True
                    """,
                    "hidden": True,
                },
            ],
            "scored": True,
            "type": "doctest",
        },
    ],
}
