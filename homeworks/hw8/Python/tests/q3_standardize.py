OK_FORMAT = True

test = {
    "name": "q3_standardize",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> import numpy as np
                    >>> values = np.array([-3.0, -1.0, 2.0, 8.0])
                    >>> expected = (values - values.mean()) / np.sqrt(((values - values.mean()) ** 2).sum() / len(values))
                    >>> result = standardize(values)
                    >>> np.allclose(result, expected)
                    True
                    >>> bool(np.isclose(np.mean(result), 0) and np.isclose(np.std(result, ddof=0), 1))
                    True
                    >>> bool(np.allclose(standardize([-2.0, 0.0, 2.0]), [-np.sqrt(1.5), 0.0, np.sqrt(1.5)]))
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
