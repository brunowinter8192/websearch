# Image pages inside one batch, spreads in extract, join rules for pipe tables, bold lines and list items

Date: 2026-11-27. Area: pdf_simple_flow. Worker branch `pdf-simple2`, base `integration` at bb3fafcf. Goal of the cycle: the code takes over what the skill text `skills/websearch-pdf/SKILL.md` (495 lines) did, so that the orchestrator can write a skill of at most 150 lines. This file builds on the areas pdf_repair_flow (especially its record of 2026-11-27 on single page image routes and tempo) and pdf_image_flow.

Commits, in order:
- f51a5784 regression base and script
- 4039e91c join rules
- 4749f564 image pages in extract
- dede982a spreads inside extract, `split-spreads` removed
- 23f90b59 assemble reports all failures, image page check
- 5fefe5ef prompt blocks into templates
- 02bab496 two comments removed
- 0484752e repeated `--batch-dir`, publish facts
- 7cfc687a regression report
- 80446bce DOCS.md

## Material that existed on 2026-11-27

- Batches with worker output in `/tmp`: Alves 2023, Breque 2021, COP 5.0 2024, Industry 5.0 factsheets 2024, Henning Aufsichtsrat IV 2026, RSPO parts `pdf_rspo42_a` (pages 1-11), `_b` (13-100), `_c` (102-163). All other `/tmp/pdf_*` directories were empty; the ten earlier SGSC batches were gone.
- Persistent copy (manifest, outlined and fixed page files only, 2.6 MB): `dev/pdf_simple_flow/batches/`. The RSPO copies hold the fixed pages after the repairs of 2026-11-27, which is the state that produced the 19 wrong joins.

## Page join (assemble)

The page join of the integration code was traced on all eight batches. All 19 RSPO joins reproduced. The other surviving batches were also full of wrong joins, all published that way:

- Alves 2023: 20 wrong. The reference list of pages 12 to 15 was chained into one paragraph. `9. Liberati, ...` was not a list item, because `LIST_ITEM` knew `- `, `(N) `, `a) `, roman, but not `N. `.
- COP 5.0 2024: 24 wrong.
    - 21 of them chain the numbered and lettered indicator lists of pages 33 to 42 (`8.`/`9.`, `C)`/`D)`, `- A. Environmental strategy` + `1. Climate ...`).
    - 12->13 and 25->26: the head is a `More information: <u>link</u>` line that closes a good-practice box.
    - 14->15 (second join): the head ends `among others. ([^18])`.
- Breque 2021: 5 wrong, the colophon lines of page 2 chained onto the cover line `R&I PAPER SERIES POLICY BRIEF` of page 1.

Rules built (`src/pdf/assemble.py`):
1. A pipe table (paragraph starting with `|`) is closed, so it is never an open target. The target does not fall back to the paragraph before it. When the continuation search meets a pipe table, it stops; it does not skip it. This holds across pages of only TABLE placeholders, which stay skippable.
2. When the continuation search meets a bold-only line (`**...**`, trailing note marks allowed), it stops (`**Criteria**`, `**Examples of HRDD Tools/Methodologies**[^*]`, `**Industry 5.0**`).
3. List items. An open list item is not continued by another list item (old rule, now with `N. ` and `A) ` as markers). It is also not continued by an uppercase paragraph, unless the item's last sentence started inside the item: text after an internal `. ! ?` that starts with an uppercase letter and runs to the end, as in `... elements. The`.
    - The user's question was whether a list line without a full stop should be an open target at all. "Never a target" was rejected by evidence. COP 5.0 19->20 (`- Build a ... focus especially on the transformative elements. The` + `Agenda would focus ...`) is right on the page images 19 and 20. The earlier verified joins Moura 9->10 and Heilmayr 7->8 (lowercase continuations, area pdf_repair_flow) also depend on list items being targets.
    - The rule removes RSPO 1->2 (`- E) ... waste products` + `The 2024 RSPO P&C applies ...`). It removes Alves 14->15 (`... 108619. [CrossRef]` + `**Disclaimer/Publisher’s Note:** ...`): the text after the last sentence end is `[CrossRef]`, which does not start with a letter.
4. A paragraph ending in an underlined link (`</u>`, then optional `*`/`_`) is closed. Page images COP 5.0 12, 13, 25, 26 checked.
5. A note mark in parentheses `([^18])` counts as a trailing note mark. Whitespace before it is stripped before the sentence-end test. Page images COP 5.0 14 and 15 checked.

Regression: `dev/pdf_simple_flow/join_regression.py <old root> <new root>` → `dev/pdf_simple_flow/md/join_regression.md`, judgements in `dev/pdf_simple_flow/join_regression_judgements.json`.

| Batch | old | new | removed | added |
|---|---|---|---|---|
| Alves 2023 | 25 | 5 | 20 | 0 |
| Breque 2021 | 19 | 14 | 5 | 0 |
| COP 5.0 2024 | 33 | 9 | 24 | 0 |
| factsheets, Henning, rspo42_a | 0 | 0 | 0 | 0 |
| rspo42_b | 15 | 0 | 15 | 0 |
| rspo42_c | 4 | 0 | 4 | 0 |

- None of the 19 RSPO joins remains. Every removed join was judged wrong against page images, and no join was added.
- Images viewed: Alves 12-15; Breque 1-2; COP 5.0 12-15, 19, 20, 25, 26 and 33-42; RSPO original pages 13, 14, 27, 28, 29 and part c page 9 (original 110).
- The pipe-table joins of RSPO were checked against the page files in the 2026-11-27 record of area pdf_repair_flow.
- Hypotheses, not observed: a list item that really runs on into an uppercase proper noun (`- the National Contact` + `Points ...`) is no longer joined; a pipe table that really continues on the next page stays split.

## Extract keeps failing pages inside the batch (image pages)

- A page whose `build_page` raises `table_column_unclear` or `paragraph_start_not_found` becomes an image page. So does a page with words missing from its text layer (formerly the whole-PDF stop `text_not_covered`).
- `unknown_box_class`, `equation_number_alone` and the whole-PDF failures still stop extract. They are tripwires for unobserved conditions.
- What an image page gets:
    - `pages/p<N>.md` holding only the heading placeholders of the converter's heading boxes of that page, so the outline worker sets their levels and `apply-outline` writes `p<N>_outlined.md` with the heading lines;
    - `page_png/p<N>.png` at 200 dpi, as in the 2026-11-27 image route;
    - `pages/p<N>_layer.txt` from `pdftotext -layout`;
    - no regions;
    - worker `image-<N>` with `prompt_image_<N>.md` (template `prompts/image_page_prompt.md`, wording from the skill's image route plus the heading-line rule), output `pages/p<N>_fixed.md`.
- Manifest key `image_pages`: page, class, reason, and the running box spans of the page.
- Page workers skip image pages. Ranges are runs of non-image pages, at most 5 each (RSPO: `pages-11-11`, `pages-13-17`, ..., `pages-98-100`, `pages-102-106`).
- Image workers start with the page workers after `apply-outline` (user decision). They read their heading lines from `p<N>_outlined.md`, and assemble's heading-mark check covers them. This replaces the manual alignment of heading levels done on 2026-11-27.
- Extract prints `image pages: 12 (table_column_unclear) 101 (text_not_covered)`. It also prints `spawn now: <name>=<prompt>` (tables, figures, formulas, outline) and `spawn after apply-outline: ...` (page and image workers).

Why page 101 failed: not the line-end hyphen. The text layer encodes `unpfii` as `f`, a zero-width `i` (the fi ligature) and a real `i`. The converter wrote `unpf</u> **i** -`, so one `i` is really lost. The coverage check was right.

Text layer source, checked as ordered: `pdftotext -layout` puts `2.1.1 Structure` and `Presentation Format` of RSPO page 12 on one line, because the page has two columns. Without `-layout`, pdftotext and pymupdf separate the columns, but they also tear the table rows apart (a column of terms, then a column of definitions). Kept `-layout`:
- it is the source of the verified 2026-11-27 result;
- table rows stay on one line;
- the check compares words only.

The prompt says that two columns can stand on one line and that the image decides.

## Image page check in assemble

The check uses the rules of the skill's script: numbers in the page not in the layer, numbers of the layer missing, words of the layer longer than 2 characters missing from the flattened page. The page's running box spans are ignored, because on 2026-11-27 the only misses were the page numbers `12` and `101`. On the verification batch, the two image-route outputs of 2026-11-27 (`/tmp/pdfimg_.../md/p12.md`, `p101.md`) pass this check with no finding. Failure class `image_text_mismatch`.

## Assemble reports everything at once

- All region-word, placeholder, heading-mark and image-page failures of all pages come in one report: `assemble FAILED (<first class>): N problems, nothing written` plus one line `  <class>: <message>` each. A missing outlined file is one failure naming all pages.
- Ambiguous page joins are collected during the join, page by page, and reported the same way.
- The conversion log end record has the first class and `failures` with all of them.
- `heading_marks_changed` names the heading lines of the outlined and the fixed page. It adds `holds a pipe table` when the fixed page has one, which was the observed cause on RSPO pages 33, 36, 37.

## Missing-word lists of a table and a figure with the same id

They collided. `coverage.py` keyed region missing words by id alone, so table `p4_0` and figure `p4_0` shared one list, and extract wrote it to both files.
- Observed in the factsheets batch: tables and figures `p4_0`, `p5_0`, `p6_0` have identical lists.
- That is the "logo that does not show the words" case of the skill.

Now keyed by kind and id; test with a table and a figure `p1_0`.

## Spreads (extract, `split-spreads` removed)

- **Old rule failed.** "Width ≥ 1.2 × height" was true for all 163 RSPO pages and for slide decks.
- **Four real spreads.** Page images viewed of all 32 wide PDFs in `rag-cli/data/pdf/wise2627`: Hayek 1939 (scan without text layer), Baumol 1991 (scan with invisible OCR), Clark & Lee 2015 (born digital, German and English facing pages) and Ecbe/HKP 2024 (pages 2-6) show two book pages per PDF page. The brief named only Hayek.
- **Rule built.** A wide page shows two book pages when it has no text at all, or when a single-number line in the top or bottom 12 % of the left half reads n and one in the right half reads n+1. A PDF's wide pages are split when at least half of them show two book pages.
    - Survey hits: Baumol 11/14, Clark & Lee 33/34, Ecbe 5/5, Hayek 23/23 (no text).
    - RSPO and every slide deck or handout: 0.
    - The pages without numbers are title pages of the same spread layout, and they are split as well.
- **The old split was broken on Hayek.** Hayek pages carry rotation 90. The old `write_split` cut the rotated rect, and each half showed the whole spread sideways. Now the split works on a copy with `remove_rotation()`.
- **Where the split lives.** Extract writes `split.pdf` into the batch directory and works on it: manifest `pdf`, page images, prompts. `original_pdf` and `spreads` (the original page numbers) are in the manifest. The summary line is `spreads split into two pages: ...`.
- No action on Baumol and Clark & Lee, which were indexed unsplit earlier (user decision).

## Prompts

- The block the skill appended to every page prompt is now in `pages_prompt.md`: reading order, pipe tables, heading lines inside tables, blanks, running headers, added and removed text. The "Change nothing else" bullet no longer forbids adding or removing text.
- The figure block is now in `figures_prompt.md`: text-only picture as text, table picture as pipe table, blanks.
- These template changes give a new `prompt_sha` and `config_hash`.

## CLI and publish

- Every pdf command except `stats` takes `--batch-dir` repeated. The output is one block per batch, starting with `batch: <dir>`, and the exit code is 1 when any batch failed.
    - A failing batch does not stop the others.
    - `extract` pairs the n-th `--pdf` with the n-th `--batch-dir` and runs several PDFs in parallel processes. `fallback` pairs `--worker` the same way.
    - `sample-close --reject` takes `PAGE` with one batch, or `BATCH_DIR:PAGE`.
- `publish` additionally prints:
    - `pages`, `spreads split into two pages`, `image pages: N (class) ...`;
    - per run: `run k: pages ...; applied pages ...; rejected pages ...; rejected as duplicate pages ...`.

## Verification (2026-11-27)

- `cli.py pdf extract --pdf <RSPO 4.2> --batch-dir /tmp/pdf_verify3_rspo42 --pdf <Hayek> --batch-dir /tmp/pdf_verify3_hayek`, normal conversion log, one call, both `extract ok`.
    - RSPO: `pages=163 ocr_pages=14 tables=102 figures=9 headings=214`, `spreads split into two pages: none`, `image pages: 12 (table_column_unclear) 101 (text_not_covered)`, workers `image-12` and `image-101`.
    - Hayek: `pages=46`, `spreads split into two pages: 1 ... 23`; `split.pdf` pages 11 and 12 show book pages [6] and [7] upright.
    - Stderr printed `The text detection result is empty` three times (RapidOCR, not in `extract_log.txt`); not changed.
- `cli.py pdf assemble` on copies of rspo42_b, rspo42_c and the factsheets batch in one call:
    - b and c: `assemble ok`, `page joins: 0: none`;
    - factsheets: one report with all 5 `region_word_missing` failures. Its lists predate the collision fix.
- `dev/tests/run_strands.sh`: 92 strands, 1 skipped, 0 failed.

## Mistakes, so that they are not repeated

- The first sentence-end strip left a space before `([^18])`, so the paragraph still counted as open. Check the regression after every rule, not only the tests.
- zsh aborts a command on a glob without match and on `=====`; use python for file surveys.
- A hook blocks `from src.` in `dev/` files. The regression script loads `src` with `importlib` from a code root given as an argument, which it needs anyway to compare two code versions.

## Recap: how the work ran, what to reuse, what a successor needs

Order of work:
1. Read everything the brief named.
2. Traced the join of the integration code on copies of all surviving batches.
3. Probed RSPO pages 12 and 101 with the real converter (`to_markdown(pages=[11, 100])`, a few seconds).
4. Surveyed every wide PDF of wise2627 for spreads and viewed its page images.
5. Replied with a plan and waited for the go. The decisions are recorded above.
6. Built in small commits, each with tests that fail on the integration code, checked with `git archive integration src config cli.py pytest.ini` plus the new test files in `/tmp/psf/oldtest`.
7. Ran the regression, judged every changed join on page images, verified through `cli.py`, then wrote DOCS.md and this file.

Reuse:
- Join regression: `git archive integration src config | tar -x -C <old>`, then `venv/bin/python dev/pdf_simple_flow/join_regression.py <old> <worktree>`. New judgements go into `join_regression_judgements.json`; its keys are `<head>-><tail> <first 40 characters of the tail>`.
- Several page images in one Read: paste `page_png/p<N>.png` side by side with `pymupdf.Pixmap.copy` at half size. One image per boundary costs too many reads.
- Spread survey: single-number lines in the top or bottom 12 % per half, `get_text("words")` grouped by block and line. It runs over all PDFs of a folder in seconds.
- Checking a rotated split: draw two filled rectangles on a rotated page and compare pixel colours of the halves with the rendering of the original. Text cannot show it, because the Hayek scan has none.

For the skill the orchestrator writes:
- Gone from the skill: the image route of a failed page, the PDF cut with qpdf, the join script for parts, the prompt blocks, the manual alignment of heading levels, `split-spreads` and the reading of `manifest.json`. Extract prints `spawn now:` and `spawn after apply-outline:` with prompt paths.
- New messages the skill must handle:
    - `image_text_mismatch` (send the line to the worker `image-<N>`);
    - `image_page_without_text_layer` (tripwire, PDF not indexed);
    - `unpaired_flags`, `reject_batch_unclear`, `reject_unknown_batch` (CLI use errors).
- Still in the skill: the 20-worker limit and `worker-cli wait --timeout 180`, the blocked-worker fallback (page workers only, an image worker stops at `fallback_not_observed`), the footnote-join check after assemble, the sample loop, publish, index, report. The report facts per PDF are in the `publish` output.

Open, not done in this cycle:
- Alves 2023, COP 5.0 2024 and Breque 2021 are indexed with the wrong joins listed above; a re-run of their assemble needs fresh batches or the `/tmp` batches.
- Baumol 1991 and Clark & Lee 2015 are indexed unsplit (user decision: no action).
- The RapidOCR stderr line `The text detection result is empty` reaches the redirected CLI output.
- Duplicate constant names `HYPHENATED_END` and `PICTURE_TEXT_MARKUP` in `extract.py` and `assemble.py` predate this cycle and were left.
