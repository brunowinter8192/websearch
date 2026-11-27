# Single pages on the image route, and where a run loses time

Date: 2026-11-27. Observed on one PDF: the RSPO Principles and Criteria booklet, Version 4.2, 163 landscape pages, two text columns per page, most pages a two-column table of criteria and indicators.

## What was run

- `extract` on the whole PDF ended with `FAILED (table_column_unclear)` at page 12.
- The PDF was cut with `qpdf --empty --pages <pdf> <a>-<b> -- <out>` into pages 1-11 and 13-163.
- `extract` on pages 13-163 ended with `FAILED (text_not_covered)` at its page 89, which is page 101 of the original (13 + 89 − 1). The missing word was a URL fragment hyphenated at a line end: `indigenous-peoples/unpfii-`.
- After a second cut the three parts 1-11, 13-100 and 102-163 all ended with `extract ok`.
- Pages 12 and 101 went through the image route, one worker per page. The text-layer check reported only the printed page number as missing (`12`, `101`), which the prompt tells the worker to leave out. Both pages matched the page image row by row.
- Worker count for 161 extracted pages: 9 workers for tables, figures and outline (3 per part), 34 page workers, 2 image-route workers, then the sample workers. The image route for the whole PDF would have needed 163 workers.

## Decision: only the failed page goes on the image route

- `extract` stops at the first failing page and names only that page. The page number counts inside the PDF that was passed in.
- Each further failing page costs one more cut and one more `extract` call on the remainder. Two failing pages needed three `extract` calls in total after the first one.
- `publish` writes `<stem>.md`, where the stem is the file name of the PDF passed to `extract` (`manifest['stem']` in `src/pdf/publish.py`). A part named `<STEM>_p<a>-<b>.pdf` therefore publishes as `<STEM>_p<a>-<b>.md`, and the first page of the part is recoverable from the name.
- Page markers have the form `<!-- page N -->` on a line of their own (`PAGE_MARKER` in `src/pdf/sample_runs.py`). Shifting a part to original page numbers is N + first page of the part − 1.

## Side effects of cutting a PDF into parts

- Each part gets its own outline worker, so heading levels are not consistent across parts. Observed: `V. Annexes` at level 2 and `Annex 1` at level 3 in part 13-100, but `Annex 2` to `Annex 6` at level 2 in part 102-163.
- Every per-PDF step runs once per part: three outlines, three `assemble` calls, three sample loops.

## `split-spreads` reported every page as a spread

- Output: `pages=163 spreads=163 pages_written=326`.
- The page image shows single landscape pages (708.661 x 498.898 pt) with two text columns and one page number each. On page 9 a heading and an intro paragraph span the full width; cutting the page in half would have cut them.
- The PDF was left uncut. The skill text of Step 0 says the split file replaces the PDF whenever `spreads` is not 0. Following it literally would have damaged this PDF.
- Not changed in the proposed patch. Hypothesis, not tested: the detection keys on the aspect ratio of the page.

## `assemble` failures seen in this run

All in files written by page workers. `assemble` reports one failing page per call.

| Class | Page | What the worker had done | Repair |
|---|---|---|---|
| `heading_marks_changed` | part 1-11, page 10 | Added `## II. Preamble` on a chapter opener page; `p10_outlined.md` has no heading. The title already stands in the figure description of `p10_0`. | Heading line removed, as the existing table row for this class says. |
| `heading_marks_changed` | part 13-100, pages 21, 24, 25 (original 33, 36, 37) | Rewrote the two-column table "Criteria / Indicator" as a pipe table. The outline had turned each criterion into a `####` heading, so the heading marks were gone. All three pages came from the same worker (`pages-21-25`). | Page rewritten without pipe table: each criterion as `####` heading, its indicators below it, same form as the neighbouring page 20 that had passed. |
| `placeholder_changed` | part 13-100, page 62 (original 74) | Dropped `<!-- FIGURE p62_0 -->` on the chapter opener "V. Annexes", together with a stray glyph. | Placeholder put back; the page image shows the photo. |

- Cause of the pipe-table case: the block that the skill appends to every page prompt says to write table-like rows as a Markdown pipe table. It does not say that heading lines keep their marks. 17 of 18 page workers of that part kept the headings anyway, one did not.
- `placeholder_changed` is not in the repair table of the skill.

## `assemble` moved content between pages on this PDF

`assemble ok` reported 15 page joins for part 13-100 and 4 for part 102-163, all of kind `body`, none `footnote`:

- Part 13-100: `1->2 7->8 7->9 7->9 15->16 15->16 15->17 18->19 23->24 23->24 31->32 32->33 34->35 35->36 53->54`
- Part 102-163: `4->6 8->9 35->53 35->55`

Mechanism, read from `join_pages`, `open_targets`, `terminated` and `continuation` in `src/pdf/assemble.py`:

- The last body paragraph of a page is an open target when it does not end with `.`, `!`, `?` or `:`.
- An inline pipe table written by a page worker ends with `|`, so it is always an open target.
- `continuation` looks for the next paragraph that is not skippable. Pages that hold only `<!-- TABLE ... -->` placeholders are skipped, so the search can run across many pages.
- The paragraph found is appended to the open target with a single space and removed from its own page.

Observed case, part 102-163: page 35 ends with an inline pipe table (indicators 6.2.5 and 6.2.6). Pages 36 to 52 hold only table placeholders. Page 53 starts with an inline pipe table (indicators 7.7.1 and 7.7.2). After `assemble`, the header row of the page-53 table sat on the same line as the last row of the page-35 table, the rest of the page-53 table followed under page 35, and page 53 was empty. The paragraph "Procedural Note on Metrics Template" of page 55 was moved to page 35 in the same way.

The same pattern for the other joins, checked against the page files:

- Head is an inline pipe table: `7->8`, `7->9`, `18->19`, `31->32`, `32->33`, `35->36` in part 13-100 and `4->6`, `35->53`, `35->55` in part 102-163.
- Head is a list line without a full stop ("... improving prosperity for all", the last line of an "Impact Goals" list) and the tail is the label `**Criteria**` of the next page: `15->16`, `15->17`, `23->24`, `34->35`, `53->54`.
- `1->2` joins the last item of a lettered list ("... by-products, and waste products") with the first sentence of the next page.

How it was found: the sample worker of part 102-163 reported page 53 as `missing_text: whole page content missing` and rewrote the table under page 53. The text was not missing from the book, it stood under page 35. The correction would have duplicated it. The report did not mark it `DUPLICATE`, because the restored table uses `|**7**|` where the moved one uses `| 7 |`.

The inline pipe tables come from the block the skill appends to every page prompt ("rows and columns that the image shows as a table ... are written as a Markdown pipe table"). Tables that `extract` cut out as regions are placeholders at join time and are not affected.

What was done on 2026-11-27, decided by the orchestrator after the user left the choice open:

- The books of parts 13-100 and 102-163 were written again with `load_pages` and `render_book` from `src/pdf/assemble.py`, called from a Python one-off, without `join_pages`. `require_region_words` and the placeholder and heading checks inside `load_pages` ran.
- Result: 88 and 62 page markers in rising order, no page without content. Byte size 191624 against 191607 and 141134 against 141130 for the joined books, so the same text in other places.
- The joined books were kept as `<stem>.joined.bak.md`, the sample runs taken on them as `samples_joined_bak/`, and sampling was started again from run 1.
- A sentence that really continues on the next page stays split by the page marker in such a book. None of the 19 joins on this PDF was of that kind.

Open, needs a code change: a paragraph that is a pipe table must not be a join target and must not be a continuation. Whether a list line without a full stop should be a join target is a second question; on this PDF it was wrong in all six cases.

## Where the run lost time

Measured from file modification times of `pages/p<n>_fixed.md` against `pages/p1_outlined.md` (seconds after `apply-outline`):

- 16 page workers of the first wave wrote their last file after 73 to 166 seconds.
- The second wave (3 ranges of part 13-100, all 13 ranges of part 102-163) wrote its last files after 529 to 590 seconds.
- The second wave could only start when `worker-cli wait` returned. `wait` returns when every worker is done, and two `tables` workers were still running. The 16 finished page workers held their slots for several minutes.

Other observations, not measured:

- Each `assemble` failure is one round of read, repair, re-run, because only one page is reported per call.
- Each WORKFLOW call needs a second tool call to read its output file.

## Proposed skill changes

Patch against `skills/websearch-pdf/SKILL.md` as of commit d076f1d1: `dev/pdf_repair_flow/patch/2026-11-27_skill_parallel_steps_and_page_rules.patch`.

1. All PDFs and all parts run at the same time; a step starts as soon as its own precondition holds; the same step is called for all ready PDFs in one Bash call.
2. While workers are still queued behind the limit of 20, wait with `worker-cli wait --timeout 180`, then refill free slots. 180 seconds because the slowest of 16 observed page workers needed 166 seconds.
3. Page prompt block: heading lines keep their `#` marks, a table containing a heading line is not written as a pipe table, `<!-- FIGURE ... -->` lines stay.
4. Repair table: second observed case of `heading_marks_changed`, new class `placeholder_changed`.
5. Image-route workers for failed pages start immediately, in parallel with the parts.
6. When parts are joined, heading levels are aligned to the table of contents of the PDF.

None of the six points removes a check. Points 1, 2 and 5 change only the order and timing of calls. Point 3 prevents two of the three failure cases above before `assemble` sees them.

## Not solvable in the skill text

- `assemble` and `extract` report one failing page per call. Reporting all failing pages at once needs a change in `src/pdf/assemble.py` and `src/pdf/extract.py`.
- The sample loop is enforced by `publish` (`require_loop_ended` in `src/pdf/publish.py`): at least one closed run, and the last run must have applied no correction or every page must have been sampled. Share per run is `SAMPLE_SHARE = 0.10` in `src/config.py`.

## How the run ended on 2026-11-27

- Sampling on the re-rendered books: run 1 of each part, 2 of 11, 9 of 88 and 7 of 62 pages, no finding, no correction, `loop ended: run 1 applied no correction` for all three. Page 53 of part 102-163, reported as empty on the joined book, was drawn again and had no finding.
- `publish` wrote the three parts to a separate directory. It reported paragraphs left over the 900-byte limit: 0, 30 and 49. These are table rows that cannot be split further.
- The parts and the two image-route pages were joined with a one-off script that shifts the page markers by the first page of each part (0, 12, 101). Result: 163 page markers in rising order.
- Heading levels were aligned to the table of contents of the PDF in the joined file: `2.1.1 Structure` and `Presentation Format` (image-route page 12) from level 2 to level 4, `Annex 2` to `Annex 6` from level 2 to level 3, and `## II. Preamble` added on page 10, where the outline had no heading and the repair rule had removed the line.
- Index: the Version 4.1 document (270 chunks) was deleted, the Version 4.2 document was indexed with 286 chunks.
- The three parts were named `rspo42_a`, `rspo42_b`, `rspo42_c` in this run, not `<STEM>_p<a>-<b>` as the skill section prescribes. The join script printed in the skill was therefore not executed as written; its logic (shift markers by the first page of the part, sort pieces by page) is what the one-off script did.

Seen in the indexed text, not corrected: on page 21 (Change Log) the table has three columns and the texts of the fourth column "Rationale of Change" stand as paragraphs below the table. The words are complete, the assignment to the rows is lost. This table came from the `tables` worker, not from a page worker.
