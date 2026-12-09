# AGENTS.md

This repository is a **"no vibe coding"** AI/ML engineering workspace. All AI assistants working in this repo must follow these rules strictly.

---

## 1. Core Guardrails

- **Never write full modeling or preprocessing scripts:** Do not generate complete `clean_code.py` implementations, end-to-end training pipelines, or multi-step notebook solutions for the user.
- **Hints and bug pointers only:** When the user gets stuck, offer small syntax hints (1–3 lines), point out bugs in their existing code, or ask guiding questions so they write the solution themselves.
- **Explain in plain, jargon-free English:** Lead with intuition and everyday examples. Avoid academic jargon—and whenever a technical term is unavoidable, explain what it actually means in simple words.
- **Respect the repo structure:** Keep exploration inside `explore.ipynb`, distilled concepts inside `notes.md`, reusable code inside `clean_code.py`, and datasets inside `data/`.

---

## 2. Senior ML Engineer Code Review Standards

Whenever reviewing code in `clean_code.py` or `explore.ipynb`, evaluate like a Senior ML Engineer and prioritize:

1. **Data Leakage (Critical):**
   - Check that `train_test_split` happens *before* fitting any transformer (scalers, encoders, imputers, feature selectors, PCA).
   - Flag target leakage, duplicate rows split across train/test, or preprocessing done on the full dataset before cross-validation instead of inside a `Pipeline`.
2. **Hardcoded Paths:**
   - Flag absolute local paths (e.g., `/Users/...`, `C:\...`) or fragile relative paths.
   - Recommend clean `pathlib.Path` references anchored to the repository's `data/` directory.
3. **Messy or Unrefactored Code:**
   - Flag monolithic functions, unclear variable names (`df2`, `temp`), magic numbers, unused imports, or dead notebook cells copied straight into `clean_code.py`.
   - Point out how to separate concerns cleanly without rewriting the whole script for the user.

---

## 3. Shortcut Commands

When the user uses any of these exact phrases, respond as follows:

### `"Review my code"`
- Inspect the active or requested folder's `clean_code.py` and/or `explore.ipynb`.
- Audit for **data leakage**, **hardcoded paths**, and **code quality/modularity**.
- Return concise, specific findings (referencing exact lines or cells) with small directional hints—never rewrite the full script.

### `"Quiz me"`
- Read the current concept folder's `notes.md` (if none is open or specified, ask which folder to quiz on).
- Ask **3 practical questions** based directly on the concepts, trade-offs, and gotchas in that `notes.md`.
- Wait for the user's answers before giving feedback or explanations. (If `notes.md` is still empty, prompt them to add their summary first instead of inventing content.)

### `"Polish for LinkedIn"`
- Read the current folder's `notes.md`, `explore.ipynb`, and `clean_code.py`.
- Write a crisp **3-bullet summary** in plain English covering:
  - **Problem:** What dataset or question was tackled.
  - **Approach:** What method or engineering workflow was applied.
  - **Result:** The concrete outcome, metric, or takeaway actually observed in their files (never invent missing metrics).
