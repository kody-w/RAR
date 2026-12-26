#!/usr/bin/env python3
"""One alarm for each nightly check that fails, not one for each night.

A step that fails opens an issue, or writes into the one that is open for it.
A step that is good again closes its issue. A step that didn't run says nothing.

    STEPS='{"tests": {"outcome": "failure"}}' python scripts/nightly_alarm.py output.txt
"""
import json
import os
import subprocess
import sys
from pathlib import Path

LABEL = "nightly-failure"
# The id of a step in nightly.yml, and how its alarm calls it.
CHECKS = {
    "tests": "the test suite",
    "first_publish": "a new agent's first publish",
    "rebuild": "building the registry",
    "in_sync": "the committed registry matches the agents",
    "hashes": "the agents' fingerprints",
    "security": "the security scan",
    "scan_budget": "the RAPP/1 scan budget",
}


def title(step):
    return f"🔴 Nightly check fails: {CHECKS[step]}"


def plan(steps, issues):
    """What to do: [("open", step, None) | ("again" | "close", step, issue number)]."""
    there = {i["title"]: i["number"] for i in sorted(issues, key=lambda i: -i["number"])}
    todo = []
    for step in CHECKS:
        outcome, number = steps.get(step, {}).get("outcome"), there.get(title(step))
        if outcome == "failure":
            todo.append(("again" if number else "open", step, number))
        elif outcome == "success" and number:
            todo.append(("close", step, number))
    return todo


def tail(text, most=2000):
    """The end of the output, with no line so long that it is all one sees."""
    lines = [x if len(x) <= 300 else x[:300] + " …" for x in text.replace("```", "'''").splitlines()]
    return "\n".join(lines)[-most:]


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def main(output):
    issues = json.loads(gh("issue", "list", "--label", LABEL, "--state", "open", "--limit", "200", "--json", "number,title"))
    run = f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
    text = Path(output).read_text(encoding="utf-8", errors="replace") if Path(output).is_file() else ""
    for what, step, number in plan(json.loads(os.environ["STEPS"]), issues):
        if what == "close":
            gh("issue", "close", str(number), "--comment", f"Good again: {run}")
        else:
            body = f"{run}\n\nThe end of the output:\n\n```\n{tail(text) or 'There is none.'}\n```"
            if what == "again":
                gh("issue", "comment", str(number), "--body", "Fails again: " + body)
            else:
                gh("issue", "create", "--title", title(step), "--label", LABEL, "--label", "automated",
                   "--body", f"This closes by itself on the first night it is good again.\n\n{body}")
        print(what, step, number or "")


if __name__ == "__main__":
    main(sys.argv[1])
