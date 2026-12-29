# ft_linear_regression

An implementation of linear regression using gradient descent in Python.
The program estimates a car's price from its mileage using the dataset in
`data.csv`.

## How it works

The relationship is modeled as:

```text
price = theta0 + (theta1 * mileage)
```

`theta0` and `theta1` are learned from the mileage and price columns in
`data.csv`. Before training, mileage values are normalized to a range between
0 and 1. The program then performs 1,000 iterations of gradient descent with a
learning rate of `0.1`.

After training, the parameters are converted back to the original mileage scale
and passed to `predict.py`. The program also displays:

- a regression line and the training data in a matplotlib chart;
- the coefficient of determination (R-squared) in the terminal.

## Dataset

`data.csv` contains one car per row:

| Column | Description |
| --- | --- |
| `km` | Mileage in kilometers |
| `price` | Price |

The current dataset contains 24 samples. It can be replaced with another CSV
as long as it keeps the `km,price` header and numeric values.

## Requirements

- Python 3
- `pandas`
- `matplotlib`

Install the Python dependencies with:

```bash
python3 -m pip install pandas matplotlib
```

## Usage

Run the program from the project directory:

```bash
python3 train.py
```

Enter a mileage when prompted. For example:

```text
From which mileage do you want an estimated price ?
100000
```

The prediction is printed in the terminal. Close the matplotlib window to exit
the program.

### Standalone prediction

`predict.py` can also be started directly:

```bash
python3 predict.py
```

Direct execution uses the default values `theta0 = 0` and `theta1 = 0`, so it
returns `0` for every mileage. It is primarily a helper called by `train.py`
after training.

## Project structure

```text
.
├── data.csv    # Training data
├── train.py    # Trains the model and displays the result
├── predict.py  # Prompts for a mileage and displays a prediction
└── readme.md   # Project documentation
```

## Files

- `train.py` reads `data.csv`, normalizes mileage, runs gradient descent,
  converts the learned parameters back to the original scale, and evaluates
  the model with R-squared.
- `predict.py` accepts the two theta values and asks the user for a mileage.

## Limitations

- This is a single-variable linear model.
- No trained parameters are persisted; training runs again each time
  `train.py` starts.
- Invalid CSV structure or non-numeric input can cause the program to report
  an error rather than continue.