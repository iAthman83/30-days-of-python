# Contributing to 30 Days of Python for Data Science

Thank you for helping. Corrections, clearer explanations and new exercises are all welcome.

## Reporting a problem

[Open an issue](https://github.com/iAthman83/30-days-of-python/issues) and include the day, the section and what went wrong. If an exercise marks a correct answer as wrong, paste the code you ran.

## Making a change

1. Fork the repository and create a branch.
2. Edit the lesson in `lessons/`. Each lesson is a Quarto file (`.qmd`).
3. Run the checks and preview the site (see below).
4. Open a pull request that explains what you changed and why.

## Lesson rules

- Follow the lesson template: Objectives, concept sections, worked examples, Exercises, Your turn, Common mistakes, Summary, Further reading.
- Teach pandas 3 behaviour, and never chained assignment.
- Every lesson has at least 3 graded exercises (the maintainer's own lessons have at least 5). Each exercise needs a hint, a solution (in a `python` code block) and a check block that sets `feedback` to a dictionary with `correct` and `message`.
- Use only concepts from earlier lessons, or name the prerequisite at the top.
- Write in British English, in short, plain sentences.
- Use only openly licensed data. Add new files to `data/` and describe them in `data/README.md`.
- List every package a lesson imports under `pyodide: packages:` in its YAML header, so it installs in the browser, and declare each data file under `pyodide: resources:`. Keep `engine: markdown` in the front matter.
- If an example is meant to fail, include the comment `# Error expected` in the code block.

## Checking your work

You need [uv](https://docs.astral.sh/uv/) and [Quarto](https://quarto.org/docs/get-started/).

```sh
uv sync
uv run python tests/check_lessons.py   # runs every example and checks every solution
quarto preview                  # opens the site in your browser
```

Then open the lesson you changed in the preview and run the exercises in the browser.
