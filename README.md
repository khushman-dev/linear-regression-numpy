# linear-regression-numpy
# Linear Regression from Scratch (NumPy)

A simple implementation of Linear Regression using Gradient Descent built with pure NumPy—no Scikit-Learn.

## How it works
- Generates synthetic linear data (`y = 4x + 7`)
- Initializes `m = 0` and `b = 0`
- Iteratively updates `m` and `b` using partial derivatives of Mean Squared Error (MSE)
- Evaluates final predictions using RMSE

## How to run
```bash
pip install numpy
python linear_regression.py
