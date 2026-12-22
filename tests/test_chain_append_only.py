"""The chain of runs is append-only: sealing an already sealed run id must fail, not rewrite it."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import make_provenance as mp  # noqa: E402


def test_an_existing_run_id_is_not_resealed(monkeypatch):
    """``build`` stops before writing anything when the run id is already in the chain."""
    line = mp._chain()[0]
    monkeypatch.setattr(mp, "RUN_ID", line["run_id"])
    before = mp.CHAIN.read_bytes()
    with pytest.raises(SystemExit):
        mp.build()
    assert mp.CHAIN.read_bytes() == before
