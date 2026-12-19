"""Regenerate the sidebar in _quarto.yml, the cards in index.qmd and the table in README.md.

Only days whose lesson file exists are linked. The others show as "coming soon".
Run from the repository root:  python tools/sync_site.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from days import DAYS, LEVELS, REPO, SITE, filename  # noqa: E402

root = Path(__file__).resolve().parent.parent
exists = lambda d, s: (root / "lessons" / f"{filename(d, s)}.qmd").exists()  # noqa: E731


def level_name(day):
    for n, long, short, rng in LEVELS:
        if day in rng:
            return n, long, short


def replace_block(text, name, new):
    pat = re.compile(rf"([^\n]*BEGIN {name}[^\n]*\n).*?([^\n]*END {name}[^\n]*)", re.S)
    assert pat.search(text), name
    return pat.sub(lambda m: m.group(1) + new + m.group(2), text)


# --- sidebar ---
side = ""
for n, long, short, rng in LEVELS:
    items = [(d, s) for d, s, t, c in DAYS if d in rng and exists(d, s)]
    if not items:
        continue
    side += f'      - section: "{long}"\n        contents:\n'
    for d, s in items:
        side += f"          - lessons/{filename(d, s)}.qmd\n"
q = (root / "_quarto.yml").read_text()
q = replace_block(q, "sidebar", side)
(root / "_quarto.yml").write_text(q)

# --- home cards ---
cards = ""
for n, long, short, rng in LEVELS:
    cards += f"### {long}\n\n::: {{.day-grid}}\n"
    for d, s, t, c in DAYS:
        if d not in rng:
            continue
        if exists(d, s):
            cards += f"::: {{.day-card}}\n[Day {d}]{{.day-num}}\n\n**[{t}](lessons/{filename(d, s)}.qmd)**\n\n{c}\n:::\n\n"
        else:
            cards += f"::: {{.day-card .soon}}\n[Day {d}]{{.day-num}}\n\n**{t}**\n\nComing soon\n:::\n\n"
    cards += ":::\n\n"
i = (root / "index.qmd").read_text()
i = replace_block(i, "cards", cards)
(root / "index.qmd").write_text(i)

# --- README table ---
rows = "| Day | Level | Topic | Run in browser | Source |\n|---|---|---|---|---|\n"
for d, s, t, c in DAYS:
    lvl = level_name(d)[2]
    if exists(d, s):
        f = filename(d, s)
        rows += f"| {d} | {lvl} | {t} | [Open lesson]({SITE}/lessons/{f}.html) | [`{f}.qmd`](lessons/{f}.qmd) |\n"
    else:
        rows += f"| {d} | {lvl} | {t} | Coming soon | |\n"
r = (root / "README.md").read_text()
r = replace_block(r, "table", rows + "\n")
(root / "README.md").write_text(r)
print("synced")
