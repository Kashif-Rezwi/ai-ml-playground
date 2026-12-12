from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    FunctionTransformer,
    OneHotEncoder,
    RobustScaler,
    StandardScaler,
)


def load_data(filename: str = "Titanic-Dataset.csv") -> tuple[pd.DataFrame, pd.Series]:
    # Load Titanic CSV from repo data/ directory and split into features X and target y.
    data_path = Path(__file__).resolve().parents[2] / "data" / filename
    df = pd.read_csv(data_path)
    y = df["Survived"]
    X = df.drop(columns=["Survived", "PassengerId"])
    return X, y


def add_features(X: pd.DataFrame) -> pd.DataFrame:
    # Create domain-engineered features from raw Titanic columns without data leakage.
    df_part = X.copy()

    # 1. Missingness & cabin features (leave Age/Embarked NaNs untouched for SimpleImputer)
    df_part["age_was_missing"] = df_part["Age"].isnull().astype(int)
    df_part["has_cabin"] = df_part["Cabin"].notnull().astype(int)
    df_part["Deck"] = df_part["Cabin"].fillna("Missing").str[0]

    # 2. Family size & solo traveler flag
    df_part["FamilySize"] = df_part["SibSp"] + df_part["Parch"] + 1
    df_part["IsAlone"] = (df_part["FamilySize"] == 1).astype(int)

    # 3. Extract Title from Name
    common_titles = ["Mr", "Mrs", "Miss", "Master"]
    title_map = {"Mlle": "Miss", "Ms": "Miss", "Mme": "Mrs"}
    raw_title = df_part["Name"].str.extract(r",\s*([^\.]+)\.", expand=False).str.strip()
    mapped_title = raw_title.replace(title_map)
    df_part["Title"] = mapped_title.where(mapped_title.isin(common_titles), "Other")

    # 4. Per-person fare
    df_part["FarePerPerson"] = df_part["Fare"] / df_part["FamilySize"]

    return df_part


def build_preprocessor() -> ColumnTransformer:
    # Build ColumnTransformer routing numeric, skewed fare, categorical, and binary lanes.
    return ColumnTransformer(
        transformers=[
            (
                "num_std",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler()),
                ]),
                ["Age", "SibSp", "Parch", "FamilySize"],
            ),
            (
                "num_fare",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="median")),
                    ("log", FunctionTransformer(np.log1p)),
                    ("scaler", RobustScaler()),
                ]),
                ["Fare", "FarePerPerson"],
            ),
            (
                "cat",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="most_frequent")),
                    ("ohe", OneHotEncoder(handle_unknown="ignore")),
                ]),
                ["Sex", "Embarked", "Deck", "Title"],
            ),
            (
                "pass",
                "passthrough",
                ["Pclass", "age_was_missing", "has_cabin", "IsAlone"],
            ),
        ],
        remainder="drop",
    )


def build_pipeline() -> Pipeline:
    # Assemble end-to-end preprocessing and LogisticRegression baseline pipeline.
    return Pipeline([
        ("features", FunctionTransformer(add_features)),
        ("prep", build_preprocessor()),
        ("model", LogisticRegression(max_iter=1000, random_state=42)),
    ])


if __name__ == "__main__":
    from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split

    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    pipe = build_pipeline()

    cv_acc = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="accuracy").mean()
    pipe.fit(X_train, y_train)
    test_acc = pipe.score(X_test, y_test)
    print(f"\nSmoke test passed -> 5-Fold CV Accuracy: {cv_acc:.4f} | Test Accuracy: {test_acc:.4f}\n")