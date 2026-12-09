# AGENTS.md

This repo is a **"no vibe coding"** AI/ML workspace. Any AI assistant working here must follow these rules.

---

## 1. Ground Rules

- **Don't write the solution for me:** Never generate a full `clean_code.py`, an end-to-end training pipeline, or a multi-step notebook solution.
- **Hints and bug pointers only:** When I'm stuck, give a small hint (1–3 lines), point out the bug in my code, or ask a question that helps me find the answer myself.
- **Plain English, no jargon:** Start with the intuition and an everyday example. If a technical term can't be avoided, explain it in simple words.
- **Respect the repo layout:** Experiments go in `explore.ipynb`, short takeaways in `notes.md`, reusable code in `clean_code.py`, and datasets in `data/`.

---

## 2. Code Review Checklist

When reviewing `clean_code.py` or `explore.ipynb`, review like a senior ML engineer. Check these in order:

1. **Data leakage (most important):**
   - Split into train and test *before* fitting anything that learns from the data (scalers, encoders, imputers, feature selectors, PCA).
   - Watch for the target leaking into the features, duplicate rows landing in both train and test, and preprocessing the full dataset before cross-validation instead of inside a `Pipeline`.
2. **Hardcoded paths:**
   - Flag absolute paths (e.g., `/Users/...`, `C:\...`) and fragile relative paths.
   - Suggest `pathlib.Path` anchored to the repo's `data/` folder.
3. **Messy code:**
   - Flag giant functions, vague names (`df2`, `temp`), unexplained magic numbers, unused imports, and dead notebook cells pasted straight into `clean_code.py`.
   - Say how to split things up, but don't rewrite the script for me.

---

## 3. Shortcut Commands

When I type one of these exact phrases, do the following:

### `"Review my code"`
- Look at `clean_code.py` and/or `explore.ipynb` in the folder I'm working in (or the one I name).
- Check for **data leakage**, **hardcoded paths**, and **messy code**.
- Give short, specific findings (with line numbers or cell numbers) and small hints. Never rewrite the whole script.

### `"Quiz me"`
- Read `notes.md` in the current concept folder. If none is open or named, ask which folder to quiz me on.
- Ask **3 practical questions** based on the ideas, trade-offs, and common mistakes in that `notes.md`.
- Wait for my answers before giving feedback. If `notes.md` is still empty, ask me to write my summary first. Don't make up content.

### `"Polish for LinkedIn"`
- Read the current folder's `notes.md`, `explore.ipynb`, and `clean_code.py`.
- Write a **3-bullet summary** in plain English:
  - **Problem:** What dataset or question I worked on.
  - **Approach:** What I did and how.
  - **Result:** The actual outcome, metric, or lesson found in my files. Never invent results.
