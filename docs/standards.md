# Documentation Standards

[← Repository README](../README.md) · [Program Curriculum](./00-curriculum.md)

---

## Documentation Structure & Chronological Naming Standard

To keep `docs/` in strict chronological order and ensure every future module document follows a uniform, manageable format:

1. **Zero-Padded Chronological Filenames (`NN-module-slug.md`):**
   * `00-curriculum.md` always stays pinned at the top of `docs/` as the program index.
   * Module documents use zero-padded two-digit prefixes (`01-` through `08-`, and `09-`, `10-`, ... if extended) with lowercase `kebab-case` names matching the canonical filenames in [00-curriculum.md](./00-curriculum.md).
   * `standards.md` stays unnumbered inside `docs/` so it remains separated from the `00-`–`08-` chronological module sequence.
2. **One Document per Module:**
   * Place each module doc directly inside `docs/` (for example, `docs/04-deep-learning-and-transformers.md`) rather than scattering unnumbered files or unnecessary subdirectories.
3. **Consistent Identifier Conventions:**
   * **Doc filenames (`docs/`):** `NN-kebab-case.md` (e.g., `03-machine-learning.md`).
   * **Topic-group / code folder slugs (inside module docs):** `NN_snake_case` (e.g., `01_data_preprocessing_and_feature_engineering`) so directories remain Python-friendly.
4. **Preserve Content & Add Supporting Details Only:**
   * Keep existing module names, group titles, folder slugs, statuses, and topics intact; add supporting tables, navigation links, or checklists cleanly around them.

---

## Checklist When Creating a New Module Document

1. Look up the module's canonical `NN-module-slug.md` filename in [00-curriculum.md](./00-curriculum.md).
2. Create `docs/NN-<module-slug>.md` using the **Module Document Template** below without omitting metadata, the group overview table, or topic/deliverable checklists.
3. Update the corresponding row in [00-curriculum.md](./00-curriculum.md):
   * Convert the plain filename to a clickable link (`[NN-module-slug.md](./NN-module-slug.md)`).
   * Update the module's status and the **Active Module** section if applicable.
4. Verify all relative file links and `#group-...` / `#group-overview` anchors resolve properly.

---

## Module Document Template

Copy this template when creating a new module file in `docs/` (for example, `docs/04-deep-learning-and-transformers.md`):

~~~~markdown
# <Module Name> (<Duration / Sprint if applicable>)

[← Back to Curriculum](./00-curriculum.md)

* **Module:** `<NN>`
* **Status:** `<In Progress / Planned / Completed>`
* **Scope:** `<X> Groups · <Y> Topics`
* **Goal:** `<Primary learning and engineering goal for this module.>`

---

## Study & Practice Workflow

1. **Theory & Notes** — Understand core concepts and record concise notes.
2. **Hands-On Practice** — Apply concepts through real-world datasets, experiments, or exercises.
3. **Clean Modular Code** — Organize reusable implementation inside each group's folder slug (`NN_.../`).
4. **Daily Git Commits** — Commit incremental progress cleanly each day.

---

## Group Overview

| Group | Title | Folder Slug | Status | Topics |
| :---: | :--- | :--- | :--- | :---: |
| `01` | [Group Title](#group-01-group-title) | `01_group_slug` | `Upcoming` | `2` |

---

## Detailed Topics by Group

### Group 01: Group Title

* **Folder Slug:** `01_group_slug`
* **Status:** `Upcoming`

**Topics:**
* [ ] Topic 1
* [ ] Topic 2

**Group Deliverables:**
* [ ] Theory & notes
* [ ] Hands-on practice
* [ ] Clean modular code (`01_group_slug/`)
* [ ] Git commits pushed

[↑ Group Overview](#group-overview)
~~~~
