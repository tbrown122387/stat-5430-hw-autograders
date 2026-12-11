OK_FORMAT = True

test = {
    "name": "q4_standardize_x_train",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> import numpy as np
                    >>> raw_x = np.loadtxt("X_train.txt")
                    >>> means = raw_x.mean(axis=0)
                    >>> population_sd = raw_x.std(axis=0, ddof=0)
                    >>> expected_x = (raw_x - means) / population_sd
                    >>> x_train.shape == raw_x.shape
                    True
                    >>> np.allclose(x_train.to_numpy(), expected_x, atol=1e-8)
                    True
                    >>> np.allclose(x_train.mean(axis=0).to_numpy(), 0, atol=1e-10)
                    True
                    >>> np.allclose(x_train.std(axis=0, ddof=0).to_numpy(), 1, atol=1e-8)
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
