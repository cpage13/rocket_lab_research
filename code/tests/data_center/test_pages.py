"""The public pages say only what the model says: every dollar, ratio and percent has its home.

Fixed inputs: the promoted files, the source index, the pages and ``data_center/page_figures.tsv``.
"""

from __future__ import annotations

import pytest

from data_center import page_figures
from data_center.page_figures import (
    PAGES,
    PageFigureError,
    Row,
    figures_on,
    from_its_home,
    read_table,
)


@pytest.mark.parametrize("page", PAGES)
def test_every_figure_on_a_page_is_what_its_home_says(page: str) -> None:
    """A figure added, moved or typed over fails here, and so does one a promotion left behind."""
    rows = [row for row in read_table() if row.page == page]
    assert [m[0] for m in figures_on(page)] == [row.figure for row in rows]
    assert [row.figure for row in rows] == [from_its_home(row) for row in rows]


def test_a_look_alike_is_told_apart() -> None:
    """A right number for something else is written over, not cleared: a launch at 1.7, not 1.5."""
    at_high = Row("p", "33.3%", "node2036.margin_per_node_pct_high")
    assert from_its_home(at_high) == "41.2%"


@pytest.mark.parametrize(
    ("home", "said"),
    [
        ("fleet2036.nothing", "no number at base:"),
        ("nobody:fleet2036.living_fleet", "no published file is called 'nobody'"),
        ("claim:ELE-064", "does not say"),
        ("claim:NO-SUCH-ROW", "does not say"),
        ("__import__('os')", "a home is sums over addresses"),
        ("node2036.margin_per_node_pct_central", "is not told in percent"),
    ],
)
def test_a_home_that_does_not_hold_the_figure_stops_the_run(home: str, said: str) -> None:
    with pytest.raises(PageFigureError, match=said):
        from_its_home(Row("p", "$5.57B", home))


@pytest.mark.parametrize(
    ("figure", "home", "said"),
    [
        ("3.8%", "claim:RLDC-AI1-EQUIVALENT", "does not say 3.8%"),
        ("65.2%", "node2036.cost_breakdown.node_total", "is not told in MUSD"),
    ],
)
def test_a_figure_is_whole_and_in_its_own_unit(figure: str, home: str, said: str) -> None:
    """3.8% is not said by a row that says 33.8%, and a cost is not a percent."""
    with pytest.raises(PageFigureError, match=said):
        from_its_home(Row("p", figure, home))


def test_every_form_is_written_as_the_page_shows_it() -> None:
    for figure, value, written in (
        ("$9.99B", 5306.947, "$5.31B"),
        ("$9,999M", 5306.947, "$5,307M"),
        ("$99K", 0.549315, "$549K"),
        ("9 percent", 33.333, "33 percent"),
        ("9.99x", 1.00558, "1.01x"),
        ("-9.9%", -1.38, "-1.4%"),
    ):
        assert page_figures.written_as(figure, value) == written
