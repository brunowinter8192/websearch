#!/usr/bin/env python3

# INFRASTRUCTURE
import argparse
import asyncio
import atexit
import json
import logging
import sys
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path
from urllib.parse import urlparse

from src.config import LOG_DIR
from src.crawler.deep_dive_closing import deep_dive_closing_workflow
from src.crawler.deep_dive_records import log_discovery_record
from src.crawler.discovery import discover_urls_workflow
from src.log_janitor import get_retention_days
from src.pdf.apply_outline import apply_outline_workflow
from src.pdf.assemble import assemble_workflow
from src.pdf.extract import extract_workflow
from src.pdf.fallback import fallback_workflow
from src.pdf.publish import publish_workflow
from src.pdf.report import WorkflowError
from src.pdf.sample import sample_workflow
from src.pdf.sample_close import sample_close_workflow
from src.pdf.sample_report import sample_report_workflow
from src.pdf.stats import stats_workflow
from src.pdf.status import status_workflow
from src.scraper.chromium_scrape import scrape_url_chromium_workflow
from src.scraper.index_scrapes import index_scrapes_workflow
from src.search.browser import kill_own_chrome_atexit
from src.search.cache import cache_key, cache_read, format_engine_pool
from src.search.query_logger import log_query
from src.search.search_web import search_web_workflow

logger = logging.getLogger(__name__)

PDF_WORKFLOWS = {
    "extract": extract_workflow,
    "status": status_workflow,
    "apply-outline": apply_outline_workflow,
    "assemble": assemble_workflow,
    "fallback": fallback_workflow,
    "sample": sample_workflow,
    "sample-report": sample_report_workflow,
    "sample-close": sample_close_workflow,
    "publish": publish_workflow,
    "stats": stats_workflow,
}

HELP_TEXT = (
    "This CLI has no help text. Invoke one of the skills via the Skill tool "
    "and follow it exactly: websearch-web-research (web research and "
    "permanent capture), websearch-capture-and-index (capture-and-index "
    "pipeline), websearch-pdf (PDF to markdown to index). Do not guess flags."
)


# ORCHESTRATOR
def main():
    configure_logging()
    register_exit_hook()
    args = build_parser().parse_args()

    if args.cmd == "search_web":
        _dispatch_search_web(args)
    elif args.cmd == "search_engine_drilldown":
        _dispatch_search_engine_drilldown(args)
    elif args.cmd == "scrape_url_chromium":
        _dispatch_scrape_url_chromium(args)
    elif args.cmd == "discover_urls":
        _dispatch_discover_urls(args)
    elif args.cmd == "deep_dive_record":
        _dispatch_deep_dive_record(args)
    elif args.cmd == "index_scrapes":
        _dispatch_index_scrapes(args)
    elif args.cmd == "pdf":
        _dispatch_pdf(args)


# FUNCTIONS
def configure_logging() -> None:
    log_path = LOG_DIR / "cli.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    handler = TimedRotatingFileHandler(
        log_path, when="midnight", interval=1,
        backupCount=get_retention_days(), encoding="utf-8",
    )
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s [%(levelname)s] %(name)s:%(lineno)d - %(message)s",
        handlers=[handler],
    )


def register_exit_hook() -> None:
    atexit.register(kill_own_chrome_atexit)


def build_parser() -> argparse.ArgumentParser:
    parser = NoHelpParser(
        prog="cli.py",
        description="websearch CLI — search_web, search_engine_drilldown, scrape_url_chromium, discover_urls, deep_dive_record, index_scrapes, pdf."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser(
        "search_web",
        help="Search across 8 engines. Returns engine breakdown table — use search_engine_drilldown to see URLs per engine."
    )
    p.add_argument("query", help="Search query (2-5 keywords)")

    p = sub.add_parser(
        "search_engine_drilldown",
        help="Show URL list for a specific engine from cached search results (or re-runs search on cache miss)."
    )
    p.add_argument("query", help="Search query (must match a prior search_web call)")
    p.add_argument("--engine", required=True,
                   help="Engine name: google, duckduckgo, mojeek, startpage, brave, bing, yandex, "
                        "openalex")

    p = sub.add_parser("scrape_url_chromium", help="Scrape URL to filtered markdown (PruningContentFilter, full content, no length cap).")
    p.add_argument("url", help="URL to scrape")

    p = sub.add_parser(
        "discover_urls",
        help="Discover a domain's URL set (robots/sitemap/navtree feeders); "
             "writes a pipe_scraper --url-file input."
    )
    p.add_argument("seed_url", help="Seed URL to start discovery from")
    p.add_argument("--url-file", required=True,
                   help="Path to write the discovered URL list (one per line, for pipe_scraper --url-file)")

    p = sub.add_parser(
        "deep_dive_record",
        help="Write the closing record of a deep dive: counts read from the /tmp working files and the collection."
    )
    p.add_argument("--domain", required=True, help="Domain exactly as used in the /tmp file names of the deep dive")
    p.add_argument("--seed-url", required=True, help="Seed URL of the deep dive")
    p.add_argument("--collection", required=True, help="Target RAG collection")
    p.add_argument("--info-need", required=True, help="The information need of the deep dive")
    p.add_argument("--index-log", default=None, help="Index log path, default /tmp/<collection>_index.log")

    p = sub.add_parser(
        "index_scrapes",
        help="Index previously-scraped URLs into a RAG collection (reads each URL's own sidecar)."
    )
    p.add_argument("collection", help="Target RAG collection name")
    p.add_argument("urls", nargs="+", help="URL(s) previously scraped via scrape_url_chromium")

    p = sub.add_parser("pdf", help="PDF to markdown conversion tooling: extract, status, apply-outline, assemble, fallback, sample, sample-report, sample-close, publish, stats.")
    pdf_sub = p.add_subparsers(dest="pdf_cmd", required=True)

    pp = pdf_sub.add_parser("extract", help="Extract the text layer (OCR for scans) into page files, table and figure crops, headings, worker prompts and manifest.")
    pp.add_argument("--pdf", required=True, action="append", help="Path to the PDF (repeatable, the n-th --pdf goes with the n-th --batch-dir)")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory for extraction, prompts, manifest, worker output and samples")

    pp = pdf_sub.add_parser("status", help="Per worker: complete, or incomplete with the files still missing.")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory written by extract (repeatable, one result block each)")

    pp = pdf_sub.add_parser("apply-outline", help="Write the heading levels of the outline worker into the page files for the page workers.")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory written by extract (repeatable, one result block each)")

    pp = pdf_sub.add_parser("assemble", help="Join the fixed pages, tables and figures in page order into <STEM>.md in the batch directory.")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory written by extract (repeatable, one result block each)")

    pp = pdf_sub.add_parser("fallback", help="For a page worker blocked by the content filter: pre-fill its missing pages and write an edit-only prompt.")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory written by extract (repeatable, one result block each)")
    pp.add_argument("--worker", required=True, action="append", help="Name of the blocked worker as in the manifest, e.g. pages-21-25 (the n-th --worker goes with the n-th --batch-dir)")

    pp = pdf_sub.add_parser("sample", help="Open the next sample run: draw 10 percent new pages, write excerpts, the sampling prompt and one prompt per part for parallel workers.")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory written by extract (repeatable, one result block each)")

    pp = pdf_sub.add_parser("sample-report", help="Write the report of the open sample run: pages, findings, every correction before and after.")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory written by extract (repeatable, one result block each)")

    pp = pdf_sub.add_parser("sample-close", help="Close the open sample run: write the accepted corrections into <STEM>.md.")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory written by extract (repeatable, one result block each)")
    pp.add_argument("--reject", action="append", default=[], help="Sampled page whose correction is not applied, PAGE or BATCH_DIR:PAGE (repeatable)")

    pp = pdf_sub.add_parser("publish", help="After the sample loop ended: split long paragraphs and write <STEM>.md to the output directory.")
    pp.add_argument("--batch-dir", required=True, action="append", help="Directory written by extract (repeatable, one result block each)")
    pp.add_argument("--out-dir", required=True, help="Directory for the finished <STEM>.md")

    pp = pdf_sub.add_parser("stats", help="Conversion statistics from the conversion log.")
    pp.add_argument("--since", type=_iso_date, default=None, help="Only runs started on or after this date (YYYY-MM-DD)")

    return parser


def _iso_date(value: str) -> str:
    datetime.strptime(value, "%Y-%m-%d")
    return value


class NoHelpParser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, HELP_TEXT + "\n")

    def print_help(self, file=None):
        print(HELP_TEXT, file=file or sys.stderr)
        self.exit(2)


def _dispatch_search_web(args) -> None:
    result = asyncio.run(search_web_workflow(args.query, "en", None, None))
    print(result[0].text)


def _dispatch_search_engine_drilldown(args) -> None:
    key = cache_key(args.query, "en", None, None)
    hit = cache_read(key)
    cache_status = "hit"
    if hit is None:
        asyncio.run(search_web_workflow(args.query, "en", None, None))
        hit = cache_read(key)
        cache_status = "miss_then_searched" if hit is not None else "miss_then_search_failed"
    if hit is None:
        _log_drilldown(args.query, "en", args.engine, key, cache_status, False, [])
        print(f'# search_engine_drilldown: cache write failed for "{args.query}"')
        return
    pools = hit.get("pools", {})
    if args.engine not in pools:
        _log_drilldown(args.query, "en", args.engine, key, cache_status, False, [])
        avail = ", ".join(sorted(pools.keys())) or "(none)"
        print(f"Engine '{args.engine}' not in cached pools. Available: {avail}")
        return
    urls = [entry["url"] for entry in pools[args.engine]]
    _log_drilldown(args.query, "en", args.engine, key, cache_status, True, urls)
    print(format_engine_pool(pools[args.engine], args.engine, args.query))


def _log_drilldown(query, language, engine, search_key, cache_status, engine_in_pools, urls):
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    log_query({
        "record_type": "drilldown",
        "ts": ts,
        "query": query,
        "language": language,
        "engine": engine,
        "search_key": search_key,
        "cache_status": cache_status,
        "engine_in_pools": engine_in_pools,
        "result_count": len(urls),
        "urls": urls,
    })


def _dispatch_scrape_url_chromium(args) -> None:
    url = args.url
    if urlparse(url).path.lower().endswith(".pdf"):
        print(f"PDF must be downloaded by the user: {url}")
        return
    result = asyncio.run(scrape_url_chromium_workflow(url))
    print(result[0].text)


def _dispatch_discover_urls(args) -> None:
    result = asyncio.run(discover_urls_workflow(args.seed_url))
    log_discovery_record(args.seed_url, args.url_file, result)
    _write_discovery_output(result, args.url_file)


def _write_discovery_output(result, url_file: str) -> None:
    if not result.ok:
        print(f"discover_urls FAILED: {result.error}", file=sys.stderr)
        sys.exit(1)

    print(f"ok={result.ok} wall_s={result.wall_s:.1f}")
    print(f"failed_feeders: {result.failed_feeders}")
    print(f"dropped_malformed_urls: {result.dropped}")

    by_source = {}
    for u in result.urls:
        by_source[u.source] = by_source.get(u.source, 0) + 1
    scrape_urls = [u.url for u in result.urls]

    Path(url_file).write_text(("\n".join(scrape_urls) + "\n") if scrape_urls else "", encoding="utf-8")

    by_source_str = ", ".join(f"{k}={v}" for k, v in sorted(by_source.items()))
    print(f"total URLs: {len(result.urls)} (by source: {by_source_str})")
    print(f"url-file: {url_file} ({len(scrape_urls)} URLs written)")


def _dispatch_pdf(args) -> None:
    try:
        jobs = _pdf_jobs(args)
    except WorkflowError as error:
        print(f"pdf {args.pdf_cmd} FAILED ({error.failure_class}): {error}", file=sys.stderr)
        sys.exit(1)
    results = _run_pdf_jobs(jobs)
    for (batch_dir, _, _), (text, _) in zip(jobs, results):
        if batch_dir is not None:
            print(f"batch: {batch_dir}")
        print(text)
        print()
    if not all(ok for _, ok in results):
        sys.exit(1)


def _pdf_jobs(args) -> list[tuple[str | None, str, tuple]]:
    command = args.pdf_cmd
    if command == "stats":
        return [(None, command, (args.since,))]
    batch_dirs = args.batch_dir
    if command == "extract":
        return [(batch_dir, command, (pdf, batch_dir)) for pdf, batch_dir in _paired(args.pdf, batch_dirs, "--pdf")]
    if command == "fallback":
        return [(batch_dir, command, (batch_dir, worker)) for worker, batch_dir in _paired(args.worker, batch_dirs, "--worker")]
    if command == "sample-close":
        rejects = _rejects_by_batch(args.reject, batch_dirs)
        return [(batch_dir, command, (batch_dir, rejects[batch_dir])) for batch_dir in batch_dirs]
    if command == "publish":
        return [(batch_dir, command, (batch_dir, args.out_dir)) for batch_dir in batch_dirs]
    return [(batch_dir, command, (batch_dir,)) for batch_dir in batch_dirs]


def _paired(values: list[str], batch_dirs: list[str], flag: str) -> list[tuple[str, str]]:
    if len(values) != len(batch_dirs):
        raise WorkflowError("unpaired_flags", f"{len(values)} times {flag} but {len(batch_dirs)} times --batch-dir, each --batch-dir needs its own {flag}")
    return list(zip(values, batch_dirs))


def _rejects_by_batch(values: list[str], batch_dirs: list[str]) -> dict[str, list[int]]:
    rejects = {batch_dir: [] for batch_dir in batch_dirs}
    for value in values:
        target, _, page = value.rpartition(":")
        if not target and len(batch_dirs) > 1:
            raise WorkflowError("reject_batch_unclear", f"--reject {value} names no batch dir, with several batch dirs write BATCH_DIR:PAGE")
        matches = [batch_dir for batch_dir in batch_dirs if not target or Path(batch_dir).resolve() == Path(target).resolve()]
        if not matches or not page.isdigit():
            raise WorkflowError("reject_unknown_batch", f"--reject {value} does not name a page of one of the given batch dirs")
        rejects[matches[0]].append(int(page))
    return rejects


def _run_pdf_jobs(jobs: list[tuple[str | None, str, tuple]]) -> list[tuple[str, bool]]:
    if len(jobs) > 1 and jobs[0][1] == "extract":
        with ProcessPoolExecutor(max_workers=len(jobs)) as pool:
            return list(pool.map(_run_pdf_job, [command for _, command, _ in jobs], [values for _, _, values in jobs]))
    return [_run_pdf_job(command, values) for _, command, values in jobs]


def _run_pdf_job(command: str, values: tuple) -> tuple[str, bool]:
    try:
        report = PDF_WORKFLOWS[command](*values)
    except WorkflowError as error:
        return f"pdf {command} FAILED ({error.failure_class}): {error}", False
    return report.text, report.ok


def _dispatch_deep_dive_record(args) -> None:
    record = deep_dive_closing_workflow(
        args.domain, args.seed_url, args.collection, args.info_need, args.index_log,
    )
    print(json.dumps(record, ensure_ascii=False, indent=2))


def _dispatch_index_scrapes(args) -> None:
    result = index_scrapes_workflow(args.collection, args.urls)
    if not result.ok:
        print(f"index_scrapes FAILED: {result.error}", file=sys.stderr)
        sys.exit(1)
    for outcome in result.outcomes:
        print(_format_index_outcome(outcome))


def _format_index_outcome(outcome) -> str:
    if outcome.status == "indexed":
        return f"indexed: {outcome.url} -> {outcome.detail} ({outcome.byte_count} bytes)"
    if outcome.status == "no_sidecar":
        return f"no sidecar found: {outcome.url}"
    return f"failed: {outcome.url} ({outcome.detail})"


if __name__ == "__main__":
    main()
