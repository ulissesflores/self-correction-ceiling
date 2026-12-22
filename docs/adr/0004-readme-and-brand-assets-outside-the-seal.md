<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. README, its pictures and the theory notes stay outside the seal

- Status: accepted
- Date: 2026-12-22

## Context

The README was English only, had no banner, no finding cards and no recording, and several of its sentences claimed
more than the model supports. An independent offline review (a model from another family, open instructions, run on a
copy without network) checked the README, the theory notes and the sealed code against the published table, and found:

- the bound `A <= 1 - U` needs only the rule that an unflagged answer is accepted for good; the statement that accuracy
  *approaches* `1 - U` also needs a positive repair probability for every populated class of flagged error and no
  corruption (with `R = G = 1`, `f = 0.1`, `b = 0.5` the bound is 1 and accuracy tends to 0.947368);
- the limit `c/(c+e)` is the one of the generation errors; retrieval errors have `rc/(rc+e)`;
- with false positives the best number of rounds can be 0, finite, or non-existent (`R = 1`, `G = 0.5`, `d_g = 1`,
  `c = 0.1`, `f = 0.1`, `b = 0.5`: accuracy rises with every round); the README row "best number of rounds = 0" belongs
  to the compile-only fixer;
- the figure "at most 1/19 of the moved queries became correct" is a bound on rating transitions that holds on the
  printed integers; allowing half a point of rounding it is 1/18, and a 4+ rating is an imperfect proxy for a correct query;
- "up to 7 points" for neighbouring configurations is contradicted by the table (A.2 -> A.3 +13, A.3 -> A.4 +25);
- the benchmark size 133 is the number of the separate expert review; the ablation says "more than 130 questions";
- the README listed 19 tests; the number is not maintained by anything.

## Decision

1. The README (five languages), `assets/brand/`, `assets/demo/`, `docs/THEORY.md`, `REPRODUCIBILITY.md`, `NOTICE`
   and the three metadata files are not part of the computational seal. `configs/stages.json` names the files of the
   chain; none of these is among them, so the seal is unchanged (`python make_provenance.py --verify` prints the same root
   before and after this change).
2. Their numbers are locked by tests instead: `assets/brand/test_brand_numbers.py` recomputes every picture number from
   `data/linkedin_ablation.json`; `tests/test_readme_numbers.py` checks that all five READMEs carry the scenario values,
   the identified ranges, the correlations, the known-answer statistic and the hash prefix of the paper.
3. The pictures are drawn by `assets/brand/make_brand.py` in five languages and both themes from the data files; no
   number is typed by hand. The sealed figures in `output/figures/` exist in English and Portuguese only and are not
   regenerated; the other three READMEs embed the English ones and say so.
4. The wording that the review showed to be too broad is narrowed in the README, `docs/THEORY.md` and the abstracts of
   `CITATION.cff`, `codemeta.json` and `.zenodo.json`. `docs/THEORY.md` and `REPRODUCIBILITY.md` state the conditions
   (acceptance rule, positive repair, no corruption), the endpoint conventions, the notation of `S`, and how the chain
   can and cannot be replaced.
5. (Fixed 2026-12-22 in run `v0.1.2`, see ERRATA.md: the 94.74% bound, the precision of `fix_probability` and `survival`, the division by zero in `sensitivities`, the rewriting of an existing run id.) Defects in sealed files are not edited. They need a new release with a new run id and an independently anchored root:
   the 94.74% share and its test (`output/results.json`, `tests/test_paper_numbers.py`, derived from `(d_score + 1) / d_compile`
   with the numerator allowing rounding and the denominator exact); the finite-optimum search in `code/analysis.py`; loss of
   precision of `fix_probability` and `survival` for tiny rates and huge `k`, and a division by zero in `sensitivities`
   when `c = 0, e = 1` (`code/ceiling.py`); the builder rewriting the record of an existing run id; the lock file and
   requirements not being sealed; promotion of outputs before the tests pass in `run_all.py --publish`; the paper
   abstract wording on caching and bootstrap that this README does not repeat.

## Alternatives considered

- Re-sealing with the corrections: rejected, the paper prints the root of `v0.1.0`, so a new root would contradict the
  submitted paper; a corrected computation belongs to a new version.
- Editing the sealed files quietly: rejected, it would break the proof the seal exists to give.
- Leaving the broad wording and adding caveats elsewhere: rejected, the first paragraph is what a reader keeps.

## Consequences

- A reader gets the statements with their conditions on the first screen; the numbers cannot drift from the data.
- The known defects of the sealed computation are listed here instead of being hidden; the next release must fix them.
- The English figures appear in the Spanish, Italian and Hebrew READMEs until a sealed figure set in those languages exists.
