"""One changed agent adds a few rows to the lists RAR keeps, not a new copy of each list."""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.static_api import publish_list, read_rows, whole_list
from tests.test_static_api_check import checkout  # noqa: F401

ROOT = Path(__file__).resolve().parent.parent
ENTRY = re.compile(r"^    \{\n.*?^    \},\n", re.M | re.S)   # an agent or a skill, the way the served lists write it


@pytest.fixture
def rar(checkout):  # noqa: F811
    for name in ("build_registry.py", "scripts/build_front_page.py", "state/aggregated.json", "api/v1/index.json"):
        shutil.copyfile(ROOT / name, checkout / name)
    return checkout


def run(root):
    """What build_registry.py does once it has read the agents. It ends at the first step that fails."""
    for step in (["scripts/build_static_api.py"], ["scripts/build_front_page.py"], ["-c", "import build_registry as b; b.keep_lists()"]):
        result = subprocess.run([sys.executable, *step], cwd=root, capture_output=True, text=True,
                                env={**os.environ, "SOURCE_DATE_EPOCH": "0"})
        if result.returncode:
            break
    return result


def build(root):
    result = run(root)
    assert result.returncode == 0, result.stdout + result.stderr
    return {path: path.read_bytes() for path in root.rglob("*.json")}


def change_one_agent(root):
    path = root / "registry.json"
    registry = json.loads(path.read_text(encoding="utf-8"))
    agent = registry["agents"][len(registry["agents"]) // 2]
    agent.update(version="9.9.9", description=f"{agent['description']} Better now.")
    path.write_text(json.dumps(registry, indent=2), encoding="utf-8")


def test_a_changed_agent_adds_a_few_rows_and_every_list_comes_back(rar):
    was = build(rar)
    change_one_agent(rar)
    now = build(rar)
    kept, status = rar / "versions", json.loads(now[rar / "api/v1/status.json"])
    whole = {rar / endpoint["version_path"] for endpoint in status["endpoints"]}
    new = {path: len(content) for path, content in now.items() if kept in path.parents and path not in {*was, *whole}}
    assert new and sum(new.values()) < 100_000, new
    shelves = {f"{shelf.parent.relative_to(kept)}.json": shelf for shelf in kept.rglob("rows")}
    assert {"registry.json", "api/v1/cards.json", "api/v1/index.json", "api/v1/skills.json"} <= shelves.keys()
    assert was[rar / "registry.json"] != now[rar / "registry.json"]
    for name, shelf in shelves.items():
        assert {whole_list(copy) for copy in shelf.glob("*.json")} == {was[rar / name], now[rar / name]}
    assert not (kept / "api/v1/front").exists()   # the ranking of one day, and every row in it ages overnight


@pytest.mark.parametrize("served", ["registry", "api/v1/index", "api/v1/skills"])
@pytest.mark.parametrize("change", ["changed", "added", "removed"])
def test_a_list_adds_a_few_rows_whatever_happens_to_an_entry(tmp_path, served, change):
    before = (ROOT / f"{served}.json").read_text(encoding="utf-8")
    entries = ENTRY.findall(before)
    entry = entries[len(entries) // 2]
    other = entry.replace("a", "b", 1)
    after = before.replace(entry, {"changed": other, "added": entry + other, "removed": ""}[change], 1)
    copies = [tmp_path / publish_list(served, ".json", text.encode("utf-8"), tmp_path)["path"] for text in (before, after)]
    assert [whole_list(copy).decode("utf-8") for copy in copies] == [before, after] and before != after
    assert copies[1].stat().st_size < 2 * len(entry) + 10_000


def test_a_list_ten_times_as_long_adds_no_more(tmp_path):
    rows = [f'    "@test/agent_{n}": "1.0.0",\n' for n in range(5_000)]
    for version in ("1.0.0", "1.0.1"):
        rows[2_500] = f'    "@test/agent_2500": "{version}",\n'
        content = "".join(["{\n", *rows, "}\n"]).encode("utf-8")
        copy = tmp_path / publish_list("long", ".json", content, tmp_path)["path"]
        assert whole_list(copy) == content
    assert copy.stat().st_size < 5_000


@pytest.mark.parametrize("served", ["registry", "api/v1/cards"])
def test_the_build_stops_when_a_kept_row_is_gone_or_changed(rar, served):
    build(rar)
    first, = (rar / "versions" / served / "rows").glob("*.json")
    change_one_agent(rar)
    build(rar)
    content = first.read_bytes()
    first.unlink()
    result = run(rar)
    assert result.returncode and "kept rows are gone" in result.stderr
    first.write_bytes(content.replace(b"a", b"b", 1))
    result = run(rar)
    assert result.returncode and "a kept list was changed" in result.stderr
    first.write_bytes(content)
    build(rar)


def test_what_is_small_or_one_long_line_is_kept_whole(tmp_path):
    for content in (b"{}\n", b'{"picture": "' + b"x" * 60_000 + b'"}\n'):
        assert (tmp_path / publish_list("item", ".json", content, tmp_path)["path"]).read_bytes() == content


def test_no_row_that_rar_names_is_missing():
    for shelf in [ROOT / "versions/registry/rows", *(ROOT / "versions/api").rglob("rows")]:
        read_rows(shelf)


@pytest.mark.parametrize("address", ["versions/registry/03428b3e48ba.json", "versions/registry/34a7479dbc6a.json"])
def test_an_old_list_still_opens_at_its_address(address):   # one of November 2026, one of December
    content = (ROOT / address).read_bytes()
    assert hashlib.sha256(content).hexdigest()[:12] == Path(address).stem
    assert json.loads(content)["agents"]
