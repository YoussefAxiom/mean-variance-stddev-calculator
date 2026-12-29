# Mean-Variance-Standard Deviation Calculator

Takes a list of nine numbers, reshapes it into a 3x3 NumPy matrix, and returns the mean, variance, standard deviation, max, min and sum for the columns, the rows and the flattened matrix.

This is project 2 of the four freeCodeCamp **Data Analysis with Python** certification projects. The notebook holds the solution and the official freeCodeCamp unit tests that grade it.

## What it does

- Input is a flat list of exactly nine numbers; anything else raises `ValueError("List must contain nine numbers.")`
- The list is reshaped to a 3x3 matrix with NumPy
- Each statistic is returned three times: down the columns (axis 0), across the rows (axis 1), and for the whole matrix
- Output is plain Python lists, so it serialises to JSON without extra work

## Data

No data file: the input is the list passed to `calculate()`.

## Files

| File | What it is |
| --- | --- |
| `1-Mean-Variance-Standard-Deviation-Calculator.ipynb` | The notebook: solution cells plus the official freeCodeCamp test suite |
| `requirements.txt` | The packages the notebook imports |

## Run it

```bash
pip install -r requirements.txt
jupyter notebook 1-Mean-Variance-Standard-Deviation-Calculator.ipynb
```

The notebook reads its data over HTTP from the freeCodeCamp boilerplate repository, so the first run needs an internet connection. After that the data is cached by pandas in the kernel only; nothing is written to disk.

## Notebook

The same notebook is also on Google Colab: https://colab.research.google.com/drive/1HQrA6iV7qHlU-NdqqLxEzAXzMvwmOyJz

## Notes

- The tests in the last cell are the ones freeCodeCamp ships with the project, unmodified.
- The data is the freeCodeCamp boilerplate data set, not personal data.
