# Mean-Variance-Standard Deviation Calculator

Takes a list of nine numbers, reshapes it into a 3x3 NumPy matrix, and returns the mean, variance, standard deviation, max, min and sum for the columns, the rows and the flattened matrix.

This is project 1 of the five freeCodeCamp **Data Analysis with Python** certification projects. The notebook holds the solution and freeCodeCamp's grading tests, adapted so they run inside the notebook.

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
| `1-Mean-Variance-Standard-Deviation-Calculator.ipynb` | The notebook: solution cells plus freeCodeCamp's grading tests, adapted to run in the notebook |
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

- The tests in the last cell are freeCodeCamp's grading tests adapted to run in the notebook: the same three cases and the same expected values, with the module imported and the runner replaced. They are not the boilerplate file byte for byte. The CI job runs this repository's own suite in `test_mean_var_std.py`, not freeCodeCamp's.
- The data is the freeCodeCamp boilerplate data set, not personal data.

## The working module

The notebook is the answer as freeCodeCamp wants it. `mean_var_std.py` is the same calculation as a plain module you can import, run, and test without a notebook:

```bash
python mean_var_std.py          # prints the six statistics for [0..8] as JSON
python -m unittest -v           # 9 tests, no notebook, no data
```

It validates the input length, reshapes with NumPy, and returns plain Python floats so the result serialises to JSON. Tested values: mean `[[3,4,5],[1,4,7],4]`, variance `[[6,6,6],[0.666...],[6.666...]]`, max `[[6,7,8],[2,5,8],8]`, sum `[[9,12,15],[3,12,21],36]`.

## Interview question

**Why return lists of floats instead of NumPy arrays?**

Because the boundary of a function is a contract, and a NumPy array is a type the caller now has to know about. Lists serialise to JSON with no encoder, print readably, and compare cleanly in a test. The cost is a copy; at nine numbers that cost is nothing, and at a size where it mattered the caller would be passing arrays in anyway.
