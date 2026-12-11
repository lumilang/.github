#!/usr/bin/env python3
"""red_run_report - say on an issue that a workflow run nobody watches did not succeed. Standard library only.

    python3 red_run_report.py [--log FILE] [--dry-run]

Reads GITHUB_REPOSITORY, GITHUB_REPOSITORY_OWNER, GITHUB_WORKFLOW, GITHUB_EVENT_NAME, GITHUB_RUN_ID, GITHUB_SHA,
GH_TOKEN and NEEDS_JSON (the calling job's `needs` context). It comments on the open issue labelled
ci-red-<workflow>, else opens "The <workflow> workflow did not succeed", assigned to the repository owner so somebody
is notified, and quotes the end of --log, which outlives the run's logs. --dry-run prints and writes nothing.
"""
import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

LOG_TAIL = 60000   # an issue body holds 65,536 characters


def api(path, data=None):
    request = urllib.request.Request(
        "https://api.github.com" + path, data=json.dumps(data).encode() if data else None,
        headers={"Authorization": "token " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json",
                 "User-Agent": "red-run-report"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read() or b"null")


def file_issue(title, label, text, dry_run, call=api):
    """Comment on the open issue labelled `label`, else open `title`; assigned to the repository owner."""
    if dry_run:
        print("%s [%s]\n%s" % (title, label, text))
        return
    repository, owner = os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_REPOSITORY_OWNER"]
    open_issues = call("/repos/%s/issues?state=open&labels=%s" % (repository, label))
    if open_issues:
        number = open_issues[0]["number"]
        if owner not in [who["login"] for who in open_issues[0].get("assignees") or []]:
            call("/repos/%s/issues/%s/assignees" % (repository, number), {"assignees": [owner]})
        call("/repos/%s/issues/%s/comments" % (repository, number), {"body": text})
    else:
        call("/repos/%s/issues" % repository, {"title": title, "body": text, "labels": [label], "assignees": [owner]})


def label_for(prefix, name):
    return prefix + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def report(log, dry_run, call=api):
    name = os.environ["GITHUB_WORKFLOW"]
    needs = json.loads(os.environ["NEEDS_JSON"])
    outcomes = ", ".join("%s: %s" % (job, outcome.get("result")) for job, outcome in sorted(needs.items()))
    run_url = "https://github.com/%s/actions/runs/%s" % (os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_RUN_ID"])
    lines = ["The %s run of %s did not succeed (%s)." % (os.environ["GITHUB_EVENT_NAME"], name, outcomes),
             "Run: %s at %s" % (run_url, os.environ["GITHUB_SHA"][:10])]
    if log and Path(log).is_file():   # a job that died early left none
        lines += ["", "~~~~", Path(log).read_text(errors="replace")[-LOG_TAIL:], "~~~~"]
    file_issue("The %s workflow did not succeed" % name, label_for("ci-red-", name), "\n".join(lines), dry_run, call)
    return 0


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--log", help="a file whose end the issue quotes")
    parser.add_argument("--dry-run", action="store_true")
    arguments = parser.parse_args(argv)
    return report(arguments.log, arguments.dry_run)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
