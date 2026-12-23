# Reproducibility

This repository follows a two-seals contract: what is **derived** can be regenerated and is
compared byte for byte; what is **frozen evidence** was read from a public document once and can
only be checked against its own hash, not regenerated.

## The two seals

| Seal | What it covers | How it is checked |
|---|---|---|
| Derivation (reproducible) | `output/results.json` from `data/linkedin_ablation.json` and the code; the Monte Carlo with fixed seeds | `python run_all.py` regenerates into `output/replicated/` and compares `results.json` byte for byte |
| Frozen evidence (not re-runnable) | `data/linkedin_ablation.json`: integers copied from Table 2 and from Sections 3.3.4 and 4 of Chen et al. (2025), arXiv:2507.14372, with the SHA-256 of the PDF that was read | `make_provenance.py --verify` proves the file was not altered; it does not prove that the transcription is right |
| Figures | `output/figures/*` (inside the seal: their hash is part of the root) | regenerated and compared by `run_all.py`, where a byte difference only warns, because rendered images depend on the font rasteriser; the warning does not say whether the cause is rasterisation, a changed label or a changed value |

## Track 1 (light) and Track 2 (complete)

- **Track 1, about one second of computation plus the tests:**

  ```bash
  python -m pip install -r requirements.txt
  python make_provenance.py --verify
  python run_all.py
  ```

- **Track 2, the Python dependency snapshot of the sealed run.** `requirements.lock` is the verbatim freeze of
  the Python packages of the environment that produced `output/` (CPython 3.13.9, macOS arm64); `env.json` is
  the genesis of the chain. It pins package versions only: operating system, architecture, system fonts and native
  rendering libraries are not recreated, so figures may still differ at byte level. `requirements.lock` and
  `requirements.txt` are not among the sealed paths.

Choose a new `RUN_ID` in `make_provenance.py` before publishing: a run id already in `runs/CHAIN.jsonl` cannot be sealed
again. `python run_all.py --publish` then writes the sealed paths and seals; it is the only mode of `run_all.py` that does,
and it seals only if the regeneration and the tests passed. It writes the outputs before the tests run, so a
failed run can leave overwritten outputs on disk; restore them from version control before trying again.
Plain `python make_provenance.py` (without `--verify`) builds a seal directly, bypassing the tests.

## The provenance chain

`configs/stages.json` declares the stages in a fixed order:

```text
environment -> code -> data -> scores -> figures
```

Each stage hashes to 32 bytes (the SHA-256 of one file, or an RFC 6962 Merkle tree over a set of
files); the stages fold into one root with a domain-separated hash link; the root and the head of
the chain are written to `runs/<run id>/manifest.json` (now `v0.1.2`), and `runs/CHAIN.jsonl` links runs. The builder refuses
a run id it already holds, but a consistent rewrite of files, manifest and chain would still verify: the expected root has to
be anchored outside the repository (the Zenodo archive of the release, and the root quoted in the notes of the
release), and a changed output needs a new run id.
`python make_provenance.py --verify` recomputes everything from the files on disk and exits with the
number of problems found.

What the chain **proves**: the internal integrity of every sealed file, the declared order, and the
binding of (environment + code + data) to (scores + figures). What it does **not** prove:
wall-clock time (a release tag or a DOI is the external anchor), bit-identical re-execution on
another platform, or scientific correctness. There is no pre-registration stage: the repository
ships a model, a simulation of it and the arithmetic of a published table.

## What cannot be re-run

- The numbers of the case study. They are transcribed from a document owned by others; the
  repository neither redistributes nor re-measures them.
- Anything about the real system: the model parameters in the scenarios are illustrative.

## Determinism

The Monte Carlo uses fixed seeds (20251109 and 20251110) and `numpy.random.default_rng`.
`results.json` rounds every float, which is meant to keep it stable across platforms; CI is configured to run the
byte comparison on Python 3.11, 3.12 and 3.13. If a future numpy changes the bit-generator stream,
the comparison fails loudly and the fix is a deliberate `--publish` under a new `RUN_ID`, never an edit of a sealed file.

## Continuous integration

`.github/workflows/ci.yml` configures a `verify` job (matrix Python 3.11, 3.12, 3.13) that runs
`make_provenance.py --verify` and `run_all.py`, and a `lint` job that runs `ruff format --check`,
`ruff check` and `interrogate` (100% docstring coverage).
