"""The 30 days: single source of truth for the sidebar, home cards and README table.

Run `python tools/sync_site.py` after adding or renaming a day.
"""

LEVELS = [
    (1, "Level 1: Python foundations", "Foundations", range(1, 7)),
    (2, "Level 2: Data wrangling", "Data wrangling", range(7, 14)),
    (3, "Level 3: Analysis and modelling", "Analysis", range(14, 23)),
    (4, "Level 4: Advanced and professional", "Advanced", range(23, 31)),
]

# (day, slug, title, one-line card summary)
DAYS = [
    (1, "hello-python", "Hello, Python", "Run code, variables, types, f-strings and errors"),
    (2, "decisions-and-loops", "Decisions and loops", "if, for and while"),
    (3, "collections", "Collections", "Lists, tuples, dicts, sets and comprehensions"),
    (4, "functions-and-modules", "Functions and modules", "Write functions and use the standard library"),
    (5, "files-and-errors", "Files, errors and your first data", "Read CSV and JSON, handle errors"),
    (6, "project-survey-summariser", "Project 1: Survey summariser", "A plain-Python data tool"),
    (7, "numpy", "NumPy: fast arrays", "Vectorised maths, broadcasting, random numbers"),
    (8, "pandas-tables", "pandas I: tables", "Load, inspect, select and filter"),
    (9, "pandas-cleaning", "pandas II: cleaning", "Missing values, types, text and dates"),
    (10, "pandas-transform", "pandas III: transform and summarise", "assign, groupby, pivot tables"),
    (11, "combine-and-reshape", "Combine and reshape", "merge, concat, melt and pivot"),
    (12, "sql-duckdb", "SQL with DuckDB", "Query data with SQL"),
    (13, "project-messy-data", "Project 2: Clean, join and summarise", "Fix a messy dataset end to end"),
    (14, "matplotlib", "Visualisation I: matplotlib", "Charts and choosing the right one"),
    (15, "seaborn-eda", "Visualisation II: seaborn and EDA", "Statistical charts and exploration"),
    (16, "statistics-describing", "Statistics I: describing data", "Distributions, sampling and uncertainty"),
    (17, "statistics-inference", "Statistics II: inference", "Intervals, tests and A/B tests"),
    (18, "regression", "Regression and modelling", "Linear and logistic regression"),
    (19, "ml-workflow", "Machine learning I: the workflow", "Split, fit, score, baseline"),
    (20, "ml-pipelines", "Machine learning II: pipelines and leakage", "Preprocessing and honest evaluation"),
    (21, "ml-models-tuning", "Machine learning III: models and tuning", "Trees, forests, tuning and trust"),
    (22, "project-churn", "Project 3: Predict customer churn", "A full modelling project"),
    (23, "time-series", "Time series", "Resample, lag and forecast"),
    (24, "unsupervised", "Unsupervised learning", "Clustering and PCA"),
    (25, "text", "Working with text", "TF-IDF and text classification"),
    (26, "debugging-testing", "Professional practice I", "Debugging, testing and clean code"),
    (27, "projects-environments-speed", "Professional practice II", "Projects, environments and speed"),
    (28, "project-forecasting", "Project 4: A tested forecasting tool", "Forecast, segment and test"),
    (29, "capstone-1", "Capstone, day 1", "Question, data and exploration"),
    (30, "capstone-2", "Capstone, day 2", "Model, finding and review"),
]

SITE = "https://iathman83.github.io/30-days-of-python"
REPO = "https://github.com/iAthman83/30-days-of-python"


def filename(day, slug):
    return f"day-{day:02d}-{slug}"
