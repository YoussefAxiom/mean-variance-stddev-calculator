"""The calculation behind the freeCodeCamp mean-variance-standard deviation project.

Kept as a plain module so the notebook, a test and a shell can all call the same code.
"""

import numpy as np


def calculate(numbers):
    """Return mean, variance, standard deviation, max, min and sum of a 3x3 matrix.

    Each statistic comes back three times: down the columns (axis 0), across the rows
    (axis 1), and for the flattened matrix. Values are plain Python floats so the
    result serialises to JSON without a custom encoder.
    """
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(numbers, dtype=float).reshape(3, 3)

    def flat(values):
        return [float(value) for value in np.ravel(values)]

    return {
        "mean": [flat(matrix.mean(axis=0)), flat(matrix.mean(axis=1)), float(matrix.mean())],
        "variance": [flat(matrix.var(axis=0)), flat(matrix.var(axis=1)), float(matrix.var())],
        "standard deviation": [flat(matrix.std(axis=0)), flat(matrix.std(axis=1)), float(matrix.std())],
        "max": [flat(matrix.max(axis=0)), flat(matrix.max(axis=1)), float(matrix.max())],
        "min": [flat(matrix.min(axis=0)), flat(matrix.min(axis=1)), float(matrix.min())],
        "sum": [flat(matrix.sum(axis=0)), flat(matrix.sum(axis=1)), float(matrix.sum())],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(calculate(list(range(9))), indent=2))
