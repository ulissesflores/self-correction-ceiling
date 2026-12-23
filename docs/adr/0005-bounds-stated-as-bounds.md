<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 5. Bounds stated as bounds, and the correction as a footer

- Status: accepted
- Date: 2026-12-23

## Context

The chart note called the gap between compiling and rated 4+ "the silent error"; it is the lower bound on it. The README
said that the verifier prints the root of `v0.1.0`, while it prints that of `v0.1.2`, and the recordings showed the old
root. It said that silencing keeps accuracy below the ceiling without the condition that some flagged error exists, and
it placed the queries of `U` inside the compiling ones, although the model has no compilation variable. The erratum gave
an assumption too weak for its bound: keeping correct queries correct does not keep every 4+ rating.

## Decision

1. The opening gives two differences between published configurations (19 and 0 points), not effects of the fixer, and the
   48-53% range of B.3. The other ranges, the change in the silent
   error and the correlations are in Results.
2. Each statement about `U`, about silencing and about the silenced share carries its condition.
3. The correction leaves the integrity section and becomes a short note at the end, in the five languages.
4. The documentation says that tests check selected numbers. The picture generator refuses a caption of more than three
   lines, and a test redraws every brand SVG and compares the bytes.

## Consequences

No sealed file changes, so the root of `v0.1.2` is the same. The recordings are redone with that root.
