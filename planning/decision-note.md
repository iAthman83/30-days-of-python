# Tool decision note and research summary (30-day plan)

*Checked 19 December 2026.*

## Decision (proposed)

Build the course the same way as 21 Days of R: a **Quarto website** whose exercises run in the browser through **Quarto Live**, using **Pyodide** (Python compiled to WebAssembly) instead of webR, published to GitHub Pages by GitHub Actions. A phone only needs a modern browser. Nothing is installed and no server runs.

## What the R course uses, and what carries over

| Part of 21 Days of R | Python version |
|---|---|
| Quarto website, `live-html` format, `_extensions/r-wasm/live` | Same extension. It already contains the Pyodide templates |
| `{webr}` code blocks, `webr:` YAML (`packages`, `resources`) | `{pyodide}` blocks, `pyodide:` YAML with the same keys |
| Exercise, hint, solution and check blocks, in R | Same structure. Check blocks are Python and return `{"correct": ..., "message": ...}` |
| `tests/check-lessons.R` runs every example and solution outside the browser | `tests/check_lessons.py` does the same in real Python, plus checks that every imported package is declared in the YAML |
| Sidebar, home cards, README table and CI package list kept in step | Same rules, copied into `.claude/CLAUDE.md` |
| `assets/*.scss`, `lessons/_metadata.yml`, About, Setup, licences, `CONTRIBUTING.md` | Reuse and adapt |
| Synthetic Ugandan household data | Reuse `household-survey.csv` and `district-info.csv` |

## Options compared

| Tool | Works on GitHub Pages | Graded exercises | Phone fit | Verdict |
|---|---|---|---|---|
| **Quarto Live + Pyodide** | Yes, static files | Yes (hints, solutions, check blocks) | Good: lesson text reads well, editors work | **Primary** |
| JupyterLite | Yes | No built-in grading | Poor: the notebook interface is built for a desktop | Rejected |
| marimo (WASM export) | Yes | No built-in grading | Untested | Rejected for now: would mean rebuilding the exercise system |
| Google Colab, Binder | No: needs an account or a server | No | Awkward | Rejected |
| Plain Quarto + local Jupyter | Yes | No | No in-browser running | Fails the "follow along on a phone" goal |

I did not test JupyterLite or marimo on a phone. The rejection rests on their documentation and on the grading gap.

## What I verified

I loaded the newest Pyodide (release 314.0.8, Python 3.14.2) in Node and ran a script that imports and uses the course stack.

| Package | Version in Pyodide 314.0.8 | Notes |
|---|---|---|
| pandas | 3.0.2 | New string dtype and copy-on-write are on by default |
| NumPy | 2.4.6 | |
| matplotlib | 3.10.8 | |
| SciPy | 1.18.0 | |
| scikit-learn | 1.8.0 | |
| statsmodels | 0.14.6 | |
| DuckDB | 1.5.1 | Queried a pandas DataFrame with SQL |
| Polars | 1.33.1 | Available |
| seaborn | not built in | Installs from PyPI at run time with `micropip` (version 0.13.2 worked). The lesson page must call `micropip.install("seaborn")` |
| pytest | 9.0.2 | Available |

Approximate first-load download for common package sets (compressed wheels, plus about 9 MB for the Python engine itself):

| Package set | Download |
|---|---|
| pandas | about 8 MB |
| pandas + matplotlib | about 17 MB |
| pandas + scikit-learn | about 27 MB |
| pandas + scikit-learn + matplotlib + statsmodels + SciPy | about 44 MB |
| DuckDB + pandas | about 17 MB |

Each lesson declares only the packages it needs. The browser caches them, so a second visit is fast.

## Risks, and how the plan handles them

1. **Quarto Live version gap (the main technical risk).** The extension in the R course (and the latest release, v0.2.0 of May 2026) bundles Pyodide **0.28.1**. That version has Python 3.13, pandas **2.3** and no DuckDB or Polars. The newer Pyodide cannot be pointed at with `engine-url` alone, because the bundled worker checks that its own version matches the engine and throws if it does not.
   - **Plan:** Day 0 spike. Rebuild the extension's Pyodide worker against Pyodide 314 and test one graded exercise. This is a small, contained change.
   - **Fallback if the spike fails:** use Pyodide 0.28.1 with pandas 2.3. Turn on the pandas 3 behaviours (`pd.options.future.infer_string = True`, `pd.options.mode.copy_on_write = True`) so learners still write pandas 3 code. DuckDB moves to a micropip install or is dropped to local-only, and Polars becomes local-only.
2. **Phones.** iOS Safari has no fixed memory limit but can kill a tab under memory pressure, and WebKit has had Pyodide-specific bugs. The scikit-learn lessons (Days 19–21 and 24–25) are the heaviest. The plan keeps package sets small per lesson, tells learners to close other tabs, and includes a real-phone test pass on an iPhone and an Android phone before release. I could not test on a phone in this session.
3. **Slow first load.** About 10–45 MB depending on the lesson. The home page and each lesson say so, as the R course does.
4. **Local-only steps.** Days 26–28 (virtual environments, Git, pytest on files) and parts of the capstone need a computer. They are marked "Run this on your own computer", with expected output shown as static code, as in the R course.
5. **seaborn needs the network at run time** through micropip. It is pure Python and small, but it adds a second download from Day 15 onward. If it proves flaky, the plan is to vendor the wheel in the site.

## Research behind the topic list

Sources I read or searched. Job-posting studies differ widely in sample and method, so I used them for direction, not exact numbers.

**What employers ask for**
- [365 Data Science, job market study of 1,000 postings](https://365datascience.com/career-advice/data-scientist-job-market/): Python leads, SQL and machine learning follow.
- [KDnuggets, what senior data science postings ask for in 2026](https://www.kdnuggets.com/what-senior-data-science-job-postings-actually-ask-for-in-2026): the shift from building models to running them in production, plus rising GenAI and cloud requirements.
- Other 2026 posting analyses (Medium, DEV Community): Python and SQL are the baseline, and statistics appears more in scientist than analyst roles.
- [Stack Overflow Developer Survey 2025](https://survey.stackoverflow.co/2025/) (Python usage up 7 points) and the JetBrains/PSF Python Developers Survey (pandas and NumPy remain the main data exploration tools; Polars is growing).

**What good courses and books teach, and in what order**
- [*Python for Data Analysis*, 3rd edition, Wes McKinney](https://www.oreilly.com/library/view/python-for-data-analysis/9781098104023/): Python basics, NumPy, pandas, loading, cleaning, merging and reshaping, plotting, aggregation, time series, modelling.
- [*Python Data Science Handbook*, Jake VanderPlas](https://jakevdp.github.io/PythonDataScienceHandbook/index.html): NumPy, pandas, matplotlib, scikit-learn.
- Kaggle Learn (Python, Pandas, Data Visualization, Intro to Machine Learning, Intermediate Machine Learning, Feature Engineering, Data Cleaning, SQL).
- [Real Python learning paths](https://realpython.com/learning-paths/data-science-python-core-skills/): core Python, then pandas, then visualisation, then maths.
- The [scikit-learn common pitfalls guide](https://scikit-learn.org/stable/common_pitfalls.html): pipelines as the main defence against leakage.
- Curriculum frameworks (EDISON Data Science Framework, ACM data science task force): analytics, data management, engineering and research methods as the core areas. I did not find their ethics and communication detail, so those two topics rest on the job-posting and course evidence only.

**Library choices**
- [pandas 3.0 release notes](https://pandas.pydata.org/community/blog/pandas-3.0.html) (January 2026): new default string type, copy-on-write on by default. These change how pandas code behaves, so the course teaches pandas 3 from the start.
- Polars versus pandas comparisons (Real Python, Databricks, KDnuggets and others): most agree beginners should learn pandas first because of its ecosystem and learning material, then add Polars. Hence a short Polars section on Day 27, not a full track.
- [Quarto Live](https://r-wasm.github.io/quarto-live/) documentation and its release notes, and the [Pyodide package list](https://pyodide.readthedocs.io/en/stable/usage/packages-in-pyodide.html).

**Mistakes the course is built to prevent**
Searches on beginner machine learning errors agree on the same list, and each is a deliberate teaching point: preprocessing before the train/test split (leakage), duplicate rows across splits, random splits on time series or grouped data, ignoring class imbalance, features that use future information, and missing random seeds.

## Local tooling

Python and Node are available on this machine. Quarto lives at `~/.local/quarto/bin` (from the R project) and is not on `PATH`. A Python environment with pandas, scikit-learn, statsmodels, seaborn, DuckDB and pytest is needed to run the lesson checks, and I will create it with `uv` inside the project.
