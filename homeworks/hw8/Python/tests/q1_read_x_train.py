OK_FORMAT = True

test = {
    "name": "q1_read_x_train",
    "points": 1,
    "suites": [
        {
            "cases": [
                {
                    "code": r"""
                    >>> import pandas as pd
                    >>> isinstance(x_train, pd.DataFrame)
                    True
                    >>> x_train.shape == (7352, 561)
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
