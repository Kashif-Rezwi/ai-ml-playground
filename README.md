# ai-ml-playground

A practical, **"no vibe coding"** AI/ML engineering portfolio. Every concept is learned from first principles, tested on real datasets, and turned into clean, readable Python code.

[Program Curriculum](./docs/00-curriculum.md) · [Active Module: 03. Machine Learning](./docs/03-machine-learning.md) · [Documentation Standards](./docs/standards.md)

---

## Philosophy

Most learning repos turn into copy-pasted notebooks full of boilerplate. This repository takes the opposite approach:

- **No vibe coding:** Understand the intuition, assumptions, and failure modes before using an algorithm.
- **Real data first:** Every topic is practiced against real datasets stored locally in [`data/`](./data/) rather than toy one-liners.
- **Clean Python over messy notebooks:** Exploration happens in `explore.ipynb`, and reusable logic is always refactored into `clean_code.py`.
- **Flat and minimal:** Zero corporate scaffolding—just notes, experiments, clean code, and consistent daily commits.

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

Covering **9 concept groups (42 topics)** across 2-day sprints, with 3 weekly buffer days (`Day 7`, `Day 14`, `Day 21`) reserved for review and end-to-end integration. See [`docs/03-machine-learning.md`](./docs/03-machine-learning.md) for the detailed topic checklist.

| Done | Day | Group | Focus | Folder |
| :---: | :---: | :--- | :--- | :--- |
| [ ] | `Day 1` | Group 01 | Intro to ML, data exploration, missing values & outliers *(notes done)* | [`01_data_preprocessing_and_feature_engineering/`](./03_machine_learning/01_data_preprocessing_and_feature_engineering/) |
| [ ] | `Day 2` | Group 01 | Categorical encoding, feature scaling, feature engineering & splitting | [`01_data_preprocessing_and_feature_engineering/`](./03_machine_learning/01_data_preprocessing_and_feature_engineering/) |
| [ ] | `Day 3` | Group 02 | Linear & multivariate regression + gradient optimization | [`02_linear_regression_and_regularization/`](./03_machine_learning/02_linear_regression_and_regularization/) |
| [ ] | `Day 4` | Group 02 | Regression metrics, case study, Ridge, Lasso & Elastic Net | [`02_linear_regression_and_regularization/`](./03_machine_learning/02_linear_regression_and_regularization/) |
| [ ] | `Day 5` | Group 03 | Logistic function, optimization & multiclass classification | [`03_logistic_regression_and_classification/`](./03_machine_learning/03_logistic_regression_and_classification/) |
| [ ] | `Day 6` | Group 03 | Classification thresholds & logistic regression case study | [`03_logistic_regression_and_classification/`](./03_machine_learning/03_logistic_regression_and_classification/) |
| [ ] | `Day 7` | Buffer 1 | **Review & Integration:** Preprocessing + regression/classification pipelines | [`03_machine_learning/`](./03_machine_learning/) |
| [ ] | `Day 8` | Group 04 | Distance-based learning (KNN classifier/regressor) & Naive Bayes | [`04_knn_naive_bayes_and_svm/`](./03_machine_learning/04_knn_naive_bayes_and_svm/) |
| [ ] | `Day 9` | Group 04 | Margin optimization, kernel methods & SVM tuning | [`04_knn_naive_bayes_and_svm/`](./03_machine_learning/04_knn_naive_bayes_and_svm/) |
| [ ] | `Day 10` | Group 05 | Decision tree fundamentals, splitting criteria, classification & regression trees | [`05_decision_trees/`](./03_machine_learning/05_decision_trees/) |
| [ ] | `Day 11` | Group 05 | Tree pruning techniques & decision tree case study | [`05_decision_trees/`](./03_machine_learning/05_decision_trees/) |
| [ ] | `Day 12` | Group 06 | Ensemble fundamentals, Bagging, Random Forest tuning & AdaBoost | [`06_ensemble_learning/`](./03_machine_learning/06_ensemble_learning/) |
| [ ] | `Day 13` | Group 06 | Gradient Boosting, XGBoost, LightGBM, CatBoost, stacking & blending | [`06_ensemble_learning/`](./03_machine_learning/06_ensemble_learning/) |
| [ ] | `Day 14` | Buffer 2 | **Review & Integration:** Supervised model benchmarking & code cleanup | [`03_machine_learning/`](./03_machine_learning/) |
| [ ] | `Day 15` | Group 07 | Unsupervised fundamentals, distance metrics, K-Means & hierarchical clustering | [`07_clustering_and_mixture_models/`](./03_machine_learning/07_clustering_and_mixture_models/) |
| [ ] | `Day 16` | Group 07 | DBSCAN, clustering evaluation, Gaussian Mixture Models (GMM) & reduction need | [`07_clustering_and_mixture_models/`](./03_machine_learning/07_clustering_and_mixture_models/) |
| [ ] | `Day 17` | Group 08 | Principal Component Analysis (PCA) & non-linear dimensionality reduction | [`08_dimensionality_reduction_and_anomaly_detection/`](./03_machine_learning/08_dimensionality_reduction_and_anomaly_detection/) |
| [ ] | `Day 18` | Group 08 | Anomaly detection: distance, density & isolation-based methods | [`08_dimensionality_reduction_and_anomaly_detection/`](./03_machine_learning/08_dimensionality_reduction_and_anomaly_detection/) |
| [ ] | `Day 19` | Group 09 | Representation learning: Matrix Factorization & Topic Modeling with LDA | [`09_representation_learning_and_explainability/`](./03_machine_learning/09_representation_learning_and_explainability/) |
| [ ] | `Day 20` | Group 09 | Model evaluation & explainability | [`09_representation_learning_and_explainability/`](./03_machine_learning/09_representation_learning_and_explainability/) |
| [ ] | `Day 21` | Buffer 3 | **Review & Integration:** Full sprint wrap-up, testing & portfolio polish | [`03_machine_learning/`](./03_machine_learning/) |

---

## Daily Workflow

Every concept group follows the same 5-step loop:

- **1. Watch** — Learn the core concept, mathematical intuition, and trade-offs before writing code.
- **2. Summarize in `notes.md`** — Capture key ideas, assumptions, formulas, and gotchas in plain language.
- **3. Test in `explore.ipynb`** — Load a real dataset from [`data/`](./data/), inspect patterns, plot distributions, and validate baselines.
- **4. Refactor into `clean_code.py`** — Turn working notebook experiments into clean, modular, reusable Python code.
- **5. Daily Git Push** — Commit and push incremental progress at the end of every session.

---

## Quick Setup

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate
# On Windows (PowerShell): .venv\Scripts\Activate.ps1

# Install core dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Launch Jupyter to work in explore.ipynb
jupyter notebook
```
