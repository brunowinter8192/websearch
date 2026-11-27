# dev/tests/

## Role
The project's pytest suite: regression coverage for `src/search/`, `src/scraper/`, `src/crawler/`, `src/news/`, `src/pdf/`, and the log janitor. I/O boundaries are mocked per test and production logic runs for real. Touch it when coverage changes, not when production behavior changes without an assertion needing to change.

## Public Interface
`__init__.py` is empty. Collected via `pytest` from the repo root (settings in `pytest.ini`). Real-browser tests carry the `browser` marker and run only with `-m browser`. Files named `_*_fakes.py` are shared helpers, not collected. `run_strands.sh` runs one fail-fast pytest per file in parallel, skips modules marked browser-only with a printed SKIP line, and counts any other nonzero exit (including 5, no tests collected) as a failure.

## Flow
Synthetic or captured inputs (JSON items, HTML fixtures, monkeypatched clients) go into the real function under test, and assertions read its real output. `tmp_path` and `monkeypatch` isolate filesystem and environment per test; `conftest.py` fails any test that reaches an unmocked real browser launch.

## Modules

### conftest.py (69 LOC)

**Purpose:** Suite-wide autouse tripwire replacing every real browser-launch primitive with a failing stand-in, so an unmocked launch fails the test by name; also pins the process table the host facts read and points the deep dive run log at a throwaway file.

### run_strands.sh (39 LOC)

**Purpose:** Runs one fail-fast pytest per test file in parallel with separate temp directories and logs; skips browser-only modules, fails on exit 5.

### test_conftest_guards.py (25 LOC)

**Purpose:** Provokes the conftest guards: osascript trap, subprocess pass-through, per-test temp directory.

### test_riding_cooldown_policy.py (160 LOC)

**Purpose:** Riding cooldown manager fixed and exponential policies: bounds, cap, reset, and counting.

### test_riding_imports.py (28 LOC)

**Purpose:** Import check of the proxy-riding package, config defaults, and absence of path hacks.

### test_riding_sigint_report.py (167 LOC)

**Purpose:** Riding abort on interrupt: exit codes 130 and 143 and report writes.

### test_riding_tail_race.py (289 LOC)

**Purpose:** Riding slot tail-race cases with the per-URL fetch and proxy selection mocked.

### test_riding_watchdog.py (97 LOC)

**Purpose:** Riding watchdog: wedge after all URLs resolved, and pool refresh.

### test_snippet.py (44 LOC)

**Purpose:** Snippet truncation cases and the dev-side copy of the bloat stripper in `dev/search_pipeline/_lib/text.py`.

### _browser_fakes.py (25 LOC)

**Purpose:** Shared fake Chrome and state-reset helper for the browser lifecycle tests. Not collected by pytest.

### test_browser.py (306 LOC)

**Purpose:** `src/search/browser.py`: PID snapshot and kill mechanics, session-dir cleanup, watchdog cancellation, own-Chrome teardown, focus-steal watchdog branches.

### test_browser_get_tab.py (222 LOC)

**Purpose:** `src/search/browser.py` tab acquisition: critical-section ordering, self-launch arguments, fresh profile per run, failure cleanup.

### test_browser_lock.py (95 LOC)

**Purpose:** `src/search/browser_lock.py` against a real file lock: immediate acquire, blocking until release, stale takeover.

### test_death_pipe.py (145 LOC)

**Purpose:** `src/death_pipe.py`: a real spawned watchdog subprocess plus mocked terminate and kill logic.

### test_document_status.py (80 LOC)

**Purpose:** `src/search/document_status.py`: CDP response listener filtering and the pure merge into a diagnosis snapshot.

### test_bing_engine.py (80 LOC)

**Purpose:** `src/search/engines/bing.py`: redirect unwrapping, result building, and parse-error propagation.

### test_brave_engine.py (392 LOC)

**Purpose:** `src/search/engines/brave.py`: fixture-driven regressions (marker reflection, challenge solving, partial facts on cancellation) against a real headless Chrome on loopback.

### test_brave_build_results.py (33 LOC)

**Purpose:** `src/search/engines/brave.py` result building: field mapping, url-less items skipped, result cap.

### test_mojeek_engine.py (239 LOC)

**Purpose:** `src/search/engines/mojeek.py`: ALTCHA plumbing, parse-readiness rule, scripted-tab result waiting, diagnosis contract.

### test_openalex_engine.py (226 LOC)

**Purpose:** `src/search/engines/openalex.py`: PDF URL extraction and threading, HTTP-status diagnosis branches, request params, exception propagation.

### test_startpage_engine.py (33 LOC)

**Purpose:** `src/search/engines/startpage.py` result building.

### test_yandex_engine.py (225 LOC)

**Purpose:** `src/search/engines/yandex.py`: self-link filter, block-URL detection, result building, two fixture-driven regressions.

### test_google_engine.py (145 LOC)

**Purpose:** `src/search/engines/google.py`: result building, source-level guard for the snippet selector, URL resolution against a loopback fixture server.

### test_google_navigation.py (92 LOC)

**Purpose:** `src/search/engines/google.py` navigation: returns at DOMContentLoaded without a load event, listener before navigate, one bounded wait, navigate error text, wiring and the fit of the navigation timeout into the engine watchdog.

### test_google_goto_drops.py (154 LOC)

**Purpose:** `src/search/engines/google.py` redirect resolution: drop-reason counting, timeout and request-error classification, diagnosis attachment.

### test_cache.py (50 LOC)

**Purpose:** `src/search/cache.py`: cache write/read round trip and engine-pool formatting.

### test_merge.py (80 LOC)

**Purpose:** `src/search/merge.py`: per-engine pool entries and engine-position annotation.

### test_pool_cap.py (77 LOC)

**Purpose:** `src/search/search_web.py` fixed per-engine pool cap.

### test_search_web_degraded_notice.py (235 LOC)

**Purpose:** `src/search/degraded_notice.py`: real recorded engine-run fixtures, threshold, drop-reason display, repair-line gate.

### test_query_logger.py (375 LOC)

**Purpose:** `src/search/query_logger.py`, per-engine timing, the search workflow's log shape including the host facts (also with an unparseable process table), and the CLI drill-down via an isolated subprocess.

### test_scrape_logger.py (58 LOC)

**Purpose:** `src/scraper/scrape_logger.py` sidecar header content.

### test_code_version.py (73 LOC)

**Purpose:** `src/code_version.py` against throwaway git repos (clean, modified tracked file, untracked file, no repo) and the stamp written by all three log writers.

### test_kvp_classify.py (96 LOC)

**Purpose:** The KVP verdict rules in `dev/kvp/kvp_classify.py` against real scrape, engine-run, collection and collapse-search cases in `fixtures/kvp/`, including the five inverse cases that carry `crawl4ai_success=false` but real content.

### test_host_load.py (117 LOC)

**Purpose:** `src/host_load.py`: real `ps` lines, CPU busy share, top-process aggregation, reused pids, and that measuring errors end up in the facts instead of raising.

### test_kvp_canary.py (156 LOC)

**Purpose:** Canary evaluation against real fixture records (expected verdict, content marker, missing record), the order of `run_cases`, the baseline comparison with volatile cases separate, and the sanity of the case list.

### test_kvp_report.py (165 LOC)

**Purpose:** The KVP report end to end on fixture logs (silent-failure list, counter-check, `--since`/`--until` window, collapse section with and without host facts, google table per code version, the run record per deep dive in its three states) and the scrape-to-drilldown attribution with rank.

### test_deepdive_measurement.py (137 LOC)

**Purpose:** The pure functions of `dev/adhoc_persistence/`: URL extraction from chained and quoted scrape commands, the invocation pattern against grep text, the scrape-to-call join window, era boundaries, skill-text era, grouping per session and host, offered-page window and the derivation of the deep-dive judgment.

### test_index_scrapes.py (162 LOC)

**Purpose:** `src/scraper/index_scrapes.py`: sidecar resolution, collection file convention, missing-directory tripwire, rag-cli index paths.

### _camoufox_scrape_fakes.py (156 LOC)

**Purpose:** Shared Camoufox, page, and crawler fakes. Not collected by pytest.

### test_camoufox_scrape.py (204 LOC)

**Purpose:** `src/scraper/camoufox_scrape.py`: acquisition-error states, URL-split regression, markdown-conversion failure, document-status chain.

### test_camoufox_scrape_output.py (203 LOC)

**Purpose:** `src/scraper/camoufox_scrape.py`: calibration kwargs, config stamp, workflow logging, output format.

### test_camoufox_scrape_focus.py (90 LOC)

**Purpose:** `src/scraper/camoufox_scrape.py` no-focus-steal launch: plist patch and ignored default args.

### _chromium_scrape_fakes.py (49 LOC)

**Purpose:** Shared CDP launch-mechanics patch and fake result objects. Not collected by pytest.

### test_chromium_scrape.py (247 LOC)

**Purpose:** `src/scraper/chromium_scrape.py`: launch-error classification, acquisition errors, HTTP-error content preservation, content type, published time.

### test_chromium_scrape_facts.py (284 LOC)

**Purpose:** `src/scraper/chromium_scrape.py`: landed URL, logged fact fields, budget guard, teardown on every exit path, watchdog spawn.

### test_chromium_scrape_output.py (146 LOC)

**Purpose:** `src/scraper/chromium_scrape.py`: config stamp, output format, logged field set including the host facts, launch mode.

### test_chromium_scrape_content_source.py (116 LOC)

**Purpose:** `src/scraper/chromium_scrape.py` content selection: raw markdown when fit has no text (real bgn and dbis raw in `fixtures/scrape/`), fit kept otherwise, `content_source` in the logged record.

### test_chromium_scrape_document_status.py (199 LOC)

**Purpose:** `src/scraper/chromium_scrape.py` document-status listener through the real acquisition machinery.

### test_chromium_process.py (218 LOC)

**Purpose:** `src/scraper/chromium_process.py`: self-launch mechanics, live crawl4ai flag-parity guard, profile pid parsing, orphan reaping.

### _seed_feeders_fakes.py (54 LOC)

**Purpose:** Shared fake HTTP client and XML/HTML payload builders. Not collected by pytest.

### test_seed_feeders_scope.py (107 LOC)

**Purpose:** `src/crawler/seed_feeders_scope.py`: URL normalization merge-versus-distinct boundary and scoping with dedup.

### test_seed_feeders_robots.py (126 LOC)

**Purpose:** `src/crawler/seed_feeders_robots.py`: directive parsing, fetch with a fake client, feeder workflow.

### test_seed_feeders_sitemap.py (264 LOC)

**Purpose:** `src/crawler/seed_feeders_sitemap.py`: sitemap parsing, nested index resolution, cycle guard, feeder workflow.

### test_seed_feeders_navtree.py (308 LOC)

**Purpose:** `src/crawler/seed_feeders_navtree.py`: payload detection, tree finding tiers, version union, feeder workflow.

### test_seed_feeders.py (60 LOC)

**Purpose:** Fixture-backed checks of the three seed feeders against the local fixture site.

### test_deep_dive_records.py (93 LOC)

**Purpose:** The deep dive run log writer, the discovery record and the scrape round record, including that a scrape round shares its `run_id` with the pipe records.

### test_deep_dive_closing.py (132 LOC)

**Purpose:** The closing record: parsers against real `cut_*` and rag-cli index log excerpts of the sre.google deep dive in `fixtures/deep_dive/`, missing sources as null, and one workflow run over a constructed `/tmp` tree.

### test_discovery.py (118 LOC)

**Purpose:** `src/crawler/discovery.py`: seed assembly and merge priority (pure) plus one fixture-backed run checked against ground truth.

### _pipe_scraper_fakes.py (86 LOC)

**Purpose:** Shared timestamp helper, fake crawler, and camoufox meta builder. Not collected by pytest.

### test_pipe_scraper_config.py (91 LOC)

**Purpose:** `src/crawler/pipe_scraper_config.py`: config stamp, live crawl4ai stealth wiring guard, fixed anti-bot posture, headed flag effect.

### test_pipe_scraper.py (253 LOC)

**Purpose:** `src/crawler/pipe_scraper*.py`: per-URL JSONL log, run-id sharing, request-start timing, exception tripwire record, landed URL.

### test_pipe_scraper_camoufox_engine.py (201 LOC)

**Purpose:** `src/crawler/pipe_scraper*.py` camoufox engine dispatch: defaults, record shape, acquisition-error and document-status pass-through.

### test_pipe_scraper_onward_links.py (202 LOC)

**Purpose:** `src/crawler/pipe_scraper_acquisition.py` and the report module: onward-link collection, file writing, summary wording.

### _proxy_pool_fakes.py (21 LOC)

**Purpose:** Shared event builders and job.md render helper. Not collected by pytest.

### test_proxy_pool.py (101 LOC)

**Purpose:** `src/news/engine/proxy_pool/janitor.py`: window stats and job.md counters.

### test_proxy_pool_retry.py (120 LOC)

**Purpose:** `src/news/engine/proxy_pool`: fetch backoff and per-source isolation of the backfill pool load.

### test_proxy_pool_sources.py (153 LOC)

**Purpose:** `src/news/engine/proxy_pool`: pool-source logging, grouping, job.md source section.

### test_proxy_pool_run_loop.py (120 LOC)

**Purpose:** `src/news/engine/proxy_pool/loop.py` across a refresh boundary: pool swap and state continuity.

### test_proxy_riding_abort.py (42 LOC)

**Purpose:** `src/news/engine/proxy_riding/abort.py`: stall abort writes no job.md when the reporter raises.

### test_dedup_exclude.py (122 LOC)

**Purpose:** `src/news/engine/dedup.py`: exclude-URL precedence and publication-date fallback.

### test_theblock_clean_pass.py (122 LOC)

**Purpose:** `src/news/clean_pass.py`: clean file write, bodyless URL union, raw files read-only.

### test_theblock_discover.py (208 LOC)

**Purpose:** `src/news/platforms/theblock/discover.py`: range selection and dispatch error paths.

### test_coindesk_timeline.py (53 LOC)

**Purpose:** `src/news/platforms/coindesk/timeline.py` article parsing: malformed body raises, article-less payload returns empty, recorded shape parsed, missing key raises.

### test_coindesk_cleanup_and_shards.py (47 LOC)

**Purpose:** Coindesk cleanup edge cases (missing heading or end anchor) and filtered discover loading (missing directory or year shard raises).

### test_proxy_pool_fetch.py (51 LOC)

**Purpose:** Proxy-pool single fetch: transport errors become failures, other exceptions propagate, status reasons.

### test_selector_hits.py (71 LOC)

**Purpose:** Selector-hit aggregation; selectors never reach search results; parse returns results with hits for google, bing, brave, yandex.

### test_search_web_select_engines.py (19 LOC)

**Purpose:** Engine selection: default set, case-insensitive names, unknown name raises.

### test_browser_lock_tripwires.py (49 LOC)

**Purpose:** Browser lock: stale-takeover warning, unreadable sidecar raises, atomic sidecar write.

### test_browser_osascript.py (46 LOC)

**Purpose:** Browser focus helpers log a warning once on failing osascript.

### test_death_pipe_tripwires.py (50 LOC)

**Purpose:** Death-pipe intervention-log write failure raises; removed-dir reflects the real outcome.

### test_dev_drop_reporting.py (243 LOC)

**Purpose:** Dev-script handlers that drop a value report it or abort; engine health levels are words.

### test_cli_bootstrap.py (68 LOC)

**Purpose:** `cli.py` import registers no exit hook of its own and installs no log handler; main configures logging and the exit hook before parsing.

### test_coindesk_browser_feed.py (122 LOC)

**Purpose:** `src/news/platforms/coindesk/browser.py`: feed load result triples and session cleanup with fakes.

### test_news_entrypoints.py (121 LOC)

**Purpose:** Platform registry lookup, timeframe and date-filter argument handling, discover-only and scrape-only early exits.

### test_rate_limiter_limits.py (35 LOC)

**Purpose:** Per-engine limiter limits table and default limits for unlisted engines.

### test_coindesk_stop_date.py (44 LOC)

**Purpose:** `src/news/platforms/coindesk/discover.py` stop-date parsing: full, explicit delta, integer days, unparseable raises.

### test_log_janitor.py (111 LOC)

**Purpose:** `src/log_janitor.py` retention days: default and malformed-value behavior.

### test_search_control_flow_removals.py (118 LOC)

**Purpose:** Removed swallow handlers: shared CDP value extraction, diagnosis, brave polling and cache read raise on corrupt input; parse failures surface as a parse-error status.

### test_platform_optional_attributes.py (61 LOC)

**Purpose:** Platform protocol defaults, registered platforms' attribute values, and the scrape-only support check.

### test_drop_reporting.py (148 LOC)

**Purpose:** Dropped items are reported: frameless document responses, unreadable lock sidecars raise, malformed links, RSC rows and JSON-LD blocks.

### test_pdf_extract.py (623 LOC)

**Purpose:** `extract`: real converter run on a generated PDF (files, workers, prompts, bookmarks, start record, clean stdout), and with a fake converter on real pages: indented line splits a glued paragraph, no split on an OCR page or on a page whose text layer is invisible OCR over a scan, placeholders, crops and region workers, formulas in their observed shapes with title and footnote classes, lone equation number, bracket row, hanging-indent references, images and crops from the unmodified PDF, unknown box class, stale-file cleanup, missing PDF, text layer coverage (normal converter changes pass, a page with a lost sentence becomes an image page with its text layer, image and prompt), a text box crossing a table box from the left makes an image page that keeps its converter headings, missing-word lists of a table and a figure with the same id kept apart, a rotated scan spread and a page with consecutive page numbers in its halves split into two pages while a two-column landscape page is not, rotated table giving the other column back, table box reaching into the text column, drop cap, tiny hidden text, moved note mark, page-1 running boxes listed in the manifest, words missing in a table listed for its worker.

### test_pdf_status.py (68 LOC)

**Purpose:** `status`: every worker complete, workers with no or partial files incomplete with the missing files, outline file invalid or lacking a heading id.

### test_pdf_apply_outline.py (98 LOC)

**Purpose:** `apply-outline`: levels replace heading placeholders, level 0 keeps the line without marks, a missed line with trailing space, rerun gives the same result, missed line not found, missed line absent on its named page marked on the one page holding it, incomplete outline refused.

### test_pdf_assemble.py (755 LOC)

**Purpose:** `assemble` on the observed page boundary cases: paragraph completed before its page's footnotes, new paragraph stays, hyphen join, footnote continuation, skipped table pages, captions and notes, skipped figure and caption, page numbers, no join after a finished paragraph or before a heading, italic page number, open paragraph and footnote before a heading, ambiguity tripwire (no text before the next page's first footnote), reference list items, caption labels and titles, notes and text around tables, symbol-marked and labelled table notes, uppercase text after a table, lowercase text after a figure, semicolon, paragraph and footnote both running on, footnote continuation in a converter footnote box, open footnote continued before the next page's first footnote, page-1 running footer and e-mail address ending as no join target, paragraphs after a footnote definition as footnote text, footnote continuation on a page without footnotes, only lowercase fallback for an open footnote, body continuation past a page of only footnotes, closing quote glyph, trailing tag, citation, bold title and URL endings, enumerated items, picture-text page numbers, imprint lines, pipe tables (no target, no continuation, also across table pages), bold-only lines (no continuation), open list items (lowercase continuation or the rest of a running sentence joins; an uppercase paragraph or another item does not), link endings and note marks in parentheses; formula placeholder replaced; listed region words required in the fixed region; heading characters corrected versus heading marks changed; incomplete worker, lost placeholder, missing outline, sampling started; one call reports every failing page and file; an image page checked against its text layer without its printed page number.

### test_pdf_fallback.py (71 LOC)

**Purpose:** `fallback` on the observed Schelling block (pages-21-25 stopped after p23): missing pages pre-filled under the pending line with an edit-only prompt, status and assemble count them missing until the line is removed, non-page worker stops at the tripwire.

### test_pdf_sample.py (115 LOC)

**Purpose:** `sample`: 10 percent per 50-page block, only never-sampled pages, exhaustion after every page, seeded draw, excerpt boundaries (page before, book ends, neighbours, missing marker), run directory and prompt with page images, one open run at a time.

### test_pdf_sample_loop.py (185 LOC)

**Purpose:** The sample loop end to end: report with findings and before and after text, close writes corrections back, loop end without correction or after every page, rejected corrections, publish refusals and the published book with a long correction split to the limit, its end record and the per-run report facts (applied and rejected pages, image pages, spreads).

### test_pdf_sample_duplicates.py (81 LOC)

**Purpose:** The sample loop on the two observed duplicate insertions (continuation joined over a table or figure page and added again by the sampling worker): report marks them, close rejects them and the loop ends.

### test_pdf_split_paragraphs.py (120 LOC)

**Purpose:** `src/pdf/publish.py` paragraph splitting: byte limit with umlauts, sentence and space boundaries, list blocks, tables with repeated head, unsplittable leftovers, counts, untouched text.

### test_pdf_stats.py (68 LOC)

**Purpose:** `stats` over a handwritten conversion log: runs, failures by reason, unfinished, retry recovery, averages, `--since`, per config.

### test_pdf_cli.py (98 LOC)

**Purpose:** Argument parsing of the `pdf` subcommands with repeated `--batch-dir` (paired `--pdf` and `--worker`, `--reject PAGE` or `BATCH_DIR:PAGE`), one output block per batch dir with the exit code of any failure, rejection of the removed `split`, `resplit`, `merge` and `split-spreads` and of a malformed `--since` date.

### _pdf_fakes.py (86 LOC)

**Purpose:** Shared helper: pymupdf writer for generated text pages with optional bookmarks, prose rows with an indented first line, manifest and book batch writers, log and manifest readers, conversion-log fixture.

## State
No module owns shared mutable state. `conftest.py` patches the browser-launch names per test via an autouse fixture, redirects the temp dir to a per-test path, and traps osascript calls. All other state is reset per test through `monkeypatch` and `tmp_path`. Gotchas: process-docs area tests.
