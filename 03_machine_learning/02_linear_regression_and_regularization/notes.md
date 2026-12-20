# Linear Regression & Regularization

## Plain-English Summary

> **One example, one workflow:** These four invented training rows explain the maths; they are too few for reliable model evaluation.

### Sample Dataset: Predict Salary from Experience

Each row represents one worker. Experience is the input (`x`); salary is the target (`y`), measured in thousands of currency units.

| Worker | Experience `x` (years) | Actual salary `y` (thousands) |
| :---: | :---: | :---: |
| A | 1 | 30 |
| B | 2 | 40 |
| C | 3 | 50 |
| D | 4 | 60 |

### 1. Frame the Problem & Fit a Line

I predict a numerical target (`y`, salary) using input features (`X`, experience). For one feature, `prediction = intercept + slope × experience`. The intercept is the prediction at zero; the slope is the predicted change for one extra year. With several features, I add one weighted term for each. A coefficient describes an association with other inputs held fixed, not proof of causation.

**Ordinary least squares (OLS)** chooses coefficients that minimize training squared errors. First, find the training averages:

```text
Average experience = (1 + 2 + 3 + 4) / 4 = 2.5 years
Average salary     = (30 + 40 + 50 + 60) / 4 = 45 thousand
```

A **deviation** here is a value minus its column's average. To find the slope, multiply each experience deviation by its matching salary deviation. Also square each experience deviation:

| Worker | Experience deviation | Salary deviation | Product | Experience deviation squared |
| :---: | ---: | ---: | ---: | ---: |
| A | −1.5 | −15 | 22.5 | 2.25 |
| B | −0.5 | −5 | 2.5 | 0.25 |
| C | 0.5 | 5 | 2.5 | 0.25 |
| D | 1.5 | 15 | 22.5 | 2.25 |
| **Total** | | | **50** | **5** |

Divide the product total by the squared-deviation total. Then use the averages to find the intercept:

```text
Slope     = 50 / 5 = 10
Intercept = average salary − slope × average experience
          = 45 − 10 × 2.5 = 20
Fitted line: predicted salary = 20 + 10x
```

For worker C, the fitted line predicts `20 + 10 × 3 = 50`. All four illustrative salaries fit exactly; real data rarely does. An OLS line with an intercept passes through the training means.

### Residuals, SSE, and MSE

A **residual** is actual salary minus predicted salary. Let’s compare the data with a different candidate line, `10 + 5x`:

| Worker | Actual | Calculation | Predicted | Residual | Squared residual |
| :---: | ---: | :--- | ---: | ---: | ---: |
| A | 30 | 10 + 5 × 1 | 15 | 30 − 15 = 15 | 225 |
| B | 40 | 10 + 5 × 2 | 20 | 40 − 20 = 20 | 400 |
| C | 50 | 10 + 5 × 3 | 25 | 50 − 25 = 25 | 625 |
| D | 60 | 10 + 5 × 4 | 30 | 60 − 30 = 30 | 900 |

**SSE** is the sum of squared residuals; **MSE** is their average:

```text
SSE = 225 + 400 + 625 + 900 = 2,150
MSE = 2,150 / 4 workers       = 537.5
```

Squaring prevents positive and negative residuals from cancelling and gives larger misses more influence. On the same rows, SSE and MSE select the same OLS fit.

### 2. Optimization: How the Line Improves

I can solve OLS directly or use **gradient descent**: predict, calculate cost and gradients, update the coefficients, and repeat. The gradient describes how the cost changes with each coefficient; updates move in the opposite direction. The learning rate controls the step size, not the penalty strength.

**One full-batch update.** Start with intercept 10 and slope 5. For this gradient calculation, use **prediction minus actual**, the opposite sign to the residuals above:

```text
Prediction − actual errors: −15, −20, −25, −30

Intercept gradient = 2 × (−15 − 20 − 25 − 30) / 4
                   = −45

Slope gradient = 2 × [(−15 × 1) + (−20 × 2)
                   + (−25 × 3) + (−30 × 4)] / 4
               = −125
```

With learning rate 0.01, calculate both updates from the **old** coefficients:

```text
New intercept = 10 − 0.01 × (−45)  = 10.45
New slope     =  5 − 0.01 × (−125) = 6.25
```

The updated line predicts worker A's salary as:

```text
10.45 + 6.25 × 1 = 16.70
```

This is closer to the actual salary of 30, but it is only one step—not the final fit.
- A small learning rate can be slow; a large one can overshoot or diverge. Squared-error cost for linear regression is convex, but redundant features can prevent unique coefficients.
- **Epoch:** One pass over training rows. Full batch uses all rows per update; SGD uses one; mini-batch uses a small group. A converged optimizer finds the best fit available in the chosen model; a straight line can still miss a curve.

### 3. Evaluate Predictions on Unseen Data

I reserve the final test set, compare choices on the same validation rows (or cross-validation folds), and select a metric that reflects the cost of mistakes. I fit preprocessing only on each training fold.

Use this **separate invented evaluation example** to understand the metrics. These predictions were not produced by the four-worker training line above.

| Actual | Predicted | Residual | Absolute error | Squared error |
| ---: | ---: | ---: | ---: | ---: |
| 100 | 110 | −10 | 10 | 100 |
| 120 | 115 | +5 | 5 | 25 |
| 140 | 150 | −10 | 10 | 100 |

**MAE** is the average absolute miss, in target units:

```text
MAE = (10 + 5 + 10) / 3 ≈ 8.33
```

**RMSE** squares the errors, averages them, then takes the square root:

```text
RMSE = sqrt((100 + 25 + 100) / 3)
     = sqrt(75) ≈ 8.66
```

RMSE gives larger misses more influence; it is not the ordinary average miss.

**R²** compares the model's squared error with a reference that predicts the evaluation targets' average for every row:

```text
Evaluation mean = (100 + 120 + 140) / 3 = 120
Reference SSE   = (100 − 120)² + (120 − 120)² + (140 − 120)²
                = 400 + 0 + 400 = 800
Model SSE       = 100 + 25 + 100 = 225
R²              = 1 − 225 / 800 = 0.71875
```

On these rows, the model reduces squared error by about 71.9% compared with that reference. This is not percentage accuracy. A practical constant baseline learns its value from training data.
- **Adjusted R²:** Accounts for predictor count in same-data OLS comparisons; extra features can lower it. Use validation for unseen-data performance. R² is undefined by its usual formula when evaluated targets are constant.

### 4. Diagnose Fit & Inspect Residuals

- **Underfitting:** High training and validation error can indicate a model misses a pattern. **Possible overfitting:** Low training error but much higher validation error. **Good fit:** Both are reasonably low relative to a baseline and the task.
- **Bias:** Systematic missed pattern, like a straight line missing a curve. **Variance:** Sensitivity of predictions to different training samples; one train-validation gap is not a direct variance measurement.
- Residual plots can reveal curves, changing spread, or unusual points. Investigate outliers before treatment and be cautious beyond the training input range. Correlated features can make individual weights unstable even when predictions are similar; experience in years and months is an exact duplicate of information.

### 5. Regularization: Balance Fit & Weight Size

During training, regularization adds a weight penalty to the prediction-error objective. It may improve validation performance despite slightly worse training fit; too much can underfit. The intercept is generally not penalized.

- **Ridge (L2):** Penalizes squared weights; shrinks them, usually without setting them exactly to zero. It can help with related inputs.
- **Lasso (L1):** Penalizes absolute weights; can set some to zero. A zero is a choice by that fitted model, not proof a feature is irrelevant or causal.
- **Elastic Net:** Mixes L1 and L2; may set some weights to zero while retaining related features. `alpha` controls penalty strength; `l1_ratio` controls the mix. The same numeric alpha is not directly comparable across all implementations.
- **Penalty illustration:** Suppose one weight is −3. Using an illustrative L1 strength of 1 and an L2 multiplier of 0.5:

```text
L1 penalty = 1 × |−3|       = 3
L2 penalty = 0.5 × (−3)²   = 4.5
```

The optimizer compares **error plus penalty**; it does not add a penalty to a predicted salary. These strengths are illustrative; actual settings depend on the implementation.
- **Polynomial features:** Add powers such as `x²` so predictions can follow a curve. More flexibility can overfit; choose degree on validation.

---

## When to Use It & Common Mistakes

### Quick Rules of Thumb

- Start with a training-mean baseline and OLS; compare Ridge, Lasso, and Elastic Net using the same validation folds and the metric that fits the goal.
- Try MAE for average miss size; RMSE gives large errors more weight. Inspect residuals and compare train versus validation before claiming overfitting.
- Scale regularized inputs inside the pipeline, fit the scaler only on each fold's training rows, and reuse it on that fold's validation rows.
- Use Ridge as a candidate for related predictors, Lasso for a shorter model, and Elastic Net for a mix; validate rather than assuming a winner.

### Common Mistakes

1. Fitting a scaler, feature selection, or polynomial preprocessing on all rows before splitting or cross-validation.
2. Choosing settings on the final test set or comparing models on different held-out rows.
3. Treating R² as percentage accuracy, or MAE and RMSE as competing measures of the same average miss.
4. Assuming a coefficient proves causation, or that a zero Lasso weight proves a feature is never useful.
5. Assuming a perfect training fit guarantees performance on new data; a converged optimizer cannot fix an unsuitable model shape.
6. Treating scaling as a cure for exact duplicate features, or deleting a flagged outlier without investigating it.

---

## Experiment Log (What I Tried → What Changed → What Happened)

*Record the dataset, split, validation setup, metric, and actual results here after running each experiment. Do not use the final test set to select a model.*

- **0. Dataset, quality checks & 80/20 split (`explore.ipynb`):** Loaded `sklearn.datasets.load_diabetes(as_frame=True, scaled=False)` (`442` rows, `10` `float64` features `age`, `sex`, `bmi`, `bp`, `s1`–`s6`, and `target`). Verified `0` missing values and `0` exact duplicate rows, inspected unique counts and summary stats, then split 80/20 (`test_size=0.20, random_state=42`) into `353` development rows (`X_train`, `y_train`) and `89` held-out test rows (`X_test`, `y_test`), combining `X_train` + `y_train` into `train_df` for leak-free EDA.
- **0b. EDA & preprocessing pipeline (`explore.ipynb`):** On `train_df` only, plotted `bmi` vs. `target` (Pearson `r = 0.605`), histograms, box plots, correlation heatmap (top correlations with `target`: `bmi` `0.605`, `s5` `0.552`, `bp` `0.445`, `s4` `0.425`, `s6` `0.390`, and `s3` `-0.384`), and a pairplot of `s1`–`s4` vs. `target` for cholesterol multicollinearity. Built a `ColumnTransformer` (`num`: median `SimpleImputer` + `StandardScaler`; `cat` `["sex"]`: `OneHotEncoder(drop="if_binary", handle_unknown="ignore")`) inside a `Pipeline` so preprocessing fits only inside each training fold.
- **1. Baseline and OLS:**
  - **Mean baseline (`DummyRegressor(strategy="mean")`, 5-fold `KFold(n_splits=5, shuffle=True, random_state=42)`):** Validation MAE = `66.87 ± 5.63`, RMSE = `78.13 ± 5.64`, R² = `-0.0273 ± 0.0244`. Stored in `benchmarks_df` as the reference to beat.
  - **Simple OLS (`LinearRegression` on `bmi` only):** Fitted equation `target = -131.87 + (10.76 * bmi)` on dev data. 5-fold CV improved substantially over the baseline: MAE = `51.89 ± 1.69`, RMSE = `62.50 ± 1.70`, R² = `0.3355 ± 0.0751`. Plotted the fitted line and residuals vs. predicted.
  - **Multiple OLS (`LinearRegression` on all 10 features):** Intercept `-341.38`. 5-fold CV improved again over `bmi`-only: MAE = `45.05 ± 1.77`, RMSE = `55.39 ± 2.36`, R² = `0.4804 ± 0.0409`. Standardized (1 SD) coefficients showed largest magnitudes on `s1` (`-44.45`), `s5` (`+35.16`), `bmi` (`+25.61`), and `s2` (`+24.64`), with `s1` flipping sign from its positive marginal correlation (`+0.200`). VIF on `X_train` confirmed severe multicollinearity (`VIF > 10`) among `s1` (`55.25`), `s2` (`35.76`), `s3` (`14.29`), and `s5` (`10.07`), plus `s4` (`9.33`), while `bmi`, `s6`, `bp`, `sex`, and `age` were all `< 1.6`.
  - **Train vs. 5-fold CV leaderboard & residual diagnostics (Step 10, `explore.ipynb`):** Evaluated `DummyRegressor`, `OLS (bmi only)`, `OLS (all features)`, and `Ridge (all features, alpha=1.0)` on the same 5-fold CV splitter inside the `ColumnTransformer` `Pipeline`:
    - `DummyRegressor (mean)`: Train RMSE `77.951` | CV MAE `66.867` | CV RMSE `78.134` | CV R² `-0.027`
    - `OLS (bmi only)`: Train RMSE `62.082` | CV MAE `51.888` | CV RMSE `62.500` | CV R² `0.335`
    - `OLS (all features)`: Train RMSE `53.559` | CV MAE `45.048` | CV RMSE `55.395` | CV R² `0.480`
    - `Ridge (all features, alpha=1.0)`: Train RMSE `53.575` | CV MAE `45.006` | CV RMSE `55.373` | CV R² `0.481`
    - Plotted residuals vs. predicted and residual distribution for `OLS (all features)`.
- **2. Gradient descent / polynomial comparison:**
  - **Batch gradient descent & `SGDRegressor` (`bmi` scaled on `X_train`):** Tested batch GD for `250` iterations across `lr` in `{0.005, 0.05, 0.3, 0.95}` against the scaled OLS target (`MSE = 3854.11`, `w = 47.14`, `b = 153.74`). `w` converged to `47.14` for `lr >= 0.05`, while `b` moved slowly (`1.08` → `113.85`) due to an extra `/ n` in `db = (2.0 / n) * np.mean(err)`. Also compared `SGDRegressor(learning_rate="constant", eta0=0.05, max_iter=1000, random_state=42)` (`MSE = 4201.56`, `w = 65.78`, `b = 153.42`) and plotted the fitted lines against OLS.
  - **Polynomial comparison (`bmi` degrees 1, 2, 3, 10, 5-fold CV inside `Pipeline`):**
    - Degree `1`: Train RMSE `62.082` | CV MAE `51.888` | CV RMSE `62.500` | CV R² `0.335`
    - Degree `2`: Train RMSE `62.043` | CV MAE `52.036` | CV RMSE `62.726` | CV R² `0.330`
    - Degree `3`: Train RMSE `62.036` | CV MAE `52.145` | CV RMSE `62.861` | CV R² `0.327`
    - Degree `10`: Train RMSE `61.545` | CV MAE `55.157` | CV RMSE `76.526` | CV R² `-0.047` (overfitting: training error decreases slightly while CV error spikes and CV R² drops below 0).
    - Plotted fitted curves for degrees 1, 2, 3, and 10 over `train` data.
- **3. Ridge, Lasso, and Elastic Net (`GridSearchCV`, 5-fold CV inside `Pipeline`):**
  - Grid: `alphas = [0.01, 0.1, 1.0, 10.0]`, `l1_ratios = [0.1, 0.5, 0.9]` with `StandardScaler` inside each fold.
  - `OLS`: CV RMSE `55.3946` | CV MAE `45.0482` | CV R² `0.4804` (`0` zero coefs)
  - `Ridge` (`alpha=1.0`): CV RMSE `55.3742` | CV MAE `44.9989` | CV R² `0.4808` (`0` zero coefs)
  - `Lasso` (`alpha=0.1`): CV RMSE `55.3540` | CV MAE `44.9556` | CV R² `0.4812` (`0` zero coefs — best CV score in this grid)
  - `ElasticNet` (`alpha=0.01, l1_ratio=0.5`): CV RMSE `55.3763` | CV MAE `44.9909` | CV R² `0.4808` (`0` zero coefs)
  - **Coefficient shrinkage:** Correlated cholesterol weights shrank substantially (`s1`: `-44.45` OLS → `-34.67` Ridge / `-29.36` Lasso / `-29.32` ElasticNet; `s2`: `24.64` → `17.05` / `13.28` / `12.94`; `s3`: `7.68` → `3.37` / `0.55` / `0.99`), while `bmi` (`25.61`–`25.82`) and `s5` (`29.31`–`35.16`) remained strong. Plotted CV RMSE across `alphas`.
- **4. Final held-out check (Step 13, `explore.ipynb`):**
  - Built the 7-model 5-fold CV comparison table (`Mean baseline`, `Simple LR`, `Multiple LR`, `Polynomial`, `Ridge`, `Lasso`, `Elastic Net`) and selected `Lasso` (`alpha=0.1`) by lowest Validation RMSE (`55.354`, Validation MAE `44.956`, Validation R² `0.481`, Train RMSE `53.383`).
  - Refit the selected `Lasso` pipeline once on all `353` development rows (`X_train`, `y_train`) and evaluated once on the `89` untouched test rows (`X_test`, `y_test`):
    - **Test MAE:** `42.805`
    - **Test MSE:** `2884.624`
    - **Test RMSE:** `53.709`
    - **Test R²:** `0.4555`

## Practice Session Plan

1. **[Done]** Selected `sklearn.datasets.load_diabetes(as_frame=True, scaled=False)` (442 rows, 10 numerical features, 1 numerical target) and inspected columns, shape, and data types.
2. **[Done]** Ran data quality checks (0 missing values, 0 exact duplicates, unique counts, summary stats) and split 80/20 (`random_state=42`) into 353 development rows and 89 held-out test rows before any EDA or preprocessing.
3. **[Done]** Explored `train_df` with EDA (scatter, histograms, box plots, correlation heatmap, `s1`–`s4` pairplot) and built a leak-free `ColumnTransformer` preprocessing `Pipeline`.
4. **[Done]** Established the 5-fold CV training-mean baseline (`DummyRegressor`: MAE `66.87`, RMSE `78.13`, R² `-0.0273`) and `benchmarks_df` comparison table.
5. **[Done]** Completed simple LR (`bmi` only), multiple LR (all features + VIF), batch gradient descent + `SGDRegressor` (`bmi`), and the unified train-vs-5-fold-CV leaderboard + residual diagnostics (Step 10).
6. **[Done]** Ran polynomial feature experiments (`bmi` degrees 1, 2, 3, 10) inside a 5-fold CV `Pipeline` (Step 11): degree `1` performed best on CV (`RMSE 62.500`, `R² 0.335`), while degree `10` overfit (`CV RMSE 76.526`, `CV R² -0.047`).
7. **[Done]** Compared scaled OLS, Ridge, Lasso, and Elastic Net via 5-fold `GridSearchCV` (Step 12): `Lasso (alpha=0.1)` achieved the lowest CV RMSE (`55.3540`, R² `0.4812`) and regularized models shrank the collinear `s1`–`s3` weights.
8. **[In Progress]** Selected `Lasso` (`alpha=0.1`) from the 7-model 5-fold CV table, refit on all development data, and evaluated once on `X_test` (`Test MAE 42.805`, `Test RMSE 53.709`, `Test R² 0.4555`, Step 13); **[Next]** move reusable workflow into `clean_code.py` and finalize docs/commit (Step 14).
