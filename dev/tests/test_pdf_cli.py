# INFRASTRUCTURE
import importlib
import json
import sys

import pytest


# FUNCTIONS

@pytest.fixture
def parser(monkeypatch):
    monkeypatch.delitem(sys.modules, "cli", raising=False)
    module = importlib.import_module("cli")
    yield module.build_parser()
    sys.modules.pop("cli", None)


def parse(parser, monkeypatch, *argv):
    monkeypatch.setattr(sys, "argv", ["cli.py", "pdf", *argv])
    return parser.parse_args()


def test_pdf_subcommands_parse_their_flags(parser, monkeypatch):
    args = parse(parser, monkeypatch, "extract", "--pdf", "a.pdf", "--batch-dir", "/tmp/x", "--pdf", "b.pdf", "--batch-dir", "/tmp/y")
    assert (args.cmd, args.pdf_cmd, args.pdf, args.batch_dir) == ("pdf", "extract", ["a.pdf", "b.pdf"], ["/tmp/x", "/tmp/y"])
    for command in ("status", "apply-outline", "assemble", "sample", "sample-report"):
        args = parse(parser, monkeypatch, command, "--batch-dir", "/tmp/x", "--batch-dir", "/tmp/y")
        assert (args.pdf_cmd, args.batch_dir) == (command, ["/tmp/x", "/tmp/y"])
    args = parse(parser, monkeypatch, "fallback", "--batch-dir", "/tmp/x", "--worker", "pages-21-25")
    assert (args.pdf_cmd, args.worker) == ("fallback", ["pages-21-25"])
    assert parse(parser, monkeypatch, "sample-close", "--batch-dir", "/tmp/x").reject == []
    args = parse(parser, monkeypatch, "sample-close", "--batch-dir", "/tmp/x", "--reject", "17", "--reject", "/tmp/x:22")
    assert args.reject == ["17", "/tmp/x:22"]
    args = parse(parser, monkeypatch, "publish", "--batch-dir", "/tmp/x", "--out-dir", "/tmp/o")
    assert (args.pdf_cmd, args.out_dir) == ("publish", "/tmp/o")
    assert parse(parser, monkeypatch, "stats", "--since", "2026-10-01").since == "2026-10-01"


@pytest.mark.parametrize("argv", [
    ["split", "--pdf", "a.pdf", "--batch-dir", "/tmp/x"],
    ["split-spreads", "--pdf", "a.pdf", "--out", "/tmp/x.pdf"],
    ["resplit", "--batch-dir", "/tmp/x", "--piece", "51-100"],
    ["merge", "--batch-dir", "/tmp/x"],
])
def test_removed_pdf_subcommands_are_rejected(parser, monkeypatch, argv):
    with pytest.raises(SystemExit) as raised:
        parse(parser, monkeypatch, *argv)
    assert raised.value.code == 2


def test_pdf_stats_rejects_a_malformed_date(parser, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["cli.py", "pdf", "stats", "--since", "10/01/2026"])
    with pytest.raises(SystemExit) as raised:
        parser.parse_args()
    assert raised.value.code == 2


def run_cli(monkeypatch, *argv):
    module = importlib.import_module("cli")
    monkeypatch.setattr(sys, "argv", ["cli.py", "pdf", *argv])
    module._dispatch_pdf(module.build_parser().parse_args())


def status_batch(path, done):
    path.mkdir(parents=True)
    workers = [{"name": "pages-1-1", "prompt": "prompt_pages_1-1.md", "outputs": ["p1_fixed.md"]}]
    (path / "manifest.json").write_text(json.dumps({"workers": workers}))
    if done:
        (path / "p1_fixed.md").write_text("text\n")
    return str(path)


def test_one_call_serves_several_batch_dirs_with_one_block_each(tmp_path, monkeypatch, capsys):
    first, second = status_batch(tmp_path / "a", True), status_batch(tmp_path / "b", False)
    run_cli(monkeypatch, "status", "--batch-dir", first, "--batch-dir", second)
    assert capsys.readouterr().out == (
        f"batch: {first}\nworkers complete: 1 of 1\n  pages-1-1: complete\n\n"
        f"batch: {second}\nworkers complete: 0 of 1\n  pages-1-1: incomplete (missing: p1_fixed.md)\n\n"
    )


def test_a_failing_batch_does_not_stop_the_other_blocks_and_sets_the_exit_code(tmp_path, monkeypatch, capsys):
    good = status_batch(tmp_path / "a", True)
    with pytest.raises(SystemExit) as raised:
        run_cli(monkeypatch, "status", "--batch-dir", str(tmp_path / "missing"), "--batch-dir", good)
    assert raised.value.code == 1
    out = capsys.readouterr().out
    assert "pdf status FAILED (manifest_missing)" in out and f"batch: {good}\nworkers complete: 1 of 1" in out


def test_a_reject_names_its_batch_dir_when_several_are_given():
    module = importlib.import_module("cli")
    assert module._rejects_by_batch(["17", "22"], ["/tmp/x"]) == {"/tmp/x": [17, 22]}
    assert module._rejects_by_batch(["/tmp/y:9"], ["/tmp/x", "/tmp/y"]) == {"/tmp/x": [], "/tmp/y": [9]}
    with pytest.raises(module.WorkflowError) as raised:
        module._rejects_by_batch(["17"], ["/tmp/x", "/tmp/y"])
    assert raised.value.failure_class == "reject_batch_unclear"
