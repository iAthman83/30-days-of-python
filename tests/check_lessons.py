"""Check every lesson in lessons/ outside the browser.

For each lesson this script:
  1. runs every plain {pyodide} example block, in order, in one namespace
     (a block may only fail if it contains the comment "# Error expected");
  2. for every exercise, runs its setup blocks and its first solution, then
     runs the exercise's check block and requires feedback["correct"] to be True;
  3. confirms each exercise has a hint, a solution and a check;
  4. confirms every third-party package a lesson imports is listed under
     `pyodide: packages:` in the lesson's YAML header, and the lesson sets
     `engine: markdown`.

Exercises run in their own namespace, so a lesson must put what an exercise
needs (imports, data loading) in that exercise's setup block.

Run from the repository root:  uv run python tests/check_lessons.py [lesson-file ...]
"""
import ast
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")

ROOT = Path(__file__).resolve().parent.parent
MIN_EXERCISES = 5

# import name -> package name Pyodide needs
THIRD_PARTY = {
    "numpy": "numpy",
    "pandas": "pandas",
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
    "scipy": "scipy",
    "statsmodels": "statsmodels",
    "sklearn": "scikit-learn",
    "duckdb": "duckdb",
    "polars": "polars",
    "pytest": "pytest",
}

FENCE = re.compile(r"^```\{pyodide\}\s*$")
SOLUTION = re.compile(r'^:::+\s*\{\s*\.solution\s+exercise="([^"]+)"')
HINT = re.compile(r'^:::+\s*\{\s*\.hint\s+exercise="([^"]+)"')


def parse_options(opt_lines):
    opts = {}
    for line in opt_lines:
        m = re.match(r"#\|\s*([a-z-]+):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val.startswith("[") and val.endswith("]"):
            val = [v.strip() for v in val[1:-1].split(",") if v.strip()]
        opts[key] = val
    return opts


def parse_lesson(path):
    lines = path.read_text().splitlines()
    blocks, solutions, hints = [], {}, set()
    i = 0
    while i < len(lines):
        line = lines[i]
        if FENCE.match(line):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            body = lines[i + 1:j]
            opt = [l for l in body if l.startswith("#|")]
            code = "\n".join(l for l in body if not l.startswith("#|"))
            blocks.append({"opts": parse_options(opt), "code": code, "line": i + 1})
            i = j
        elif (m := SOLUTION.match(line)):
            ex = m.group(1)
            j = i + 1
            while not lines[j].startswith("```python"):
                j += 1
            k = j + 1
            while not lines[k].startswith("```"):
                k += 1
            solutions.setdefault(ex, "\n".join(lines[j + 1:k]))
            i = k
        elif (m := HINT.match(line)):
            hints.add(m.group(1))
        i += 1
    return lines, blocks, solutions, hints


def yaml_packages(lines):
    end = [n for n, l in enumerate(lines) if l == "---"][1]
    head = lines[:end]
    pkgs = []
    start = next((n for n, l in enumerate(head) if re.match(r"\s+packages:", l)), None)
    if start is None:
        return pkgs
    k = start + 1
    while k < len(head) and re.match(r"\s+-\s", head[k]):
        pkgs.append(head[k].split("-", 1)[1].strip())
        k += 1
    return pkgs


def eval_last(code, ns):
    """Run code; return the value of the last expression, like the browser does."""
    tree = ast.parse(code)
    value = None
    for node in tree.body:
        if isinstance(node, ast.Expr):
            value = eval(compile(ast.Expression(node.value), "<lesson>", "eval"), ns)
        else:
            exec(compile(ast.Module([node], []), "<lesson>", "exec"), ns)
            value = None
    return value


def quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn(*a)


def imports_in(code):
    mods = set()
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return mods
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            mods.add(node.module.split(".")[0])
    return mods


def as_list(v):
    return v if isinstance(v, list) else [v]


def check_lesson(path):
    print(f"\n== {path.name}")
    lines, blocks, solutions, hints = parse_lesson(path)
    failures = []
    fail = failures.append

    text = "\n".join(lines)
    head = text.split("\n---\n")[0]
    if "engine: markdown" not in head:
        fail("front matter needs `engine: markdown`")

    # 4. packages
    declared = set(yaml_packages(lines))
    used = set()
    for b in blocks:
        used |= imports_in(b["code"])
    for code in solutions.values():
        used |= imports_in(code)
    needed = {THIRD_PARTY[m] for m in used if m in THIRD_PARTY}
    if needed - declared:
        fail("imported but not listed under pyodide: packages: " + ", ".join(sorted(needed - declared)))

    # 1. plain examples
    glob_ns = {"__name__": "__lesson__"}
    n_examples = 0
    for b in blocks:
        o = b["opts"]
        if "exercise" in o:
            continue
        n_examples += 1
        expect_error = "# Error expected" in b["code"]
        code = "\n".join(l for l in b["code"].splitlines() if not l.lstrip().startswith("?"))
        try:
            quiet(eval_last, code, glob_ns)
            err = None
        except BaseException as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {e}"
        if err and not expect_error:
            fail(f"example at line {b['line']} failed: {err}")
        if not err and expect_error:
            fail(f"example at line {b['line']} was expected to fail but ran")

    # 2-3. exercises
    labels = []
    for b in blocks:
        o = b["opts"]
        if "exercise" in o and o.get("setup") != "true" and o.get("check") != "true":
            for ex in as_list(o["exercise"]):
                if ex not in labels:
                    labels.append(ex)
    for ex in labels:
        setup = [b for b in blocks if b["opts"].get("setup") == "true" and ex in as_list(b["opts"]["exercise"])]
        check = [b for b in blocks if b["opts"].get("check") == "true" and ex in as_list(b["opts"]["exercise"])]
        if not check:
            fail(f"{ex} has no check block")
            continue
        if ex not in hints:
            fail(f"{ex} has no hint")
        sol = solutions.get(ex)
        if sol is None:
            fail(f"{ex} has no solution")
            continue
        ns = {"__name__": "__exercise__"}
        try:
            for s in setup:
                quiet(eval_last, s["code"], ns)
            result = quiet(eval_last, sol, ns)
            ns["result"] = result
            fb = quiet(eval_last, check[0]["code"], ns)
            if not (isinstance(fb, dict) and fb.get("correct") is True):
                fail(f"{ex}: check did not pass: {fb}")
        except BaseException:  # noqa: BLE001
            tb = traceback.format_exc().strip().splitlines()
            fail(f"{ex}: error: {tb[-1]}")

        # a wrong answer must not pass: the unsolved starter code should fail the check
        starter = next((b for b in blocks if b["opts"].get("exercise") == ex
                        and b["opts"].get("setup") != "true" and b["opts"].get("check") != "true"), None)
        if starter and "______" in starter["code"]:
            ns2 = {"__name__": "__exercise__"}
            try:
                for s in setup:
                    quiet(eval_last, s["code"], ns2)
                try:
                    r2 = quiet(eval_last, starter["code"], ns2)
                except BaseException:  # noqa: BLE001
                    r2 = None  # placeholder is a syntax/name error: not correct, fine
                    ns2["__broken__"] = True
                if not ns2.get("__broken__"):
                    ns2["result"] = r2
                    fb2 = quiet(eval_last, check[0]["code"], ns2)
                    if isinstance(fb2, dict) and fb2.get("correct") is True:
                        fail(f"{ex}: the unsolved starter code passes the check")
            except BaseException:  # noqa: BLE001
                pass

    print(f"   {n_examples} examples, {len(labels)} exercises")
    if len(labels) < MIN_EXERCISES:
        fail(f"only {len(labels)} exercises (minimum is {MIN_EXERCISES})")
    if failures:
        for f in failures:
            print(f"   FAIL {f}")
    else:
        print("   all checks passed")
    return not failures


def main():
    args = [Path(a) for a in sys.argv[1:]]
    files = sorted(a.resolve() for a in args) if args else sorted((ROOT / "lessons").glob("day-*.qmd"))
    work = Path(tempfile.mkdtemp(prefix="lessons-"))
    shutil.copytree(ROOT / "data", work / "data")
    old = Path.cwd()
    os.chdir(work)
    sys.path.insert(0, str(work))
    try:
        results = []
        for f in files:
            results.append(check_lesson(f))
            # clean files written by one lesson so lessons stay independent
            for p in work.iterdir():
                if p.name != "data":
                    shutil.rmtree(p) if p.is_dir() else p.unlink()
            shutil.rmtree(work / "data")
            shutil.copytree(ROOT / "data", work / "data")
    finally:
        os.chdir(old)
    print(f"\n{sum(results)} of {len(results)} lessons passed")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
