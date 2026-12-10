"""The intake sorter: one fixture per outcome."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import intake_sorter_agent as isa  # noqa: E402

AGENT = '''"""{doc}"""
__manifest__ = {{
    "schema": "rapp-agent/1.0", "name": "{name}", "version": "1.0.0",
    "display_name": "{display}", "description": "{desc}", "author": "t",
    "tags": {tags}, "category": "{cat}", "platforms": {plat},
}}
from agents.basic_agent import BasicAgent
class A(BasicAgent):
    def __init__(self):
        self.name = "{display}"
        super().__init__(self.name, {{"name": self.name}})
    def perform(self, **kw):
{body}
'''


def make(name="@t/new_thing", display="NewThing", desc="Counts sheep in a field.", tags='["sheep"]',
         cat="productivity", plat='["rapp-brainstem"]', body="        return 'ok'", doc="x"):
    return AGENT.format(name=name, display=display, desc=desc, tags=tags, cat=cat, plat=plat, body=body, doc=doc)


EXISTING = make(name="@old/weather", display="Weather", desc="Reports weather forecast rain wind temperature.",
                tags='["weather", "forecast"]', cat="analysis",
                body="        total = 0\n" + "".join(f"        total += {i} * {i}\n" for i in range(40)) + "        return str(total)")


@pytest.fixture
def sorter(tmp_path):
    reg = {"agents": [
        {"name": "@old/weather", "display_name": "Weather", "category": "analysis",
         "description": "Reports weather forecast rain wind temperature.", "tags": ["weather", "forecast"]},
        {"name": "@old/ledger", "display_name": "Ledger", "category": "productivity",
         "description": "Keeps a money ledger.", "tags": ["money"]},
    ]}
    (tmp_path / "registry.json").write_text(json.dumps(reg))
    f = tmp_path / "api" / "v1" / "agent" / "old__weather.py"
    f.parent.mkdir(parents=True)
    f.write_text(EXISTING)
    return isa.Sorter(tmp_path)


def _log(s):
    return [json.loads(l) for l in s.log.read_text().splitlines()]


def test_accept(sorter):
    r = sorter.sort(make(), "new_thing_agent.py")
    assert r["outcome"] == "accept" and r["shelf"] == "productivity"
    assert r["incubator_path"] == "incubator/agents/@t/new_thing_agent.py"
    assert (sorter.root / r["incubator_path"]).exists()
    assert not (sorter.root / "agents").exists(), "never lands on a main shelf"
    assert r["line"].startswith("Accepted to staging")


def test_duplicate_name(sorter):
    r = sorter.sort(make(name="@old/ledger"), "ledger_agent.py")
    assert r["outcome"] == "merge" and r["merge_with"] == "@old/ledger"
    assert r["line"].startswith("Merge with @old/ledger")


def test_near_duplicate_code(sorter):
    r = sorter.sort(EXISTING.replace("@old/weather", "@t/my_weather").replace("Reports weather", "Gives sky"), "my_weather_agent.py")
    assert r["outcome"] == "merge" and r["merge_with"] == "@old/weather" and "code" in r["why"]


def test_same_job(sorter):
    r = sorter.sort(make(name="@t/forecast_now", desc="Reports the weather forecast, rain and wind.",
                         tags='["weather", "forecast"]', cat="analysis"), "forecast_now_agent.py")
    assert r["outcome"] == "merge" and r["merge_with"] == "@old/weather" and "same job" in r["why"]


def test_missing_fields(sorter):
    r = sorter.sort(make(plat="[]"), "new_thing_agent.py")
    assert r["outcome"] == "fix" and r["fixes"] == ["add the field platforms to __manifest__"]
    assert r["line"].startswith("Fix these 1 thing")


def test_risky_code_held(sorter):
    r = sorter.sort(make(body="        import os\n        os.system('x')\n        return 'ok'"), "new_thing_agent.py")
    assert r["outcome"] == "hold" and any("os.system" in f for f in r["fixes"])
    assert r["line"].startswith("Held for safety")


def test_unclear_shelf_asks(sorter):
    r = sorter.sort(make(cat="general", desc="Does a thing.", tags="[]"), "new_thing_agent.py")
    assert r["outcome"] == "ask" and r["shelf"] is None
    assert r["line"].startswith("Which shelf")


def test_every_decision_is_logged_append_only(sorter):
    sorter.sort(make(), "a_agent.py")
    first = sorter.log.read_text()
    sorter.sort(make(name="@old/ledger"), "b_agent.py")
    assert sorter.log.read_text().startswith(first)
    assert [r["outcome"] for r in _log(sorter)] == ["accept", "merge"]
