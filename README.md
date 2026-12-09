# ai-ml-playground

A hands-on AI/ML learning repo with no vibe coding. I learn each idea from the basics, try it on a real dataset, and turn it into clean, readable Python.

[Program Curriculum](./docs/00-curriculum.md) · [Current Module: 03. Machine Learning](./docs/03-machine-learning.md) · [Documentation Standards](./docs/standards.md)

---

## Philosophy

Most learning repos end up as copy-pasted notebooks full of clutter. This one works differently:

- **No vibe coding:** Understand how an algorithm works, what it assumes, and where it breaks before using it.
- **Real data first:** Every topic is practiced on real datasets kept locally in [`data/`](./data/), not toy one-liners.
- **Clean Python over messy notebooks:** Experiments live in `explore.ipynb`. Code worth keeping gets cleaned up in `clean_code.py`.
- **Flat and simple:** Just notes, experiments, clean code, and a commit every day.

---

## Program Roadmap

Full curriculum details live in [`docs/00-curriculum.md`](./docs/00-curriculum.md).

| # | Module | Folder | Status | Module Doc |
| :---: | :--- | :--- | :--- | :--- |
| `01` | **Python for AI/ML** | [`01_python_for_ai_ml/`](./01_python_for_ai_ml/) | 🟢 `Completed / Foundation` | *Foundation complete* |
| `02` | **Math & Statistics for ML** | [`02_math_and_statistics_for_ml/`](./02_math_and_statistics_for_ml/) | 🟢 `Completed / Foundation` | *Foundation complete* |
| `03` | **Machine Learning** | [`03_machine_learning/`](./03_machine_learning/) | 🟡 `In Progress` | [03-machine-learning.md](./docs/03-machine-learning.md) |
| `04` | **Deep Learning & Transformers** | [`04_deep_learning_and_transformers/`](./04_deep_learning_and_transformers/) | ⚪ `Planned` | *Planned* |
| `05` | **GenAI Engineering** | [`05_genai_engineering/`](./05_genai_engineering/) | ⚪ `Planned` | *Planned* |
| `06` | **Agentic AI Development** | [`06_agentic_ai_development/`](./06_agentic_ai_development/) | ⚪ `Planned` | *Planned* |
| `07` | **MLOps & Deployment** | [`07_mlops_and_deployment/`](./07_mlops_and_deployment/) | ⚪ `Planned` | *Planned* |
| `08` | **DSA & System Design** | [`08_dsa_and_system_design/`](./08_dsa_and_system_design/) | ⚪ `Planned` | *Planned* |

---

## 21-Day Machine Learning Sprint Tracker

Nine topic groups (42 topics) over 21 days. Each group gets 2 days, except the heavy Ensemble Learning group, which gets 3. Two buffer days (`Day 7` and `Day 21`) are for review and putting it all together. See [`docs/03-machine-learning.md`](./docs/03-machine-learning.md) for the full topic checklist.

| Done | Day | Group | Focus | Folder |
| :---: | :---: | :--- | :--- | :--- |
| [ ] | `Day 1` | Group 01 | Intro to ML, exploring data, missing values & outliers *(notes done)* | [`01_data_preprocessing_and_feature_engineering/`](./03_machine_learning/01_data_preprocessing_and_feature_engineering/) |
| [ ] | `Day 2` | Group 01 | Encoding categories, feature scaling, feature engineering & data splitting | [`01_data_preprocessing_and_feature_engineering/`](./03_machine_learning/01_data_preprocessing_and_feature_engineering/) |
| [ ] | `Day 3` | Group 02 | Linear & multivariate regression, gradient descent | [`02_linear_regression_and_regularization/`](./03_machine_learning/02_linear_regression_and_regularization/) |
| [ ] | `Day 4` | Group 02 | Regression metrics, case study, Ridge, Lasso & Elastic Net | [`02_linear_regression_and_regularization/`](./03_machine_learning/02_linear_regression_and_regularization/) |
| [ ] | `Day 5` | Group 03 | Logistic function, how it learns & multiclass classification | [`03_logistic_regression_and_classification/`](./03_machine_learning/03_logistic_regression_and_classification/) |
| [ ] | `Day 6` | Group 03 | Classification thresholds & logistic regression case study | [`03_logistic_regression_and_classification/`](./03_machine_learning/03_logistic_regression_and_classification/) |
| [ ] | `Day 7` | Buffer 1 | **Review:** Preprocessing + regression & classification pipelines | [`03_machine_learning/`](./03_machine_learning/) |
| [ ] | `Day 8` | Group 04 | Distance-based learning (KNN) & Naive Bayes | [`04_knn_naive_bayes_and_svm/`](./03_machine_learning/04_knn_naive_bayes_and_svm/) |
| [ ] | `Day 9` | Group 04 | SVM: margins, kernels & tuning | [`04_knn_naive_bayes_and_svm/`](./03_machine_learning/04_knn_naive_bayes_and_svm/) |
| [ ] | `Day 10` | Group 05 | Decision tree basics, splitting rules, classification & regression trees | [`05_decision_trees/`](./03_machine_learning/05_decision_trees/) |
| [ ] | `Day 11` | Group 05 | Tree pruning & decision tree case study | [`05_decision_trees/`](./03_machine_learning/05_decision_trees/) |
| [ ] | `Day 12` | Group 06 | Why ensembles work, Bagging, Random Forest & tuning | [`06_ensemble_learning/`](./03_machine_learning/06_ensemble_learning/) |
| [ ] | `Day 13` | Group 06 | Boosting, AdaBoost, Gradient Boosting, XGBoost, LightGBM & CatBoost | [`06_ensemble_learning/`](./03_machine_learning/06_ensemble_learning/) |
| [ ] | `Day 14` | Group 06 | Stacking, blending, ensemble case study & comparing supervised models | [`06_ensemble_learning/`](./03_machine_learning/06_ensemble_learning/) |
| [ ] | `Day 15` | Group 07 | Unsupervised learning basics, distance measures, K-Means & hierarchical clustering | [`07_clustering_and_mixture_models/`](./03_machine_learning/07_clustering_and_mixture_models/) |
| [ ] | `Day 16` | Group 07 | DBSCAN, judging cluster quality, Gaussian Mixture Models (GMM) & why reduce dimensions | [`07_clustering_and_mixture_models/`](./03_machine_learning/07_clustering_and_mixture_models/) |
| [ ] | `Day 17` | Group 08 | Principal Component Analysis (PCA) & non-linear dimensionality reduction | [`08_dimensionality_reduction_and_anomaly_detection/`](./03_machine_learning/08_dimensionality_reduction_and_anomaly_detection/) |
| [ ] | `Day 18` | Group 08 | Anomaly detection: distance, density & isolation methods | [`08_dimensionality_reduction_and_anomaly_detection/`](./03_machine_learning/08_dimensionality_reduction_and_anomaly_detection/) |
| [ ] | `Day 19` | Group 09 | Matrix factorization & topic modeling with LDA | [`09_representation_learning_and_explainability/`](./03_machine_learning/09_representation_learning_and_explainability/) |
| [ ] | `Day 20` | Group 09 | Model evaluation & explaining model predictions | [`09_representation_learning_and_explainability/`](./03_machine_learning/09_representation_learning_and_explainability/) |
| [ ] | `Day 21` | Buffer 2 | **Review:** Sprint wrap-up, final cleanup & portfolio polish | [`03_machine_learning/`](./03_machine_learning/) |

---

## Daily Workflow

Every concept group follows the same 5-step loop:

- **1. Learn** — Understand the core idea, the intuition behind it, and its trade-offs before writing code.
- **2. Write `notes.md`** — Jot down the key ideas, assumptions, formulas, and common mistakes in plain language.
- **3. Experiment in `explore.ipynb`** — Load a real dataset from [`data/`](./data/), look at the patterns, plot the data, and set a baseline.
- **4. Clean up into `clean_code.py`** — Turn the notebook experiments that worked into tidy, reusable Python.
- **5. Commit and push** — Save your progress at the end of every session.

---

## Quick Setup

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate
# On Windows (PowerShell): .venv\Scripts\Activate.ps1

# Install everything the sprint needs
pip install --upgrade pip
pip install -r requirements.txt

# Launch Jupyter to work in explore.ipynb
jupyter notebook
```
