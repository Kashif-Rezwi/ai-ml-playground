# Data Preprocessing & Feature Engineering

## Plain-English Summary

> **One dataset, one complete workflow:** All steps below use a small delivery dataset to trace how raw records turn into clean model inputs. Calculations use `D1–D8` as training data. (12 rows is too small for real performance estimates—it is just here to make every step concrete.)

### Sample Dataset: Predict Whether a Delivery Will Be Late

Predict at **dispatch time** using only information known then (`?` means missing, not zero). Outcome after delivery: **Late = 1, On time = 0**. `D1–D12` are consecutive days starting on Monday.

| Order | Customer | Day / hour | km | Items | Priority | Vehicle | Late |
| :---: | :---: | :--- | :---: | :---: | :--- | :--- | :---: |
| D1 | A | Mon 09 | 2 | 1 | Low | Bike | 0 |
| D2 | B | Tue 10 | 2 | 1 | Low | Bike | 0 |
| D3 | C | Wed 18 | 2 | 1 | High | Bike | 1 |
| D4 | A | Thu 12 | ? | 1 | ? | Bike | 0 |
| D5 | B | Fri 19 | 4 | 3 | High | Van | 1 |
| D6 | C | Sat 23 | 6 | 3 | Low | Van | 0 |
| D7 | A | Sun 00 | 6 | 3 | High | Van | 1 |
| D8 | B | Mon 09 | 30 | 3 | High | Van | 1 |
| D9 | C | Tue 10 | 8 | 1 | High | Car | 1 |
| D10 | A | Wed 11 | 4 | 3 | Low | Bike | 0 |
| D11 | D | Thu 23 | 6 | 3 | High | Van | 1 |
| D12 | B | Fri 09 | 2 | 1 | Low | Bike | 0 |

### 1. Frame the Learning Problem

Before touching any algorithm, I need to be clear on what question I am answering, what information is actually available at prediction time, and how I will measure success.

- **Sample, features, target:** One delivery is a **sample**. Inputs available at dispatch are **features (`X`)**; late/on-time is the **target (`y`)**. `Customer ID` links related orders (useful for group splits or history features) but is not fed directly as a raw ID feature.
- **Supervised binary classification:** I train on past deliveries with known 0/1 outcomes to predict future ones. (**Regression** predicts a number, like delivery minutes. **Logistic regression** is a classifier despite its name—it predicts a probability, then a cutoff turns it into 0 or 1.)
- **Parameters vs. hyperparameters, loss vs. metric:** Training learns **parameters** (like feature weights). A **loss** guides training; a **metric** tells me how well the model performs on the real goal. **Hyperparameters** are settings I choose and compare during development.
- **Where other ML types fit:** Without `Late` labels, **unsupervised learning** groups similar deliveries. **Semi-supervised** mixes labeled and unlabeled rows; **self-supervised** creates targets from the data itself; **reinforcement learning** learns actions from rewards.

### 2. Split Before Learning Any Rules

I split my data into training, validation, and test sets *first* so every fill value, scaler, and encoder is learned from training data alone and never peeks at validation or test rows.

Since the goal is predicting **future** deliveries, I keep the time order intact:

```text
D1–D8             D9–D10            D11–D12
TRAIN      --->   VALIDATION  --->  TEST
Learn rules       Compare           Final check
and model         choices
```

- I learn all fill values, encodings, scalers, and model weights from **training** only, use **validation** to pick the best setup, and **refit** that winning pipeline on `D1–D10` before checking **test (`D11–D12`)** once at the end.
- **Other split strategies:**
  - **Random split:** Only when rows are independent and order does not matter.
  - **Stratified split:** Keeps class ratios balanced across splits (does not fix class imbalance or replace time/group boundaries).
  - **Group split:** Keeps all rows for the same customer on one side to test how well the model generalizes to *new* customers.
  - **K-fold / Time-series CV / Nested CV:** Rotate validation folds to get steadier estimates. For time data, I train on earlier rows and validate on later rows, fitting preprocessing *inside* every training fold.

### 3. Explore Data Quality & Fill Missing Values

Before touching a model, I inspect the training data to see how features behave, catch broken or missing entries, and fill blanks without inventing fake zeros or dropping useful rows carelessly.

A column's **meaning** matters more than its data type: `km` is a continuous measurement, `Items` is a count, `Vehicle` is an unordered category, and `Priority` is an ordered category (`Low < High`).

- **EDA:** Looking at single columns and feature-vs-target patterns on training data first (e.g., Bike is late 1/4 times vs. Van 3/4 times in `D1–D8`—a pattern, not proof of cause).
- **6 data quality checks:** Completeness (blanks), Validity (allowed values, e.g. no negative km), Consistency (same units), Uniqueness (true duplicates vs. similar orders), Timeliness (up-to-date), Accuracy (matches reality).
- **Imputing `D4` from training (`D1–D8`):**
  - Observed `km`: `2, 2, 2, 4, 6, 6, 30` → **median = `4 km`** (resists the `30 km` extreme better than the mean).
  - Observed `Priority`: 4 High, 3 Low → **mode = `High`**.
  - I also add a **`distance_was_missing` flag** (`1` for D4, `0` otherwise) before filling so the model knows the value was estimated.
- **Missingness mechanisms (assumptions about collection, not proven by `%` missing):**
  - **MCAR:** Missing purely by random glitch.
  - **MAR:** Missingness relates to other *recorded* columns (e.g., vehicle type).
  - **MNAR:** Missingness depends on the *unrecorded value itself* (e.g., very long trips go unlogged).
  - *Alternatives:* `"Unknown"` category for categoricals, KNN imputation, iterative imputation, or multiple imputation.

### 4. Investigate Outliers Before Treating Them

I look for extreme values that sit far from typical rows, check whether they are data errors or real rare cases, and then decide whether to keep, cap, or transform them.

After filling `D4`, training distances are `2, 2, 2, 4, 4, 6, 6, 30`.

- **IQR rule:** `Q1 = 2`, `Q3 = 6`, `IQR = 6 - 2 = 4 km`.
  - Lower fence: `2 - 1.5 × 4 = -4 km` (though negative distance is invalid anyway).
  - Upper fence: `6 + 1.5 × 4 = 12 km` → `D8 (30 km)` is above `12`, which flags it for inspection.
  - If `30 km` is a real trip, I **keep it** (or test capping, transforms, or a more robust model on validation).
- **Other outlier views & detectors:** Outliers can be **global**, **contextual** (unusual for that time/vehicle), or **collective**. Other tools include **Z-score** (assumes roughly bell-shaped data), **Modified Z-score with MAD** (median-based), **Isolation Forest**, **LOF**, and **Elliptic Envelope**.

### 5. Encode Categories with the Right Meaning

Models need numbers, so I convert text categories in a way that respects whether the labels have a natural order (like `Low < High`) or not (like `Bike` vs. `Van`), while handling unseen labels safely.

- **Ordinal encoding (`Priority`):** `Low → 0`, `High → 1` preserves order (beware of assuming equal step sizes when there are 3+ levels).
- **One-hot encoding (`Vehicle`):** `Bike → [1, 0]`, `Van → [0, 1]` avoids inventing a fake order. `D9`'s unseen `Car` becomes `[0, 0]` when `handle_unknown="ignore"` (safe from crashing, though it hides what `Car` is).
- **Target encoding (alternative for high-cardinality columns):** Uses smoothed training target rates—e.g., with smoothing weight `4`, Bike (`1/4 = 0.25`) blends toward the `4/8 = 0.50` overall rate: `(4 × 0.25 + 4 × 0.5) / (4 + 4) = 0.375`. Must use **out-of-fold cross-fitting** (or time-ordered encoding) to avoid leaking a row's own label.

### 6. Scale Numbers & Engineer Features

I put numeric columns on comparable scales so big numbers don't drown out small ones, and build new features from raw columns to make useful patterns easier for the model to spot.

- **Scaling (puts numeric features on a similar scale; learned on `D1–D8` only):**
  - **StandardScaler on `Items` (`1, 1, 1, 1, 3, 3, 3, 3`):** mean = `2`, population std (`ddof=0`) = `1` → `1` becomes `-1`, `3` becomes `+1`.
  - **RobustScaler on `km`:** median = `4`, IQR = `4` → `4 km` becomes `0`, `6 km` becomes `0.5`, `30 km` becomes `6.5` (scales using median/IQR, does *not* remove outliers).
  - *Other options:* **MinMax** (`[0, 1]` in train; new data can exceed it), **MaxAbs** (keeps zeros), **L2 row normalization** (scales each row to length 1—turns `[2, 1]` and `[6, 3]` into the same direction and erases size!), **Log / `log1p` / Box-Cox / Yeo-Johnson / Quantile**. Trees usually don't need scaling; distance-based models, regularized linear models, neural nets, and PCA do.
- **Feature engineering (creates clearer signals using dispatch-time info only):**
  - **Interaction:** `weekend × evening (18:00–23:59)` → `D6 (Sat 23)` is `1`, `D7 (Sun 00)` is `0`.
  - **Ratio:** `D7` → `6 km / 3 items = 2 km/item` (guard against zero/missing denominators).
  - **Polynomial / Binning:** `km²`, `km × items`, or `"5–10 km"` bins.
  - **Cyclical time:** `sin`/`cos` of hour/day so `Sat 23:00` and `Sun 00:00` stay 1 hour apart.
  - **Leak-free history:** Before `D7`, Customer `A` had `D1` and `D4` = **2 past orders** (I must never include current or future rows).

### 7. Pipelines, Tracing & Evaluation

I bundle all preparation steps and the model into one repeatable pipeline so new rows get the exact same treatment, then check if the model actually beats a simple baseline.

- I use `ColumnTransformer` + `Pipeline` so `fit()` learns rules on train and `transform()` applies those exact rules to val/test/new orders.
- **Trace `D4` into model inputs:** `km` (`? → 4 → 0`), `Items` (`1 → -1`), `Priority` (`? → High → 1`), `Vehicle` (`Bike → [1, 0]`), `distance_was_missing` (`1`), `weekend_evening` (`0`).
- **Evaluate against a simple baseline** (e.g., always predicting `0` / on-time):
  - **Classification:** Accuracy, Precision (how many predicted-late actually were), Recall (how many actual-late I caught), F1.
  - **Regression:** MAE, RMSE (punishes big errors more), R² (compares my errors against just predicting the mean—not a `% accuracy`).

---

## When to Use It & Common Mistakes

### Quick Rules of Thumb
- **Median + RobustScaler** when numbers have real skew or extreme values; **Mean + StandardScaler** for cleaner, roughly symmetric features.
- **Ordinal encoding** only for genuinely ordered categories; **One-Hot** for small unordered categories; **Cross-fitted Target Encoding** when a category has too many unique values for one-hot.
- **Time split** when I'm predicting future events; **Group split** whenever the same user/customer appears in multiple rows.
- **Tree models** handle unscaled numbers and non-linear interactions well; **linear models, KNN, SVM, neural nets, and PCA** depend heavily on scaling.

### Common Mistakes (and Leakage Traps)
1. **Preprocessing before splitting:** Fitting scalers, imputers, or encoders on the full dataset leaks validation/test info into training. I always need to split first and put prep inside a `Pipeline` (and inside every CV fold).
2. **Future leakage in features:** Using arrival time, or counting a customer's *future* orders when building historical features.
3. **Treating `?` as `0`:** Zero means zero km, not "forgot to record it." Fill sensibly and add a missingness flag when missingness itself may carry signal.
4. **Target encoding without cross-fitting:** Computing category averages on the whole training fold lets each row see its own target label.
5. **Deleting outliers blindly:** An IQR flag just means "look closer." Dropping valid extremes like a real `30 km` trip makes the model blind to real edge cases.
6. **Using L2 row normalization on tabular magnitudes:** Dividing a row by its vector length makes `[2 km, 1 item]` and `[6 km, 3 items]` identical, throwing away scale.
7. **Forgetting `ddof=0` vs `ddof=1` or target transforms:** `scikit-learn` `StandardScaler` divides by `N` (`ddof=0`), while `pandas .std()` divides by `N-1`. And if I log-transform a regression target `y`, I have to invert predictions back to the original units before reporting MAE/RMSE.
8. **Blindly using a random split or `random_state`:** A fixed seed makes a split repeatable, not leak-free.

---

## Experiment Log (What I Tried → What Changed → What Happened)

*Dataset: `data/Titanic-Dataset.csv` (891 rows → 712 train / 179 test via 80/20 stratified split, `random_state=42`). Details in [explore.ipynb](./explore.ipynb).*

- **1. Majority-class baseline:**
  - **What I tried:** Split train/test *first* so test rows stay untouched, then checked a simple "always predict `0` (did not survive)" baseline.
  - **What changed:** Nothing engineered yet—just set the floor to beat and inspected `X_train` quality (`Age` 19.24% missing, `Cabin` 77.53% missing, `Embarked` 0.28% missing, 14 zero-fare tickets, and 91 high-fare 1st-class outliers above `65.66` that turned out to be real luxury tickets).
  - **What happened:** **`61.66%` train accuracy** (`61.45%` on test).

- **2. Engineered features + leak-free `ColumnTransformer` `Pipeline` (5-fold CV):**
  - **What I tried:** Bundled row-level feature engineering, missing-value imputation, encoding, scaling, and `LogisticRegression` into one `Pipeline` evaluated with 5-fold `StratifiedKFold` on raw `X_train`.
  - **What changed:** Added `age_was_missing`, `has_cabin`, `Deck`, `FamilySize`, `IsAlone`, `Title`, and `FarePerPerson`; routed fares through `SimpleImputer` → `log1p` → `RobustScaler` (keeping valid luxury outliers without letting them dominate), counts/age through `StandardScaler`, and categories through `OneHotEncoder(handle_unknown="ignore")`.
  - **What happened:** **`82.45% ± 2.98%` CV accuracy** (`77.78%` precision, `76.95%` recall, **`0.7715` F1**)—a **`+20.79` percentage-point jump** over the baseline with zero fold leakage.

- **3. Final one-time check on locked `X_test`:**
  - **What I tried:** Fitted the winning pipeline once on all 712 `X_train` rows and predicted once on the 179 locked `X_test` rows.
  - **What changed:** No hyperparameter or feature tweaks after seeing test results.
  - **What happened:** **`84.36%` test accuracy** (`81.54%` precision, `76.81%` recall, **`0.7910` F1**). Landing right inside the 5-fold CV range confirmed the pipeline generalizes cleanly without data leakage.
