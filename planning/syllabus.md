# 30 Days of Python for Data Science: syllabus (draft for approval)

**Audience:** complete beginners with no programming background, analysts moving from Excel or R, and students who want a path to data science.
**Pace:** one lesson a day, 1.5 to 3 hours each. Project days are longer (3 to 4 hours). The 30 days are a guide, not a deadline. "Expert" means able to take a question from raw data to a tested, explained model. Real fluency takes practice after 30 days, and the course says so.
**Every lesson** has at least 5 graded in-browser exercises (3 is the floor for outside contributors) and one "Your turn" challenge with no checker.
**Every level ends with a project day**, and the course ends with a two-day capstone.
**Stack:** Python 3.14, pandas 3, NumPy, matplotlib, seaborn, SciPy, statsmodels, scikit-learn, DuckDB. All of these run in the browser (see `decision-note.md`).
**Datasets:** small, openly licensed, stored in `data/` (see the dataset table at the end).

The shape follows what the sources agree on: Python and SQL are the baseline for data roles, statistics and machine learning separate analyst from scientist work, and the most common beginner failures are leakage, bad splits and unchecked data (research summary in `decision-note.md`).

**Why 30 and not 21.** At 21 days, four days carried a lesson and a project together, and statistics, machine learning and professional practice were squeezed. At 30 days every project has its own day, statistics and machine learning get three days each, and text, testing and tooling get room to be taught properly.

| Level | Days | Focus | Ends with |
|---|---|---|---|
| 1. Python foundations | 1–6 | The language | Project 1 (Day 6) |
| 2. Data wrangling | 7–13 | NumPy, pandas, SQL | Project 2 (Day 13) |
| 3. Analysis and modelling | 14–22 | Charts, statistics, machine learning | Project 3 (Day 22) |
| 4. Advanced and professional | 23–30 | Time series, unsupervised, text, practice | Project 4 (Day 28), Capstone (Days 29–30) |

---

## Level 1: Python foundations (Days 1–6)

| Day | Title | You will be able to… | Time |
|---|---|---|---|
| 1 | Hello, Python | Run code in the browser and locally; use Python as a calculator; create variables; tell `int`, `float`, `str`, `bool` apart; format text with f-strings; read an error message; use `help()` | 1.5 h |
| 2 | Making decisions and repeating work | Compare values; combine conditions with `and`/`or`/`not`; write `if`/`elif`/`else`, `for` and `while` loops; use `range()`, `break` and `continue` | 2 h |
| 3 | Collections | Build and slice lists, tuples, dicts and sets; loop over them; write list and dict comprehensions; choose the right collection | 2.5 h |
| 4 | Functions and modules | Write functions with parameters, defaults and return values; understand scope; import from the standard library; use `lambda`, `sorted(key=)`, `zip` and `enumerate` | 2.5 h |
| 5 | Files, errors and your first data | Read and write text, CSV and JSON files; handle errors with `try`/`except`; work with paths; answer a real question about a CSV using only core Python, so pandas has a reason to exist | 2.5 h |
| 6 | **Project 1: Survey summariser** | Combine Days 1–5 in one program (below) | 3 h |

### Project 1: Survey summariser

Build a small program in plain Python, with no pandas, that reads `household-survey.csv` and produces a report.
- Read the file, convert types, and skip or flag bad rows with `try`/`except`.
- Write functions for: average income by district, share of households with water, most common crop.
- Save the results as JSON and print a readable summary.
- **Checked by:** graded steps for each function, plus a "Your turn" extension (add a statistic of your choice).

---

## Level 2: Data wrangling (Days 7–13)

| Day | Title | You will be able to… | Time |
|---|---|---|---|
| 7 | NumPy: fast arrays | Create arrays; index and slice; calculate without loops (vectorisation); use broadcasting; compute summary statistics; make reproducible random numbers with a seed | 2.5 h |
| 8 | pandas I: tables | Load a CSV; inspect with `info`, `describe`, `head`; select with `[]`, `.loc` and `.iloc`; filter rows with conditions and `query`; sort. *Excel bridge: sheets, filters and sorting* | 3 h |
| 9 | pandas II: cleaning | Find and handle missing values, duplicates and wrong types; fix text with `.str`; parse and calculate dates with `.dt`; use categoricals; spot outliers | 3 h |
| 10 | pandas III: transform and summarise | Add columns with `assign`; use `groupby` with `agg`; build `pivot_table` and `crosstab`; write readable method chains. *Excel bridge: pivot tables* | 3 h |
| 11 | Combine and reshape | Join tables with `merge` and check the result (row counts, unmatched keys); stack with `concat`; reshape with `melt` and `pivot`; explain tidy data. *Excel bridge: VLOOKUP* | 2.5 h |
| 12 | SQL with DuckDB | Write `SELECT`, `WHERE`, `GROUP BY`, `JOIN`, `ORDER BY`; use window functions and CTEs; query a pandas DataFrame with SQL; know when SQL beats pandas | 3 h |
| 13 | **Project 2: Clean, join and summarise a messy dataset** | Combine Days 7–12 (below) | 3.5 h |

### Project 2: Clean, join and summarise a messy dataset

Take a deliberately messy copy of the household survey (wrong types, stray spaces, mixed date formats, duplicates, missing incomes, a district spelt three ways) and the district table.
- Clean it with pandas and document each fix.
- Join the district table, and report any unmatched rows.
- Produce a summary table (income and water access by district and region) in pandas, then reproduce two of the numbers in SQL to prove they agree.
- **Checked by:** graded checks on row counts, cleaned types and the final table.

---

## Level 3: Analysis and modelling (Days 14–22)

| Day | Title | You will be able to… | Time |
|---|---|---|---|
| 14 | Visualisation I: matplotlib | Draw line, bar, scatter and histogram charts; label axes and titles; use subplots; choose the right chart for a question; avoid misleading charts | 2.5 h |
| 15 | Visualisation II: seaborn and exploratory analysis | Make statistical charts with seaborn (distributions, relationships, categories, heatmaps); run a repeatable exploratory data analysis (EDA) routine; turn a chart into a one-line finding | 3 h |
| 16 | Statistics I: describing data and uncertainty | Describe data with mean, median, spread and quantiles; explain distributions, sampling and the central limit theorem by simulation; understand probability and conditional probability with simulation; spot bias in how data was collected | 3 h |
| 17 | Statistics II: inference | Build confidence intervals and bootstrap them; run t-tests and chi-squared tests with SciPy; read a p-value correctly; understand effect size, power and multiple testing; run and read an A/B test | 3 h |
| 18 | Regression and statistical modelling | Fit linear and logistic regression with statsmodels; read coefficients, intervals and R²; check residuals; separate correlation from causation | 3 h |
| 19 | Machine learning I: the scikit-learn workflow | Split data into train and test sets; fit, predict and score; compute accuracy, precision, recall, F1, MAE and RMSE; set a baseline; spot overfitting and underfitting | 3 h |
| 20 | Machine learning II: preprocessing, pipelines and leakage | Impute, scale and encode features; build a `Pipeline` with `ColumnTransformer`; explain and avoid data leakage; use cross-validation properly (stratified, grouped) | 3 h |
| 21 | Machine learning III: models, tuning and trust | Compare linear models, decision trees, random forests and gradient boosting; tune with `GridSearchCV`; handle class imbalance; read feature importance and permutation importance; ask whether a model is fair and fit for use | 3 h |
| 22 | **Project 3: Predict customer churn** | Combine Days 14–21 (below) | 4 h |

### Project 3: Predict customer churn

Work through a full modelling task on `customer-churn.csv`, which has planted traps.
- Explore the data with charts, and test one business question with a statistical test.
- Find and remove the leaky column, and handle missing values and class imbalance.
- Build a pipeline, compare at least two models with cross-validation against a baseline, and tune the best one.
- Write a half-page finding for a manager: what drives churn, how good the model is, and where it should not be trusted.
- **Checked by:** graded checks that the split is clean, the baseline is beaten and the leaky column is gone.

---

## Level 4: Advanced and professional (Days 23–30)

| Day | Title | You will be able to… | Time |
|---|---|---|---|
| 23 | Time series | Use a datetime index; resample and roll windows; build lag features; split by time, not at random; beat a naive forecast baseline | 3 h |
| 24 | Unsupervised learning | Scale features; cluster with k-means and choose *k*; reduce dimensions with PCA; read and challenge the result | 2.5 h |
| 25 | Working with text | Clean and tokenise text; build bag-of-words and TF-IDF features; train a text classifier; read its mistakes. *(Large language models are covered in "where next", not here)* | 2.5 h |
| 26 | Professional practice I: debugging, testing and clean code | Read tracebacks; debug with `breakpoint()` and print checks; write type hints, docstrings and tests with pytest; refactor repeated code into functions. *(Pytest runs locally)* | 3 h |
| 27 | Professional practice II: projects, environments and speed | Structure a project folder; use virtual environments (`uv`) and Git; keep results reproducible; profile and speed up slow code; meet Polars as a faster DataFrame library. *(Mostly local)* | 3 h |
| 28 | **Project 4: A tested forecasting tool** | Combine Days 23–27 (below) | 4 h |
| 29 | **Capstone, day 1: question, data and exploration** | Choose a question and dataset; plan the work; clean the data and record each decision; explore with charts and one statistical test | 4 h |
| 30 | **Capstone, day 2: model, finding and review** | Build and validate a model or forecast against a baseline; state its limits; write a one-page finding for a non-technical reader; review your work against the rubric | 4 h |

### Project 4: A tested forecasting tool

Turn a notebook-style analysis into a small, reliable tool using `sales-daily.csv`.
- Build a forecast with lag features and a time-based split, and show that it beats a naive baseline.
- Segment the shops or products with clustering and describe the groups.
- Move the code into functions with type hints in a module, and write pytest tests for the cleaning and forecasting steps.
- In the browser you write and check the functions. Running pytest, `uv` and Git is a local step with a provided starter folder and expected output.
- **Checked by:** graded checks in the browser, and `pytest` passing locally.

### Capstone (Days 29–30)

You pick the question. Choose one of three prepared datasets (see the table below) or bring your own, then deliver:
1. A written question and a plan.
2. Cleaned data with each cleaning decision recorded.
3. Exploratory analysis with at least three charts and one statistical test.
4. A validated model or forecast, compared with a baseline, with honest limits stated.
5. A one-page finding for a non-technical reader.

The capstone has a rubric (question, data handling, correctness, communication, honesty about limits) and a worked example from one dataset. Because it is open, it has no automatic marking. The browser checks only the steps that have one right answer, such as a clean split. The course ends with a "where next" page.

---

## What is deliberately left out of the 30 days

Deep learning, large language model applications, Spark and cloud deployment appear in senior job postings but need a solid base first and cannot run in a browser tab. The "where next" page points to free resources for each.

## Lesson template (used for every lesson day)

1. **Objectives:** 3–5 things you will be able to do
2. **Concept:** short explanation, with an Excel or R comparison where useful
3. **Worked examples:** runnable code you can edit
4. **Exercises:** at least 5 graded in-browser exercises with hints and solutions
5. **Your turn:** an open challenge
6. **Common mistakes**
7. **Summary**
8. **Further reading:** free sources only (Python docs, pandas user guide, scikit-learn user guide, *Python for Data Analysis*, *Python Data Science Handbook*)

Project days use a different template: brief, starter data, graded steps, a stretch task, and a worked solution revealed at the end.

## Datasets

| Dataset | Used on | Source and licence |
|---|---|---|
| `household-survey.csv`, `district-info.csv` | Days 5–6, 9–13 | Synthetic, reused from 21 Days of R, so learners can compare the two courses. CC0 |
| `survey-messy.csv` (new) | Project 2 | A deliberately dirty version of the household survey. Synthetic, CC0 |
| `penguins.csv` | Days 8, 14–19, 24 | palmerpenguins, CC0 |
| `gapminder.csv` | Days 10, 14–15 | Gapminder Foundation, CC BY 3.0 |
| `sales-daily.csv` (new) | Days 16, 23, Project 4 | Synthetic, generated with a fixed seed. CC0 |
| `customer-churn.csv` (new) | Days 17–21, Project 3 | Synthetic, with built-in traps (a leaky column, missing values, an imbalanced target). CC0 |
| `support-tickets.csv` (new) | Day 25 | Synthetic short messages with categories. CC0 |
| scikit-learn bundled sets (diabetes, breast cancer, wine) | Days 19–24 | Ship with scikit-learn |
| Capstone choices (new, three datasets, for example health clinic visits, school attendance and market prices) | Days 29–30 | Synthetic and themed on humanitarian and development work, CC0. A real open dataset is an option, see the open questions |

Every dataset is checked for licence before it goes in `data/`, and `data/README.md` records the source.

## Open questions for you

1. **Audience wording:** same three groups as the R course, or aim more at career changers into data science?
2. **Polars:** a section on Day 27 (proposed), or a full day in place of something else?
3. **Capstone data:** three synthetic datasets to choose from (proposed, safe and testable), or add a real open dataset such as one from HDX? Real data needs a licence check and a slower CI test.
4. **Progress tracking:** the R course has none. A "mark day complete" tick saved on the phone (no account) is cheap to add. Want it?
5. **Name and repository:** `30-days-of-python` on GitHub under `iAthman83`, or keep the "21 Days" naming style with a different title?
6. **Text day:** Day 25 (text and TF-IDF) is the most optional day. Keep it, or swap it for a deeper day on SQL or on statistics?
