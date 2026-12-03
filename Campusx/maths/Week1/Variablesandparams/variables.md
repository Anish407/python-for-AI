# Month 1 · Week 1 · Lesson 1
## Variables, expressions, and a first prediction

This lesson introduces algebra notation through a student-marks example. It is a small companion to the 52-week roadmap; the roadmap remains in `README.md`.

## Notation

- `x`: input feature, here study hours.
- `y`: observed target, here actual exam marks.
- `ŷ` (“y-hat”): a model's predicted marks.
- `w`: model weight; it controls how much the prediction changes per study hour.
- `b`: bias/intercept; the prediction when study hours are zero.
- `=`: both sides have the same value. An **expression** has values and operations (such as `10x + 15`); an **equation** states that two expressions are equal (such as `y = 10x + 15`).

`x` and `y` describe data for a particular example. `w` and `b` are model parameters: values chosen or learned to define the prediction rule.

## Worked example

Suppose a simple rule predicts 10 extra marks per study hour, starting at 15 marks:

```text
ŷ = 10x + 15
```

For `x = 5` hours:

```text
ŷ = 10(5) + 15 = 50 + 15 = 65 marks
```

Here `w = 10` marks/hour and `b = 15` marks. These numbers are illustrative, not fitted to data. Units help interpret the rule: hours multiplied by marks/hour gives marks, and `b` is already in marks.

(x) = number of hours a student studies.
(y) = predicted exam marks.
(10) = additional predicted marks for each extra study hour.
(15) = predicted marks when study hours are zero.

## Tiny dataset

Each row is one student. Study hours are the feature (`x`); exam marks are the target (`y`).

| Student | Study hours, x | Actual marks, y |
|---|---:|---:|
| A | 1 | 50 |
| B | 2 | 55 |
| C | 3 | 65 |
| D | 4 | 70 |
| E | 5 | 80 |

As arrays, the five rows are aligned by index: `x[0] = 1` and `y[0] = 50` both refer to Student A.

```python
import numpy as np

X = np.array([[1], [2], [3], [4], [5]], dtype=float)  # shape (5, 1): 5 rows, 1 feature
y = np.array([50, 55, 65, 70, 80], dtype=float)      # shape (5,): one target per row
```

## Mean-prediction baseline

A baseline is a simple reference prediction. Predict the training-set mean for every student:

```text
mean(y) = (50 + 55 + 65 + 70 + 80) / 5 = 330 / 5 = 66
```

So the baseline prediction is `ŷ = 66` marks for each row. Residual (prediction error, actual minus predicted) is `y - ŷ`: `[-16, -11, -1, 4, 14]`. Their sum is zero. The sum of squared errors is `256 + 121 + 1 + 16 + 196 = 590` marks².

```python
y = np.array([50, 55, 65, 70, 80], dtype=float)
y_hat = np.full(y.shape, y.mean())
residuals = y - y_hat
sse = np.sum(residuals ** 2)
print(y.mean(), residuals, sse)  # 66.0, [-16. -11. -1.  4. 14.], 590.0
```

The mean baseline is a useful starting point, not a trained regression model. When evaluating future data, calculate the baseline mean from training data only.
