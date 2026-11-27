# src/pdf/

## Role

PDF to markdown tooling for the websearch-pdf skill: extracts the text layer (OCR for scans) without any model, writes prompts for the repair workers, applies their outline, assembles the book, runs the sample loop and publishes. The skill spawns the workers. Touch it when the batch layout, a worker prompt, the page join or the sample loop changes.

## Public Interface

`__init__.py` is empty. Entry path is `python cli.py pdf extract|status|apply-outline|assemble|fallback|sample|sample-report|sample-close|publish|stats`; every command except `stats` takes `--batch-dir` repeated and prints one block per batch (`extract` pairs it with `--pdf`, `fallback` with `--worker`). cli.py imports the ten workflow functions. Other modules are internal.

## Flow

extract: PDF in, a PDF whose wide pages show two book pages is split into a copy with one book page per page first; pymupdf4llm with RapidOCR, start record logged; a page that fails with an observed page-level class (column table, text coverage, paragraph start) becomes an image page: its text layer, a 200 dpi image, its converter headings and one image worker; other pages get page files with placeholders, table, figure and formula crops, missing-word lists of regions, page images; headings, bookmarks, worker prompts and manifest out. Workers write the `_fixed` files; status judges each worker by its expected files, a file still holding the pending line counts as missing. fallback, only for a page worker blocked by the content filter: its missing page files pre-filled from the outlined pages under the pending line, plus an edit-only prompt for one new worker. apply-outline: the outline worker's levels into the page files the page workers read. assemble: every worker complete, then every check reported at once (listed region words, placeholders, heading marks, image pages against their text layer), fixed pages joined over page boundaries (page-1 running boxes of the manifest are no join target, table notes are no footnotes, pipe tables and bold-only lines never join), placeholders replaced, `<STEM>.md` in the batch directory. sample loop and publish: as before, on `<STEM>.md`, publish prints pages, spreads, image pages and per sample run the applied and rejected pages; sample-report marks and sample-close rejects an excerpt whose only change inserts text that already ends a paragraph on an earlier page (a page join carried it there). stats: log in, summary text out.

## Modules

### extract.py (780 LOC)

**Purpose:** Orchestrates extract: start record, spread split, converter run, rotated-table and column-table repair, formula detection, coverage check, image pages, page files, crops, page images, worker prompts, manifest.
**Reads:** the PDF, `config/pdf_models.json`, `prompts/`.
**Writes:** the batch directory (removes its own stale files there, `samples/` and the working book), including `split.pdf` for a spread PDF, `<id>_missing.txt` for table and figure regions and `pages/p<N>_layer.txt` for image pages; `extract_log.txt` with the converter stdout; start record or failure end record in the conversion log.
**Called by:** cli.py.
**Calls out:** pymupdf, pymupdf4llm (with pymupdf-layout), rapidocr, onnxruntime, the `pdftotext` binary (poppler).

---

### status.py (23 LOC)

**Purpose:** Orchestrates the status command: per worker complete, or incomplete with the files still missing or still pending.
**Reads:** manifest and worker output files.
**Writes:** none.
**Called by:** cli.py.
**Calls out:** none.

---

### apply_outline.py (112 LOC)

**Purpose:** Orchestrates apply-outline: heading levels and missed headings into outlined page files; a missed line absent on its named page is looked up in all pages.
**Reads:** manifest, `headings.json`, `headings_fixed.json`, the extracted page files.
**Writes:** `pages/p<N>_outlined.md`.
**Called by:** cli.py.
**Calls out:** none.

---

### fallback.py (73 LOC)

**Purpose:** Orchestrates the fallback command for a blocked page worker: its missing page files pre-filled under the pending line, edit-only prompt; other workers stop at a tripwire.
**Reads:** manifest, outlined and fixed page files, `prompts/fallback_pages_prompt.md`.
**Writes:** `pages/p<N>_fixed.md` for the missing pages, `prompt_fallback_<worker>.md`.
**Called by:** cli.py.
**Calls out:** none.

---

### assemble.py (427 LOC)

**Purpose:** Orchestrates assemble: completeness, all checks of all pages in one report (region words, placeholders, heading marks as a set, image pages against their text layer), page boundary join, placeholder replacement, quote normalization, the working book.
**Reads:** manifest, outlined and fixed page files, image page text layers, fixed table, figure and formula files, region `_missing.txt` files, `samples/` (refuses once sampling started).
**Writes:** `<STEM>.md` in the batch directory; an end record in the conversion log when a worker is incomplete or assemble fails.
**Called by:** cli.py.
**Calls out:** none.

---

### sample.py (153 LOC)

**Purpose:** Orchestrates the sample command: draws the pages of the next run among pages never sampled, cuts excerpts, writes the run file, the sampling prompt for the whole run and one prompt per part of `SAMPLE_PART_EXCERPTS` excerpts for parallel workers.
**Reads:** manifest, the working book, earlier run files.
**Writes:** `samples/run_<k>/` with excerpt files, `run.json`, `prompt.md` and `prompt_part_<i>.md`.
**Called by:** cli.py.
**Calls out:** none.

---

### sample_report.py (104 LOC)

**Purpose:** Orchestrates the sample-report command: report of the open run with sampled pages, worker findings, every correction before and after, duplicate insertions marked.
**Reads:** manifest, the working book, the open run file, its excerpt files and `findings.md` (merged from `findings_part_<i>.md` once every part wrote its file).
**Writes:** `report.md` in the run directory.
**Called by:** cli.py.
**Calls out:** none.

---

### sample_close.py (98 LOC)

**Purpose:** Orchestrates the sample-close command: rejects duplicate insertions, writes accepted excerpt corrections into the working book, closes the run, states whether the loop continues.
**Reads:** manifest, the open run file, its excerpt files and `findings.md` (merged from the part findings as in sample-report), the working book.
**Writes:** the working book, the run file.
**Called by:** cli.py.
**Calls out:** none.

---

### sample_duplicates.py (69 LOC)

**Purpose:** Judges each changed excerpt: correction, duplicate (every change inserts text ending a paragraph before the excerpt) or mixed, with the source pages.
**Reads:** none (book text and excerpts passed in).
**Writes:** none.
**Called by:** sample_report.py, sample_close.py.
**Calls out:** none.

---

### publish.py (175 LOC)

**Purpose:** Orchestrates the publish command: refuses before the sample loop ended, splits over-long paragraphs, atomic write of `<STEM>.md` to the output directory, prints the report facts of the PDF.
**Reads:** manifest, run files, the working book.
**Writes:** the markdown file in the output directory (atomic); the ok end record in the conversion log.
**Called by:** cli.py.
**Calls out:** none.

---

### stats.py (76 LOC)

**Purpose:** Orchestrates the stats command: runs, failures by reason, unfinished runs and averages from the conversion log.
**Reads:** the conversion log.
**Writes:** none.
**Called by:** cli.py.
**Calls out:** none.

---

### coverage.py (138 LOC)

**Purpose:** Text layer coverage of the extracted pages: the pages with words missing outside regions, and the words missing inside each table and figure region (keyed by kind and id).
**Reads:** the converted PDF pages.
**Writes:** none.
**Called by:** extract.py, assemble.py, sample_duplicates.py.
**Calls out:** pymupdf.

---

### batch_files.py (79 LOC)

**Purpose:** Names and paths of the batch layout including region missing-word files, image page text layers, placeholder lines, the pending line of fallback pre-fills, the bare page number pattern, JSON reading.
**Reads:** JSON files of the batch directory.
**Writes:** none.
**Called by:** extract.py, apply_outline.py, assemble.py, fallback.py, worker_outputs.py, sample.py.
**Calls out:** none.

---

### worker_outputs.py (42 LOC)

**Purpose:** Completeness of every worker from the files it owes: present, without the pending line, and a valid outline file.
**Reads:** worker output files, `headings.json`.
**Writes:** none.
**Called by:** status.py, apply_outline.py, assemble.py, fallback.py.
**Calls out:** none.

---

### sample_runs.py (89 LOC)

**Purpose:** Page marker lines and run files of the sample loop: loading, writing, sampled pages, loop end rule, merge of the part findings into `findings.md`, changed excerpts and their marker check.
**Reads:** `samples/run_<k>/` files.
**Writes:** `run.json`, `findings.md`.
**Called by:** sample.py, sample_report.py, sample_close.py, sample_duplicates.py, publish.py, assemble.py.
**Calls out:** none.

---

### manifest.py (22 LOC)

**Purpose:** Manifest read and write, path of the working book.
**Reads:** `manifest.json`.
**Writes:** `manifest.json`.
**Called by:** extract.py, status.py, apply_outline.py, assemble.py, fallback.py, sample.py, sample_report.py, sample_close.py, publish.py.
**Calls out:** none.

---

### templates.py (27 LOC)

**Purpose:** Prompt template reading, placeholder filling and its tripwire, page-range notation.
**Reads:** `prompts/`.
**Writes:** none.
**Called by:** extract.py, fallback.py, sample.py.
**Calls out:** none.

---

### conversion_log.py (73 LOC)

**Purpose:** Append-only JSONL conversion log: path, record writer and reader, end-record builder, failure logging.
**Reads:** `WEBSEARCH_CONVERSION_LOG_PATH` from the environment; the log file.
**Writes:** `src/logs/conversions.jsonl` (gitignored, not pruned by the janitor).
**Called by:** extract.py, assemble.py, publish.py, stats.py.
**Calls out:** none.

---

### report.py (15 LOC)

**Purpose:** Result type of the workflows and the error type that carries a failure class.
**Reads:** none.
**Writes:** none.
**Called by:** every workflow module, batch_files.py, templates.py, manifest.py, sample_runs.py, conversion_log.py, cli.py.
**Calls out:** none.

---

## State

None in memory. Persistent state is the conversion log under `src/logs/` and the batch directory: extract writes the manifest (with `image_pages` and `spreads`), prompts, `split.pdf` for a spread PDF, `pages/p<N>.md`, `pages/p<N>_layer.txt` for image pages, `page_png/`, `tables/`, `figures/` and `formulas/` crops with `_current.md` (and `_missing.txt` where the converter text lacks printed words), `headings.json`, `bookmarks.json`; workers write the `_fixed` files (an image worker the whole `pages/p<N>_fixed.md` of its page) and `headings_fixed.json`; apply-outline writes `pages/p<N>_outlined.md`; fallback writes pre-filled `pages/p<N>_fixed.md` and `prompt_fallback_<worker>.md`, the fallback worker edits those files and releases each by removing the pending line; assemble and sample-close write `<STEM>.md`; sample and the sampling worker write `samples/run_<k>/`.

Prompt templates live in `prompts/`: repair workers (`tables_prompt.md`, `figures_prompt.md`, `formulas_prompt.md`, `outline_prompt.md`, `pages_prompt.md`), the image worker of one failed page (`image_page_prompt.md`), the edit-only fallback for a blocked page worker (`fallback_pages_prompt.md`) and sampling worker (`sample_prompt.md`, `sample_excerpt_steps.md`). Details, decisions and observed evidence: process-docs/pdf_repair_flow (this design), process-docs/pdf_simple_flow (image pages inside the batch, spreads in extract, join rules for pipe tables, bold lines and list items), process-docs/pdf_image_flow (the sample loop and the earlier image-only flow), process-docs/pdf_form (form rules).
