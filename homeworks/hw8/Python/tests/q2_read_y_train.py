OK_FORMAT = True

test = {
    "name": "q2_read_y_train",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> import numpy as np
                    >>> import pandas as pd
                    >>> isinstance(y_train, pd.DataFrame)
                    True
                    >>> y_train.shape == (7352, 1)
                    True
                    >>> labels = y_train.iloc[:, 0].to_numpy()
                    >>> np.array_equal(labels, np.loadtxt("y_train.txt", dtype=int))
                    True
                    >>> set(labels) == {1, 2, 3, 4, 5, 6}
                    True
                    """,
                    "hidden": False,
                },
            ],
            "scored": True,
            "type": "doctest",
        },
    ],
}
