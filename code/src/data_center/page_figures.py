"""Where every figure on a public page comes from: ``data_center/page_figures.tsv``.

Each row names a page, a figure on it, in the order they stand, and its home. A figure is a dollar,
a ratio, a percent, or a count of GPU modules, nodes or megawatts. A home is one of:

* a sum over published numbers, such as ``(node2031.cost_over_ground - 1) * 100``.
  ``node2036`` and ``fleet2036`` are a year's records in the base case, ``set`` its
  settings; ``july:`` in front reads the feasibility case and ``ground:`` the ground
  reference. ``$..B`` and ``$..M`` read millions of dollars, a bare ``$`` dollars.
* ``claim:ID``, a row of ``research/SOURCE_INDEX.md`` that states the figure today;
* ``page:PATH``, another page of the repository that states it.

After a promotion, from ``code/``, ``uv run python -m data_center.page_figures`` writes every figure
again from its home. ``tests/data_center/test_pages.py`` refuses a figure that has none.
"""

from __future__ import annotations

import ast
import csv
import functools
import json
import operator
import re
import sys
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from typing import Final, NamedTuple

ROOT: Final[Path] = Path(__file__).resolve().parents[3]
TABLE: Final[Path] = ROOT / "data_center/page_figures.tsv"
SOURCE_INDEX: Final[Path] = ROOT / "research/SOURCE_INDEX.md"

WHOLE_PAGE: Final[re.Pattern[str]] = re.compile(r"(?s).+")
OUR_PART_OF_THE_README: Final[re.Pattern[str]] = re.compile(
    r"^\| \*\*Orbital AI-inference data center\*\*[^\n]*"
    r"|^## Orbital AI Data Center\n(?s:.*?)(?=^## )",
    re.MULTILINE,
)

PAGES: Final[Mapping[str, re.Pattern[str]]] = {
    "data_center/conclusion.md": WHOLE_PAGE,
    "data_center/structural_case.md": WHOLE_PAGE,
    "data_center/ai1_comparison.md": WHOLE_PAGE,
    "data_center/README.md": WHOLE_PAGE,
    "data_center/CURRENT_STATE.md": WHOLE_PAGE,
    "README.md": OUR_PART_OF_THE_README,
}
"""The public pages that quote this model, and the part of each that does."""

FIGURE: Final[re.Pattern[str]] = re.compile(
    r"-?\$\d+(?:,\d{3})*(?:\.\d+)?(?:[BMK]\b)?"
    r"|\d+\.\d+(?:x| times)\b|(?:(?<!\d)-)?\d+(?:\.\d+)?(?:%| percent\b)"
    r"|\d+(?:,\d{3})*(?:\.\d+)? (?:GPU modules|(?:new |living )?nodes|MW)\b"
)
"""A figure a page must have a home for."""

UNSEEN: Final[re.Pattern[str]] = re.compile(r"\]\([^)]*\)|https?://\S+")
"""What a reader never sees: a link's target."""

MUSD_PER_SUFFIX: Final[Mapping[str, float]] = {"B": 1000.0, "M": 1.0, "K": 0.001}

ADDRESS: Final[re.Pattern[str]] = re.compile(
    r"(?:(?P<file>[a-z]\w*):)?(?P<path>[a-z]\w*(?:\.[A-Za-z_0-9]+)+)"
)
_YEAR_RECORD: Final[re.Pattern[str]] = re.compile(r"^(node|fleet)(\d{4})\.")
_YEARS: Final[Mapping[str, str]] = {"node": "physical", "fleet": "business"}

_OPERATORS: Final[Mapping[type[ast.operator], Callable[[float, float], float]]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

type Json = object


class Row(NamedTuple):
    """One figure on one page and where it comes from."""

    page: str
    figure: str
    home: str


class Number(NamedTuple):
    """A published number and the unit the file gives it."""

    value: float
    unit: str


class PageFigureError(LookupError):
    """A home leads nowhere, or does not say the figure the page shows."""


FILES: Final[Mapping[str, str]] = {
    "base": "data_center/models/space/default.json",
    "july": "data_center/models/space/feasibility.json",
    "ground": "data_center/models/ground/default.json",
}
"""The published files a home can read."""


@functools.cache
def _opened(file: str) -> Json:
    if file not in FILES:
        raise PageFigureError(f"no published file is called {file!r}")
    return json.loads((ROOT / FILES[file]).read_text(encoding="utf-8"))


def _is_called(item: Mapping[str, Json], key: str) -> bool:
    return item.get("name") == key or str(item.get("path", "")).endswith(f".{key}")


def look_up(file: str, path: str) -> Number:
    """The published number at an address."""
    if match := _YEAR_RECORD.match(path):
        path = f"{_YEARS[match[1]]}.years.{match[2]}.{path[match.end() :]}"
    elif path.startswith("set."):
        path = f"inputs.config.{path.removeprefix('set.')}"
    node = _opened(file)
    for key in path.split("."):
        if isinstance(node, list):
            node = next((n for n in node if isinstance(n, dict) and _is_called(n, key)), None)
        else:
            node = node.get(key) if isinstance(node, dict) else None
    value = node.get("value") if isinstance(node, dict) else node
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise PageFigureError(f"no number at {file}:{path}")
    return Number(float(value), str(node.get("unit")) if isinstance(node, dict) else "")


def _sum(node: ast.expr) -> float:
    match node:
        case ast.Constant(value=int() | float() as number):
            return float(number)
        case ast.UnaryOp(op=ast.USub(), operand=inner):
            return -_sum(inner)
        case ast.BinOp(left=left, op=op, right=right) if type(op) in _OPERATORS:
            return _OPERATORS[type(op)](_sum(left), _sum(right))
    raise PageFigureError(f"a home is sums over addresses, not {ast.unparse(node)}")


def _kind(told: str) -> str:
    """Money, a percent or neither: what a figure is written as, or a unit measures."""
    if "$" in told or "USD" in told:
        return "money"
    return "percent" if "%" in told or "percent" in told else "number"


def _in_its_unit(figure: str, units: Sequence[str]) -> bool:
    """Money is told from money, and one number on its own only as what it is."""
    shown, kinds = _kind(figure), {_kind(unit) for unit in units}
    if shown == "money":
        return shown in kinds
    return len(units) > 1 or kinds <= {shown, "number"}


def worked_out(row: Row) -> float:
    """What a home that is a sum comes to."""
    units: list[str] = []

    def number(match: re.Match[str]) -> str:
        value, unit = look_up(match["file"] or "base", match["path"])
        units.append(unit)
        return repr(value)

    numbers = ADDRESS.sub(number, row.home)
    if not units:
        raise PageFigureError(f"a home is sums over addresses, and {row.home} has none")
    if not _in_its_unit(row.figure, units):
        raise PageFigureError(f"{row.figure} is not told in {', '.join(units)}: {row.home}")
    return _sum(ast.parse(numbers, mode="eval").body)


def written_as(figure: str, value: float) -> str:
    """The value in the form the page shows it: the same scale, words and decimals."""
    number = re.search(r"\d+(?:,\d{3})*(?:\.\d+)?", figure)
    if number is None:
        raise PageFigureError(f"{figure} is not a figure")
    digits, tail = len(number[0].partition(".")[2]), figure[number.end() :]
    dollars = "$" if "$" in figure else ""
    scaled = value / MUSD_PER_SUFFIX.get(tail, 1.0) if dollars else value
    return f"{'-' if scaled < 0 else ''}{dollars}{abs(scaled):,.{digits}f}{tail}"


@functools.cache
def _claims() -> Mapping[str, str]:
    rows = SOURCE_INDEX.read_text(encoding="utf-8").splitlines()
    cells = [row.split("|") for row in rows if re.match(r"\|\s*`[A-Z][A-Z0-9_-]+`", row)]
    return {cell[1].strip(" `"): cell[2] for cell in cells}


ONE_FORM: Final[Mapping[str, str]] = {
    "`": "",
    "GPU package": "GPU module",
    " percent": "%",
    " times": "x",
}
"""The ledger's way to write a figure, and the pages'."""


def _in_one_form(text: str) -> str:
    for theirs, ours in ONE_FORM.items():
        text = text.replace(theirs, ours)
    return text


def from_its_home(row: Row) -> str:
    """The figure as its home gives it today."""
    kind, _, where = row.home.partition(":")
    if kind not in ("claim", "page"):
        return written_as(row.figure, worked_out(row))
    said = _claims().get(where, "") if kind == "claim" else (ROOT / where).read_text("utf-8")
    if _in_one_form(row.figure) not in FIGURE.findall(_in_one_form(said)):
        raise PageFigureError(f"{row.home} does not say {row.figure}")
    return row.figure


def figures_on(page: str) -> list[re.Match[str]]:
    """Every figure on our part of a page, in order, leaving out what a reader never sees."""
    text = (ROOT / page).read_text(encoding="utf-8")
    ours = [m.span() for m in PAGES[page].finditer(text)]
    hidden = [m.span() for m in UNSEEN.finditer(text)]

    def within(match: re.Match[str], spans: list[tuple[int, int]]) -> bool:
        return any(a <= match.start() < b for a, b in spans)

    return [m for m in FIGURE.finditer(text) if within(m, ours) and not within(m, hidden)]


def read_table() -> list[Row]:
    """The table of homes."""
    with TABLE.open(encoding="utf-8", newline="") as file:
        return [Row(*line) for line in csv.reader(file, delimiter="\t")][1:]


def write_table(rows: list[Row]) -> None:
    """Write the table of homes."""
    with TABLE.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter="\t", lineterminator="\n")
        writer.writerows([Row._fields, *rows])


def main() -> int:
    """Write every figure on every page again from its home, and print what changed."""
    rows: list[Row] = []
    pages: dict[str, str] = {}
    table = read_table()
    for page in PAGES:
        old = [row for row in table if row.page == page]
        found = figures_on(page)
        if [m[0] for m in found] != [row.figure for row in old]:
            raise PageFigureError(f"{page}: its figures are not the ones in {TABLE.name}")
        text = (ROOT / page).read_text(encoding="utf-8")
        new = [row._replace(figure=from_its_home(row)) for row in old]
        for match, was, now in reversed(list(zip(found, old, new, strict=True))):
            if was != now:
                sys.stdout.write(f"{page}: {was.figure} -> {now.figure} | {now.home}\n")
                text = text[: match.start()] + now.figure + text[match.end() :]
        pages[page] = text
        rows += new
    for page, text in pages.items():
        (ROOT / page).write_text(text, encoding="utf-8")
    write_table(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
