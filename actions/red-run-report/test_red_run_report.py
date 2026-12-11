#!/usr/bin/env python3
"""The report opens one issue, then comments on it, gives it back its owner, and quotes the log's end."""
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import red_run_report  # noqa: E402

OWNER = "owner"
os.environ.update(GITHUB_REPOSITORY="org/repo", GITHUB_REPOSITORY_OWNER=OWNER, GITHUB_WORKFLOW="Nightly fuzz",
                  GITHUB_EVENT_NAME="schedule", GITHUB_RUN_ID="42", GITHUB_SHA="0123456789abcdef",
                  NEEDS_JSON='{"fuzz": {"result": "failure"}}')


def run(open_issues, log=None):
    writes = []

    def call(path, data=None):
        if data is None:
            return open_issues
        writes.append((path, data))
        return None
    code = red_run_report.report(log, False, call)
    return code, writes


def test_opens_an_issue_when_none_is_open():
    code, writes = run([])
    assert code == 0 and len(writes) == 1
    path, data = writes[0]
    assert path == "/repos/org/repo/issues" and data["labels"] == ["ci-red-nightly-fuzz"] and data["assignees"] == [OWNER]
    assert data["title"] == "The Nightly fuzz workflow did not succeed"
    assert "fuzz: failure" in data["body"] and "/actions/runs/42 at 0123456789" in data["body"]


def test_comments_on_the_open_issue():
    code, writes = run([{"number": 9, "assignees": [{"login": OWNER}]}])
    assert code == 0 and [path for path, _ in writes] == ["/repos/org/repo/issues/9/comments"]


def test_gives_an_unassigned_issue_its_owner_back():
    _, writes = run([{"number": 9, "assignees": []}])
    assert [path for path, _ in writes] == ["/repos/org/repo/issues/9/assignees", "/repos/org/repo/issues/9/comments"]


def test_quotes_the_end_of_the_log_and_skips_a_missing_one():
    with tempfile.TemporaryDirectory() as scratch:
        log = Path(scratch) / "fuzz.log"
        log.write_text("x" * (red_run_report.LOG_TAIL + 10) + "THE END")
        _, writes = run([], log)
        assert writes[0][1]["body"].count("THE END") == 1 and len(writes[0][1]["body"]) < 65536
        _, writes = run([], Path(scratch) / "none.log")
        assert "~~~~" not in writes[0][1]["body"]


if __name__ == "__main__":
    tests = [value for name, value in sorted(globals().items()) if name.startswith("test_")]
    for test in tests:
        test()
    print("red_run_report: %d tests passed" % len(tests))
