"""The Electron study's numbers re-run from their scripts.

What it checks: every measurement script of the Electron study re-runs on its committed inputs to
its committed output byte for byte, and no committed output is left without its script (the
research's in ``research/rocket_lab/electron/scale/measurements/`` and the tables' in
``electron/measurements/``); the table lines of the tables page, ``electron/tables.md``, are
exactly the rows the tables script prints, in its order; and every launch-rate row of the
conclusion's tables and of the README's Electron section is one of those rows.

Why: the charter's Objective 2 traces every published number to its source. The Electron study's
numbers come from these scripts, not from promoted JSON, so this is the check that the tables a
reader opens are the scripts' output, that the scripts' output still follows from their committed
inputs, and that no number was typed by hand or left stale after an edit.

How: the scripts and their CSV inputs are copied into a temporary directory in the repository's
layout (the tier arithmetic reads the research's launch record across the two folders), never their
outputs; each script runs there under the running interpreter in isolated mode with no bytecode
written, the tables script
last since it reads the tier arithmetic's output; each output it writes is compared with the
committed one.

Data: real, the study's own: the scripts, their two CSV inputs (Rocket Lab's reported launch
economics, transcribed from its filings by the study) and their committed outputs.
"""

from __future__ import annotations

import difflib
import re
import shutil
import subprocess
import sys
from pathlib import Path

_MEASUREMENT_FOLDERS = (
    "research/rocket_lab/electron/scale/measurements",
    "electron/measurements",
)
"""The study's two measurement folders, repository-relative: the research's, then the tables'."""

_INPUT_PATTERNS = ("*.py", "*.csv")
"""What is copied to re-run: the scripts and their CSV inputs, never the outputs they write."""

_OUTPUT_PATTERN = "*.txt"
"""The outputs the scripts write, each beside its script under the script's name."""

_TABLES_SCRIPT = "tables_12_08.py"
"""The tables script, run last: it reads the tier arithmetic's output beside it."""

_TABLES_OUTPUT = "electron/measurements/tables_12_08.txt"
"""The tables script's committed output, whose table rows the tables page prints."""

_TABLES_PAGE = "electron/tables.md"
"""The tables page a reader opens."""

_PUBLIC_PAGES: tuple[tuple[str, str | None], ...] = (
    ("electron/conclusion.md", None),
    ("README.md", "## Electron At Scale"),
)
"""The pages a reader meets first, with each one's Electron heading (None: the whole page)."""

_RATE_ROW = re.compile(r"^\| (?:24 \(today\)|100|200|400) \|")
"""A table row for one of the study's launch rates, the rows the tables script prints."""

_SCRIPT_TIMEOUT_S = 120
"""A ceiling far above any script's run (each takes about a second), so a hang fails the test."""


def _copy_inputs(repo_dir: Path, work_dir: Path) -> list[Path]:
    """Copy each folder's scripts and CSV inputs into ``work_dir``; return the scripts to run."""
    scripts: list[Path] = []
    for folder in _MEASUREMENT_FOLDERS:
        source = repo_dir / folder
        target = work_dir / folder
        target.mkdir(parents=True)
        for pattern in _INPUT_PATTERNS:
            for path in sorted(source.glob(pattern)):
                shutil.copy2(path, target / path.name)
        found = sorted(
            target.glob("*.py"), key=lambda path: (path.name == _TABLES_SCRIPT, path.name)
        )
        assert found, f"no measurement script found under {folder}"
        scripts.extend(found)
    return scripts


def _outputs_without_a_script(repo_dir: Path) -> list[str]:
    """Return each committed output, in either measurement folder, that has no script beside it."""
    return [
        f"{folder}/{output.name} has no script {output.with_suffix('.py').name}"
        for folder in _MEASUREMENT_FOLDERS
        for output in sorted((repo_dir / folder).glob(_OUTPUT_PATTERN))
        if not output.with_suffix(".py").is_file()
    ]


def _table_lines(text: str) -> list[str]:
    """Return the table lines of ``text`` (each line that opens with ``|``), in order."""
    return [line for line in text.splitlines() if line.startswith("|")]


def test_every_electron_measurement_reruns_to_its_committed_output(
    repo_dir: Path, tmp_path: Path
) -> None:
    """Objective: each Electron measurement, re-run on its committed inputs, writes exactly its
    committed output, so the study's numbers follow from its scripts and inputs as committed.

    Sample: the scripts and CSV inputs of both measurement folders, copied into a temporary
    directory in the repository's layout, outputs left behind.

    Expected outcome: every script has a committed ``<name>.txt``, exits 0, and writes that file
    with the committed bytes, and every committed output has its script, so no number stays
    behind after its script is gone; on failure the message names each script that drifted or
    failed and each output left without its script.
    """
    scripts = _copy_inputs(repo_dir, tmp_path)
    problems = _outputs_without_a_script(repo_dir)
    for script in scripts:
        relative = script.relative_to(tmp_path)
        committed = repo_dir / relative.with_suffix(".txt")
        assert committed.is_file(), f"{relative} has no committed output {committed.name}"
        done = subprocess.run(  # noqa: S603 (the running interpreter on the study's committed scripts)
            [sys.executable, "-I", "-B", script.name],
            cwd=script.parent,
            capture_output=True,
            text=True,
            timeout=_SCRIPT_TIMEOUT_S,
            check=False,
        )
        written = script.with_suffix(".txt")
        if done.returncode != 0:
            problems.append(f"{relative} exited {done.returncode}: {done.stderr.strip()}")
        elif not written.is_file():
            problems.append(f"{relative} wrote no {written.name}")
        elif written.read_bytes() != committed.read_bytes():
            problems.append(f"{relative} drifted from its committed {committed.name}")
    assert not problems, "\n".join(problems)


def test_the_electron_tables_page_prints_the_tables_scripts_rows(repo_dir: Path) -> None:
    """Objective: the tables page shows the tables script's rows as the script prints them, so no
    cell a reader sees was typed apart from the script.

    Sample: the committed tables output and ``electron/tables.md``.

    Expected outcome: the output holds table rows, and the page's table lines (each line that
    opens with ``|``) are exactly the output's, in its order: none missing, none typed in by hand,
    none moved; on failure the message shows the difference.
    """
    rows = _table_lines((repo_dir / _TABLES_OUTPUT).read_text(encoding="utf-8"))
    assert rows, f"{_TABLES_OUTPUT} holds no table row"
    page = _table_lines((repo_dir / _TABLES_PAGE).read_text(encoding="utf-8"))
    difference = "\n".join(
        difflib.unified_diff(rows, page, _TABLES_OUTPUT, _TABLES_PAGE, lineterm="")
    )
    assert page == rows, f"{_TABLES_PAGE}'s table lines differ from its script's:\n{difference}"


def _section(text: str, heading: str) -> str:
    """The text from ``heading`` up to the next second-level heading."""
    start = text.index(heading)
    end = text.find("\n## ", start + len(heading))
    return text[start:] if end == -1 else text[start:end]


def test_the_public_pages_launch_rate_rows_are_the_tables_scripts_rows(repo_dir: Path) -> None:
    """Objective: the tables a reader meets first, in the conclusion and in the README's Electron
    section, are the tables script's rows too, so no launch rate's cell there was typed apart from
    the script.

    Sample: the committed tables output, ``electron/conclusion.md`` and the README's section
    "Electron At Scale".

    Expected outcome: each page shows launch-rate rows (a table line that opens with 24 (today),
    100, 200 or 400), and each is a table row of the output; on failure the message names every
    row that is not, with its page.
    """
    rows = set(_table_lines((repo_dir / _TABLES_OUTPUT).read_text(encoding="utf-8")))
    strays: list[str] = []
    for relative, heading in _PUBLIC_PAGES:
        text = (repo_dir / relative).read_text(encoding="utf-8")
        part = text if heading is None else _section(text, heading)
        page_rows = [line for line in part.splitlines() if _RATE_ROW.match(line)]
        assert page_rows, f"{relative} shows no launch-rate row"
        strays.extend(f"{relative}: {row}" for row in page_rows if row not in rows)
    assert not strays, "rows the tables script does not print:\n" + "\n".join(strays)
