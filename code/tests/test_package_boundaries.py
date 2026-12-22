"""Architecture guard: the models stay apart, wherever their code sits (ADR 010, ADR 012).

Fixed input: every Python file under ``code/src/``, found and never listed, so a module split into
a subpackage and a new package are held to these rules the day they land. Imports are read from
each file's syntax tree: a prose mention is no import, and an import inside a function counts.
"""

from __future__ import annotations

import ast
from collections.abc import Collection, Iterator, Mapping
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

import pytest

SHARED_PACKAGE = "common"
"""The one package every other may import; it imports none of them."""

NUMPY_HOMES = frozenset({"communications.saturation", "product_case.monte_carlo"})
"""The modules numpy enters through; one split into a package keeps its files beneath the name."""


def _module_name(path: Path, src: Path) -> str:
    return ".".join(path.relative_to(src).with_suffix("").parts).removesuffix(".__init__")


def _imported_names(path: Path, src: Path) -> Iterator[str]:
    """The dotted names a file imports: ``from a.b import c`` is ``a.b.c``, relative or not."""
    package = path.relative_to(src).parent.parts
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            yield from (alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            above = package[: len(package) - node.level + 1] if node.level else ()
            stem = (*above, node.module) if node.module else above
            yield from (".".join((*stem, alias.name)) for alias in node.names)


def _top(name: str) -> str:
    return name.partition(".")[0]


def _modules_run(name: str, importer: str, modules: Collection[str]) -> Iterator[str]:
    """Our modules that importing a name runs: the one it reaches, and each package it enters on the
    way, whose ``__init__`` Python runs first (not those the importer already sits in)."""
    while name and name not in modules:
        name = name.rpartition(".")[0]
    if name:
        yield name
    while name := name.rpartition(".")[0]:
        if name in modules and not f"{importer}.".startswith(f"{name}."):
            yield name


@pytest.fixture(scope="module")
def imports(code_dir: Path) -> Mapping[str, frozenset[str]]:
    """Every module under ``code/src/`` with the names it imports."""
    src = code_dir / "src"
    paths = sorted(src.rglob("*.py"))
    names = [_module_name(path, src) for path in paths]
    twice = [
        str(p.relative_to(src)) for p, n in zip(paths, names, strict=True) if names.count(n) > 1
    ]
    assert twice == [], (
        "a module and a package of one name: Python loads the package, hiding the file"
    )
    return {
        name: frozenset(_imported_names(path, src)) for name, path in zip(names, paths, strict=True)
    }


def test_a_package_imports_the_shared_core_and_itself_alone(
    imports: Mapping[str, frozenset[str]],
) -> None:
    packages = {_top(module) for module in imports}
    assert packages >= {"common", "communications", "data_center", "product_case"}
    crossings = sorted(
        f"{module} imports {name}"
        for module, names in imports.items()
        for name in names
        if _top(name) in packages - {SHARED_PACKAGE, _top(module)}
    )
    assert crossings == []


def test_no_imports_run_in_a_circle(imports: Mapping[str, frozenset[str]]) -> None:
    graph = {
        module: {run for name in names for run in _modules_run(name, module, imports)}
        for module, names in imports.items()
    }
    try:
        TopologicalSorter(graph).prepare()
    except CycleError as circle:
        pytest.fail(" is imported by ".join(circle.args[1]))


def test_numpy_enters_through_its_two_homes_alone(
    imports: Mapping[str, frozenset[str]],
) -> None:
    users = {module for module, names in imports.items() if "numpy" in map(_top, names)}
    entered = {
        next((home for home in NUMPY_HOMES if f"{user}.".startswith(f"{home}.")), user)
        for user in users
    }
    assert entered == NUMPY_HOMES
