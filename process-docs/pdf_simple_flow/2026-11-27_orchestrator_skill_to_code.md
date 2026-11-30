# Orchestrator record: moving the websearch-pdf skill into the code

Date: 2026-11-27. Orchestrator view of the cycle. The worker record of the code changes, the join regression and the spread survey is the other file of this area.

## Goal set by the user

- A skill of at most 150 lines with the plain flow: extract, workers get their parts, sample, done.
- Accuracy stays, speed goes up.
- The code takes over what the skill text did: prompt blocks, scripts printed in the skill, the handling of failed pages.
- The user installs skill files himself; a hook blocks writing them. The new skill was written to `/tmp/websearch-pdf_SKILL_simple.md`, the patch against the skill as of commit bb3fafcf lies in `dev/pdf_simple_flow/patch/2026-11-27_skill_simple_flow.patch`.

## Starting point

- `skills/websearch-pdf/SKILL.md` had 495 lines on 2026-11-27.
- About 230 of them described the image route for whole PDFs and for single failed pages: cutting the PDF with qpdf, one extract per part, a prompt, a text-layer check script and a join script for the parts, all printed in the skill.
- The cause of that growth is recorded in area pdf_repair_flow: extract stopped at the first failing page, so every failing page meant one more cut.

## Course of the cycle

- A first worker made a plan, got a go with decisions, and was killed on the user's request ("nochmal mit anderem worker") before its code was merged. Nothing of its branch was merged.
- A second worker got the same brief, with one fact corrected: the ten earlier test batches in `/tmp/wfix/copies` were empty, `/tmp` had been purged. Five other batches with worker outputs plus the three RSPO parts were named instead.
- Both workers independently found the same core facts: the pipe-table and bold-line joins on RSPO, a real converter loss on RSPO page 101 (not a hyphenation false positive), four real spread PDFs in wise2627 (Hayek, Baumol 1991, Clark & Lee 2015, Ecbe/HKP 2024), and about 50 more wrong joins in Alves 2023, COP 5.0 2024 and Breque 2021.
- The two workers disagreed on the list rule. Worker 1 showed that "an open list item is continued only by a lowercase paragraph" breaks COP50 19->20 (`... elements. The` + `Agenda would focus ...`). Worker 2 was told to check that case on the page images; its final rule keeps 19->20 joined (an uppercase continuation is allowed when the last sentence of the item started inside the item).

## Decisions by the orchestrator

| Question | Decision | Reason |
|---|---|---|
| Which page failures go on the image route | Only observed classes: `table_column_unclear`, `text_not_covered`, `paragraph_start_not_found` | Unobserved conditions stay tripwires (YAGNI); extract still aborts on them |
| Whole-PDF image route | Dropped | Failing pages go on the image route one by one inside the batch; the logo case behind the old rule was the table/figure id collision, now fixed |
| split-spreads | Moved into extract, command removed | Saves a skill step; the old aspect-ratio rule split RSPO wrongly (163 of 163 pages) and broke the rotated Hayek pages |
| Baumol and Clark & Lee, indexed unsplit | No action in this cycle | Outside the scope |
| Repeated `--batch-dir` on every command | Required | Observed cost on 2026-11-27: one call and one read per PDF per step |
| Report facts from `publish` | Required | The skill report needed them collected by hand |

## How the new skill differs from the old one

- Gone: the sections "Bildweg", "Einzelne Seiten auf dem Bildweg", "Reparatur nach FAILED" with its table, the two appended prompt blocks, `split-spreads` in Step 0, reading `manifest.json`, the manual heading alignment after joining parts.
- Kept as rules: all PDFs in parallel, output to a file and read completely, `worker-cli wait` after every spawn and send, at most 20 workers with `worker-cli wait --timeout 180`, send missing files to an idle incomplete worker, repair against the page image, the content-filter fallback for page workers, the footnote-join check after assemble, the sample loop, publish, index, report.
- New in the skill: `extract` prints `spawn now:` and `spawn after apply-outline:` with prompt paths; image workers `image-<n>` start with the page wave; `image_text_mismatch` goes back to its image worker; `extract FAILED` means the PDF is not indexed.
- The repair table of the old skill was reduced to one rule. Hypothesis, not tested in a real run: the messages of `assemble` now name file, lines and the pipe-table cause, so the agent needs no table of classes.
- Line count: 150.

## Not verified on 2026-11-27

- No real conversion has run with the new code and the new skill. The worker verified extract on RSPO and Hayek and assemble on copies; spawning workers, the image worker prompt and the content filter on image pages are untested with this code.
- The new skill is not installed. The old skill calls `split-spreads`, which no longer exists, so code and skill must be published together.
