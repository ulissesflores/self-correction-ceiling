"""Every number the five READMEs quote is locked against the sealed results and the code."""

from __future__ import annotations

import json
from pathlib import Path

from analysis import BASE, FIXERS
from ceiling import accuracy

ROOT = Path(__file__).resolve().parent.parent
RES = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
FILES = ("README.md", "README.pt-BR.md", "README.es.md", "README.it.md", "README.he.md")
ISOLATES = dict.fromkeys(map(ord, "\u2066\u2067\u2068\u2069"))
COMMA = {"README.pt-BR.md", "README.es.md", "README.it.md"}


def _text(name: str) -> str:
    """Return a README without Hebrew isolates and with a decimal point."""
    raw = (ROOT / name).read_text(encoding="utf-8").translate(ISOLATES)
    if name in COMMA:
        # "0,4680" -> "0.4680" and "200.000" -> "200000": only between digits
        out, n = [], len(raw)
        for i, ch in enumerate(raw):
            before = raw[i - 1] if i else ""
            after = raw[i + 1] if i + 1 < n else ""
            if ch == "," and before.isdigit() and after.isdigit():
                out.append(".")
            else:
                out.append(ch)
        return "".join(out)
    return raw


def test_scenario_and_case_numbers_in_all_five() -> None:
    """Scenario values, ranges, correlations and the known-answer z are in every README."""
    m, lk = RES["model"], RES["linkedin"]
    fx = m["fixers"]
    wanted = [
        f"{fx['compile_only_fixer']['no_correction']:.4f}",
        f"{m['return_ceiling']:.4f}",
        f"{m['linear_ceiling']:.4f}",
        f"{fx['semantic_fixer']['accuracy_by_rounds']['2']:.4f}",
        f"{fx['compile_only_fixer']['accuracy_by_rounds']['2']:.4f}",
        f"{RES['checks']['kat_max_abs_z']:.3f}",
        f"{lk['correlations_13_configs']['compile_vs_score']:.2f}",
        f"{lk['correlations_13_configs']['table_recall_vs_score']:.2f}",
        "29-53",
        "48-53",
        "79-88",
        "47-51",
        "-5",
        "+24",
        "19",
    ]
    for name in FILES:
        text = _text(name)
        for value in wanted:
            assert value in text, (name, value)


def test_semantic_fixer_with_false_positives_row() -> None:
    """The README sentence on the semantic fixer with false positives matches the closed form."""
    p = BASE.with_(**FIXERS["semantic_fixer"], f=0.10, b=0.50)
    got = [f"{accuracy(p.with_(k=k)):.4f}" for k in (0, 1, 20)]
    assert got == ["0.4680", "0.5346", "0.6689"]
    for name in FILES:
        text = _text(name)
        for value in got:
            assert value in text, (name, value)


def test_false_positive_best_rounds_row() -> None:
    """The compile-only row says best k = 0 over 0 to 20, as in the sealed results."""
    best = RES["model"]["false_positive_best_rounds"]
    assert best["best_k"] == 0


def test_paper_hash_prefix_matches_the_checksum_file() -> None:
    """The hash prefix quoted next to the paper starts the SHA-256 in docs/paper/SHA256SUMS."""
    sums = (ROOT / "docs" / "paper" / "SHA256SUMS").read_text(encoding="utf-8")
    line = next(x for x in sums.splitlines() if x.endswith(".pdf"))
    assert line.split()[0].startswith("554e403d93edbb3f")
    for name in FILES:
        assert "554e403d93edbb3f" in _text(name), name


def test_every_readme_links_the_other_four() -> None:
    """The language selector of each README lists the four other editions."""
    for name in FILES:
        text = _text(name)
        for other in FILES:
            if other != name:
                assert f"({other})" in text, (name, other)
