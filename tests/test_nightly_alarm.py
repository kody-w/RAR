"""A fault that lasts ten nights is one open issue, and it closes itself."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import nightly_alarm as alarm

WORKFLOW = (ROOT / ".github" / "workflows" / "nightly.yml").read_text()


def night(issues, **outcomes):
    """Play one night on a made-up list of open issues."""
    done = alarm.plan({k: {"outcome": v} for k, v in outcomes.items()}, issues)
    for what, step, number in done:
        if what == "open":
            issues.append({"number": 100 + len(issues), "title": alarm.title(step)})
        elif what == "close":
            issues[:] = [i for i in issues if i["number"] != number]
    return [(what, step) for what, step, _ in done]


def test_two_faults_are_two_alarms_and_the_mended_one_closes():
    issues = [{"number": 7, "title": "🔴 Nightly health check failed — 2026-12-24"}]
    assert night(issues, tests="failure", scan_budget="success", security="skipped") == [("open", "tests")]
    assert night(issues, tests="failure", scan_budget="failure") == [("again", "tests"), ("open", "scan_budget")]
    assert len(issues) == 3
    assert night(issues, tests="success", scan_budget="skipped") == [("close", "tests")]
    assert [i["title"] for i in issues[1:]] == [alarm.title("scan_budget")]
    assert night(issues, tests="success", scan_budget="cancelled") == []


def test_the_output_stays_readable():
    text = alarm.tail("x" * 9000 + "\nFAILED tests/test_a.py\n```\n")
    assert "FAILED tests/test_a.py" in text and "```" not in text and len(text) < 400


def test_every_check_of_the_night_has_an_alarm():
    steps = re.split(r"^      - ", WORKFLOW.split("    steps:\n")[1], flags=re.M)[1:]
    checks = [s for s in steps if re.search(r"^        run: ", s, re.M) and not re.match(r"name: (Install test deps|Snapshot|One alarm)", s)]
    assert [re.search(r"^        id: (\w+)$", s, re.M).group(1) for s in checks] == list(alarm.CHECKS)
    last = steps[-1]
    assert "STEPS: ${{ toJSON(steps) }}" in last and "if: ${{ !cancelled() }}" in last and "nightly_alarm.py" in last
