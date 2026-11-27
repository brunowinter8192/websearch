# dev/pdf_simple_flow/

## Role

Regression of the page join in `src/pdf/assemble.py` on real worker output. Run it before and after every change to the join rules and justify every changed join against the page image. Not a test: the judgements are written by hand.

## Public Interface

No `__init__.py`. Entry: `venv/bin/python dev/pdf_simple_flow/join_regression.py <old code root> <new code root>`; an old code root is made with `git archive integration src config | tar -x -C <dir>`.

## Flow

Worker-written page files of eight batches in `batches/` in → the join of each code root in its own process → `md/join_regression.md` with every join, removed, added and unchanged, and the judgement for it from `join_regression_judgements.json`.

## Modules

### join_regression.py (117 LOC)

**Purpose:** Runs the page join of two code roots over the stored batches and writes the comparison report with the judgements.
**Reads:** `batches/<name>/manifest.json` and `pages/p<N>_fixed.md`, `join_regression_judgements.json`, `src/pdf/assemble.py` and `src/pdf/coverage.py` of each code root.
**Writes:** `md/join_regression.md`.
**Called by:** by hand.
**Calls out:** none.

---

## State

`batches/` holds text copies (manifest, outlined and fixed page files) of the batches Alves 2023, Breque 2021, COP 5.0 2024, Industry 5.0 factsheets 2024, Henning Aufsichtsrat IV 2026 and the three RSPO P&C 4.2 parts, taken from `/tmp` on 2026-11-27. They never change; the judgements file is edited by hand.
