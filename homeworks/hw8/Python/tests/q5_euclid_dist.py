OK_FORMAT = True

test = {
    "name": "q5_euclid_dist",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> import numpy as np
                    >>> bool(np.isclose(euclid_dist([0, 0], [3, 4]), 5))
                    True
                    >>> bool(np.isclose(euclid_dist(np.array([-1, 2, 4]), np.array([2, -2, 4])), 5))
                    True
                    >>> bool(np.isclose(euclid_dist([1.5, -2.5], [1.5, -2.5]), 0))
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
