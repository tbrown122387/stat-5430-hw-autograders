# HW8 — Reading Data and K-Nearest Neighbors

The source prompt is [`HW8.html`](HW8.html). It asks for two R tasks and a
Python K-nearest neighbors exercise.

## R autograder

- `readAllData(path, extensions)` reads matching files from a folder and
  returns a list of data frames.
- `dfList` contains the four Militarized Interstate Disputes tables.
- `biggestAve` and `whichBiggestAve` identify the largest column mean across
  those tables; `biggestAve2` is the same value calculated with `Reduce()`.
- Submission filename: `hw8.R`.
- Dependencies: `testthat`, `gradeR`.

The four CSVs used by the assignment are included next to the R grader. Tests
also check `readAllData()` against a temporary folder containing mixed file
extensions, so the filtering behavior is deterministic.

## Python autograder

- Reads `X_train.txt` and `y_train.txt` into `x_train` and `y_train`.
- Defines population-standardizing `standardize(arr)` and Euclidean
  `euclid_dist(arr1, arr2)`.
- Replaces each column in `x_train` with its standardized values.
- Sets `my_predict` to the most common label among the five nearest rows to
  the first row, excluding that row.
- Dependencies: `numpy`, `pandas`.

There is one Otter `OK_FORMAT` test file for each of the six Python bullets
in the prompt. They check the requested results and relevant boundary
behavior: population rather than sample standard deviation, zero distance
for identical points, consistent input row counts, and tied majority labels
in the nearest-neighbor result.

The official assignment input files are included at the HW8 folder root and
the local runner bundles them into the Otter grading archive. This lets the
grader check the real training data without an external download.

## Workflow

Each language folder has a passing and intentionally failing sample
submission. From `R/` or `Python/`, run `./test_locally.sh` with each sample
path to check the expected full-credit and failing outcomes. See
[`../../docs/writing-a-new-autograder.md`](../../docs/writing-a-new-autograder.md)
and [`../../docs/autograder-checklist.md`](../../docs/autograder-checklist.md)
for the project workflow and final checklist.

When building the Python Gradescope archive manually from `Python/`, include
the training files explicitly. `otter generate` requires bundled files to
live in the working directory (it rejects `../`-relative paths), so copy
them in first:

```bash
cp ../X_train.txt ../y_train.txt .
otter generate -t tests -r requirements.txt -o autograder.zip X_train.txt y_train.txt
rm X_train.txt y_train.txt
```

Without this step, `hw8.py`'s module-level `pd.read_csv("X_train.txt", ...)`
call fails at import time on Gradescope, which crashes every test rather
than just the ones that touch the data.
