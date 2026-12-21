from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GridSearchCV, KFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

RANDOM_STATE = 42
TEST_SIZE = 0.20
N_SPLITS = 5

ALPHAS = [0.01, 0.1, 1.0, 10.0]
L1_RATIOS = [0.1, 0.5, 0.9]

# 1. Load raw data and perform 80/20 split
def load_and_split_data(
    test_size: float = TEST_SIZE,
    random_state: int = RANDOM_STATE,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    # load the unscaled diabetes dataset and split into train and test sets
    diabetes = load_diabetes(as_frame=True, scaled=False)
    df = diabetes.frame

    feature_cols = [col for col in df.columns if col != "target"]
    X = df[feature_cols]
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)

    return X_train, X_test, y_train, y_test

# 2. Cross validation & hyperparameter tuning for regularized models
def tune_regularized_models(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    n_splits: int = N_SPLITS,
    random_state: int = RANDOM_STATE,
    alphas: list[float] = ALPHAS,
    l1_ratios: list[float] = L1_RATIOS
) -> dict[str, GridSearchCV]:
    # Tune Ridge, Lasso and Elastic Net using leak-free K-Fold CV
    cv = KFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    scoring = "neg_root_mean_squared_error"

    searches = {
        "Ridge": GridSearchCV(
            Pipeline([("scaler", StandardScaler()), ("model", Ridge(max_iter=10000))]),
            param_grid={"model__alpha": alphas},
            cv=cv,
            scoring=scoring,
            n_jobs=-1,
        ),
        "Lasso": GridSearchCV(
            Pipeline([("scaler", StandardScaler()), ("model", Lasso(max_iter=20000))]),
            param_grid={"model__alpha": alphas},
            cv=cv,
            scoring=scoring,
            n_jobs=-1,
        ),
        "Elastic Net": GridSearchCV(
            Pipeline([("scaler", StandardScaler()), ("model", ElasticNet(max_iter=20000))]),
            param_grid={"model__alpha": alphas, "model__l1_ratio": l1_ratios},
            cv=cv,
            scoring=scoring,
            n_jobs=-1,
        ),
    }

    for search in searches.values():
        search.fit(X_train, y_train)

    return searches

# 3. Candidate evaluation table (same CV folds, training RMSE + CV metrics
def evaluate_candidates(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    searches: dict[str, GridSearchCV],
    n_splits: int = N_SPLITS,
    random_state: int = RANDOM_STATE,
) -> tuple[pd.DataFrame, dict[str, tuple[object, pd.DataFrame]]]:
    # evaluate baseline, OLS, polynomial, and tuned regularized models on identical folds.
    cv = KFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    scoring = {
        "mae": "neg_mean_absolute_error",
        "rmse": "neg_root_mean_squared_error",
        "r2": "r2",
    }

    candidates: dict[str, tuple[object, pd.DataFrame]] = {
        "Mean baseline": (DummyRegressor(strategy="mean"), X_train),
        "Simple linear regression": (LinearRegression(), X_train[["bmi"]]),
        "Multiple linear regression": (
            Pipeline([("scaler", StandardScaler()), ("model", LinearRegression())]),
            X_train,
        ),
        "Polynomial regression": (
            Pipeline([
                ("poly", PolynomialFeatures(degree=1, include_bias=False)),
                ("scaler", StandardScaler()),
                ("model", LinearRegression()),
            ]),
            X_train[["bmi"]],
        ),
        "Ridge": (searches["Ridge"].best_estimator_, X_train),
        "Lasso": (searches["Lasso"].best_estimator_, X_train),
        "Elastic Net": (searches["Elastic Net"].best_estimator_, X_train),
    }

    rows = []
    for name, (estimator, X_in) in candidates.items():
        cv_out = cross_validate(
            estimator,
            X_in,
            y_train,
            cv=cv,
            scoring=scoring,
            return_train_score=True,
            n_jobs=-1,
        )
        rows.append({
            "Model": name,
            "Training RMSE": -cv_out["train_rmse"].mean(),
            "Validation MAE": -cv_out["test_mae"].mean(),
            "Validation RMSE": -cv_out["test_rmse"].mean(),
            "Validation R²": cv_out["test_r2"].mean(),
        })

    results_table = pd.DataFrame(rows).set_index("Model")
    return results_table, candidates

# 4. Final model selection, one-shot test evaluation, and __main__ entrypoint
def select_and_evaluate_final_model(
    results_table: pd.DataFrame,
    candidates: dict[str, tuple[object, pd.DataFrame]],
    X_test: pd.DataFrame,
    y_train: pd.Series,
    y_test: pd.Series,
) -> tuple[str, object, dict[str, float]]:
    # select lowest CV RMSE model, refit on full dev set, and evaluate once on test.
    best_model_name = str(results_table["Validation RMSE"].idxmin())
    best_estimator, X_train_used = candidates[best_model_name]

    X_test_used = X_test[["bmi"]] if X_train_used.shape[1] == 1 else X_test

    best_estimator.fit(X_train_used, y_train)
    y_test_pred = best_estimator.predict(X_test_used)

    test_metrics = {
        "mae": float(mean_absolute_error(y_test, y_test_pred)),
        "mse": float(mean_squared_error(y_test, y_test_pred)),
        "rmse": float(np.sqrt(mean_squared_error(y_test, y_test_pred))),
        "r2": float(r2_score(y_test, y_test_pred)),
    }
    return best_model_name, best_estimator, test_metrics


def main() -> None:
    X_train, X_test, y_train, y_test = load_and_split_data()
    searches = tune_regularized_models(X_train, y_train)
    results_table, candidates = evaluate_candidates(X_train, y_train, searches)

    best_name, _, test_metrics = select_and_evaluate_final_model(
        results_table=results_table,
        candidates=candidates,
        X_test=X_test,
        y_train=y_train,
        y_test=y_test,
    )

    print("\n=== Cross-Validation Results ===")
    print(results_table.round(3))

    print("\n=== Best Tuned Hyperparameters ===")
    for name, search in searches.items():
        print(f"  {name}: {search.best_params_}")

    print(f"\nSelected final model: {best_name}")
    print("One-shot test metrics:", {k: round(v, 4) for k, v in test_metrics.items()})


if __name__ == "__main__":
    main()