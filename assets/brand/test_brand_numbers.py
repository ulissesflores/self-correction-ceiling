# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the frozen files.

Purpose
-------
``make_brand.py`` reads the pictures' numbers from ``data/linkedin_ablation.json`` and
``output/results.json``. This test recomputes them from the table of the public ablation (the
shares of steps B.2 and B.3, the identified ranges of the silent error and the two Pearson
correlations over the 13 configurations) and compares them with ``facts.json`` and with the text
of the generated images.

How to run
----------
``python -m pytest`` from the repository root (``assets/brand`` is in ``testpaths``), or
``python assets/brand/test_brand_numbers.py`` (no pytest needed).

Status
------
Presentation checks; ``tests/`` checks the numbers of the study.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/self-correction-ceiling
"""

import json
import math
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import make_brand  # noqa: E402


def _table() -> dict:
    """Return the frozen table of the public ablation."""
    return json.loads((ROOT / "data" / "linkedin_ablation.json").read_text(encoding="utf-8"))


def _pearson(xs: list[float], ys: list[float]) -> float:
    """Return the Pearson correlation of two equally long lists."""
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True))
    return cov / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))


def test_shares_and_differences_are_the_printed_ones() -> None:
    """B.2 -> B.3: compile 76 -> 95 (+19), rated 4+ 47 -> 47 (0)."""
    f = make_brand.measure()
    assert (f["compile_no"], f["compile_yes"], f["d_compile"]) == (76, 95, 19)
    assert (f["rated_no"], f["rated_yes"], f["d_rated"]) == (47, 47, 0)


def test_silent_error_ranges_follow_from_the_totals() -> None:
    """max(0, C - Q) <= S <= min(C, 100 - Q): 29-53 without the fixer, 48-53 with it."""
    f = make_brand.measure()
    for tag, step in (("no", "B.2"), ("yes", "B.3")):
        cols = _table()["columns"]
        values = _table()["rows"][step]["values"]
        c, q = values[cols.index("compile")], values[cols.index("score_4plus")]
        assert f[f"silent_lo_{tag}"] == max(0, c - q)
        assert f[f"silent_hi_{tag}"] == min(c, 100 - q)
    assert (f["silent_lo_no"], f["silent_hi_no"]) == (29, 53)
    assert (f["silent_lo_yes"], f["silent_hi_yes"]) == (48, 53)


def test_correlations_are_recomputed_from_the_table() -> None:
    """Pearson over 13 configurations: compile vs rated 4+ is 0.27, table recall vs it 0.91."""
    table = _table()
    cols = table["columns"]
    rows = list(table["rows"].values())
    q = [r["values"][cols.index("score_4plus")] for r in rows]
    c = [r["values"][cols.index("compile")] for r in rows]
    t = [r["values"][cols.index("table_recall")] for r in rows]
    f = make_brand.measure()
    assert f["n_configs"] == len(rows) == 13
    assert round(_pearson(c, q), 2) == f["corr_compile"] == 0.27
    assert round(_pearson(t, q), 2) == f["corr_recall"] == 0.91


def test_committed_facts_are_current() -> None:
    """``facts.json`` equals what ``measure()`` returns now."""
    committed = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
    assert committed == make_brand.measure()


def test_images_show_the_numbers() -> None:
    """Every card and chart row, in every language and theme, prints the number it claims."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for card in make_brand.SPEC["cards"]:
                assert card["value"](f, lang) in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for key in ("compile_no", "rated_no", "compile_yes", "rated_yes"):
                assert make_brand.fmt(f[key], lang, 0) in chart


def test_committed_images_match_the_generator() -> None:
    """Every committed SVG is byte-identical to what ``make_brand.py`` draws from the data."""
    f = make_brand.measure()
    make_brand.fill_notes(f)
    with tempfile.TemporaryDirectory() as tmp:
        names = make_brand.write_all(make_brand.SPEC, Path(tmp), f)
        assert sorted(names) == sorted(p.name for p in HERE.glob("*.svg"))
        for name in names:
            assert (HERE / name).read_bytes() == (Path(tmp) / name).read_bytes(), name


if __name__ == "__main__":
    failed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS  {name}")
            except AssertionError as err:
                failed += 1
                print(f"FAIL  {name}: {err!r}")
    raise SystemExit(1 if failed else 0)
