# INFRASTRUCTURE
import importlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCHES_DIR = HERE / "batches"
JUDGEMENTS_FILE = HERE / "join_regression_judgements.json"
REPORT_FILE = HERE / "md" / "join_regression.md"
CONTEXT_CHARS = 90
TRACE_FLAG = "--trace"


# ORCHESTRATOR
def join_regression_workflow(argv: list[str]) -> None:
    if argv and argv[0] == TRACE_FLAG:
        print(json.dumps(trace_joins(argv[1], Path(argv[2]))))
        return
    old_root, new_root = argv[0], argv[1]
    batches = sorted(path for path in BATCHES_DIR.iterdir() if path.is_dir())
    results = [(batch.name, run_trace(old_root, batch), run_trace(new_root, batch)) for batch in batches]
    write_report(render_report(old_root, new_root, results, load_judgements()))


# FUNCTIONS
def trace_joins(code_root: str, batch: Path) -> list[dict]:
    sys.path.insert(0, code_root)
    assemble = importlib.import_module("src.pdf.assemble")
    coverage = importlib.import_module("src.pdf.coverage")
    manifest = json.loads((batch / "manifest.json").read_text(encoding="utf-8"))
    pages = [
        assemble.paragraphs_of((batch / "pages" / f"p{number}_fixed.md").read_text(encoding="utf-8"))
        for number in range(1, manifest["pages"] + 1)
    ]
    records = []
    original = assemble.planned_joins

    def recording(pages_, number, targets, found):
        planned = original(pages_, number, targets, found)
        for (kind, position), (page_index, paragraph_index) in planned:
            records.append({
                "head_page": number, "tail_page": page_index + 1, "kind": kind,
                "head": pages_[number - 1][position], "tail": pages_[page_index][paragraph_index],
            })
        return planned

    assemble.planned_joins = recording
    assemble.join_pages(pages, {coverage.normalized(span) for span in manifest.get("running", [])})
    return records


def run_trace(code_root: str, batch: Path) -> list[dict]:
    completed = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), TRACE_FLAG, code_root, str(batch)],
        capture_output=True, text=True, check=True,
    )
    return json.loads(completed.stdout)


def load_judgements() -> dict:
    if not JUDGEMENTS_FILE.is_file():
        return {}
    return json.loads(JUDGEMENTS_FILE.read_text(encoding="utf-8"))


def join_key(join: dict) -> str:
    return f"{join['head_page']}->{join['tail_page']} {flat(join['tail'])[:40]}"


def flat(text: str) -> str:
    return text.replace("\n", " / ")


def render_report(old_root: str, new_root: str, results: list[tuple[str, list[dict], list[dict]]], judgements: dict) -> str:
    lines = [
        "# Page join regression",
        "",
        f"Old code: `{old_root}`. New code: `{new_root}`. Batches: `{BATCHES_DIR.relative_to(HERE)}/`.",
        "Each join: head page -> tail page (kind), the end of the head paragraph and the start of the tail paragraph.",
        "Judgements come from the page images and are kept in `join_regression_judgements.json`.",
        "",
        "| Batch | Joins old | Joins new | Removed | Added |",
        "|---|---|---|---|---|",
    ]
    sections = []
    for name, old, new in results:
        old_keys, new_keys = [join_key(join) for join in old], [join_key(join) for join in new]
        removed = [join for join in old if join_key(join) not in new_keys]
        added = [join for join in new if join_key(join) not in old_keys]
        kept = [join for join in new if join_key(join) in old_keys]
        lines.append(f"| {name} | {len(old)} | {len(new)} | {len(removed)} | {len(added)} |")
        sections += [f"## {name}", ""]
        for title, joins in (("Removed by the new code", removed), ("Added by the new code", added), ("Unchanged", kept)):
            sections += [f"### {title}: {len(joins)}", ""]
            sections += [entry for join in joins for entry in describe(join, judgements.get(name, {}))]
            sections.append("")
    return "\n".join(lines + [""] + sections) + "\n"


def describe(join: dict, judged: dict) -> list[str]:
    key = join_key(join)
    return [
        f"- `{join['head_page']}->{join['tail_page']}({join['kind']})`" + (f" — {judged[key]}" if key in judged else ""),
        f"  - head: `...{flat(join['head'])[-CONTEXT_CHARS:]}`",
        f"  - tail: `{flat(join['tail'])[:CONTEXT_CHARS]}...`",
    ]


def write_report(text: str) -> None:
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    join_regression_workflow(sys.argv[1:])
