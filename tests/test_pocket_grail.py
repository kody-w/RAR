"""The pocket-grail plugin stays pinned, listed, and careful about what it touches. Offline: nothing is hatched."""

import hashlib
import importlib.util
import json
import re
from argparse import Namespace
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "tools" / "pocket-grail"


@pytest.fixture
def pocket(tmp_path, monkeypatch):
    monkeypatch.setenv("POCKET_GRAIL_HOME", str(tmp_path / "nest"))
    spec = importlib.util.spec_from_file_location("pocket", PLUGIN / "skills/hatch/scripts/pocket.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_marketplace_lists_the_plugin_at_its_own_version():
    listed = {p["name"]: p for p in json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"]}
    manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
    assert listed["pocket-grail"]["version"] == manifest["version"]
    assert (ROOT / listed["pocket-grail"]["source"]).resolve() == PLUGIN


def test_kernel_is_commit_pinned_and_is_one_own_ai_was_proven_on(pocket):
    for url in (pocket.KERNEL, pocket.OWN_AI):
        assert re.search(r"/[0-9a-f]{40}/", url)
    layer = (ROOT / "stacks/grail-layers/own_ai.py").read_text(encoding="utf-8")
    assert pocket.FILES["brainstem.py"] in layer.split("PROVEN_GRAIL", 1)[1].split("}", 1)[0]


def test_a_download_that_does_not_match_its_pin_is_refused(pocket, tmp_path):
    source = tmp_path / "file"
    source.write_bytes(b"changed")
    good = hashlib.sha256(b"changed").hexdigest()
    assert pocket.fetch(source.as_uri(), good) == b"changed"
    with pytest.raises(pocket.Stop, match="pinned fingerprint"):
        pocket.fetch(source.as_uri(), "0" * 64)


def test_fresh_never_erases_a_folder_it_did_not_make(pocket, monkeypatch):
    monkeypatch.setattr(pocket.shutil, "which", lambda name: "/usr/bin/true")
    pocket.NEST.mkdir()
    (pocket.NEST / "mine.txt").write_text("keep")
    with pytest.raises(pocket.Stop, match="something else"):
        pocket.hatch(Namespace(fresh=True, model="haiku", port=None))
    assert (pocket.NEST / "mine.txt").read_text() == "keep"


def test_judging_a_scenario_turn(pocket):
    ran = {"response": "Done", "agent_logs": "[Trainer] Logged 8/10"}
    quiet = {"response": "Paris", "agent_logs": ""}
    assert pocket.judge({"agent": "Trainer", "log": "logged 8/10", "reply": "done"}, ran) == []
    assert pocket.judge({"agent": None}, quiet) == []
    assert pocket.judge({"agent": None}, ran) and pocket.judge({"agent": "Trainer"}, quiet)
    assert pocket.judge({"reply": "."}, {"error": "down"}) == ["error: down"]


def test_the_example_scenarios_are_valid_and_a_turn_without_a_check_is_not(pocket, tmp_path):
    assert pocket.scenarios(PLUGIN / "skills/hatch/examples/articulation_trainer.json")
    bad = tmp_path / "bad.json"
    bad.write_text('[{"name": "x", "turns": [{"say": "hi"}]}]')
    with pytest.raises(pocket.Stop, match="at least one check"):
        pocket.scenarios(bad)


def test_take_copies_an_agent_out_of_the_nest(pocket, tmp_path):
    held = pocket.NEST / "grail" / "agents"
    held.mkdir(parents=True)
    (held / "my_agent.py").write_text("SAVED = [1]")
    pocket.take(Namespace(agent="my_agent.py", folder=str(tmp_path / "out")))
    assert (tmp_path / "out/my_agent.py").read_text() == "SAVED = [1]"
    with pytest.raises(pocket.Stop, match="my_agent.py"):
        pocket.take(Namespace(agent="other_agent.py", folder=str(tmp_path / "out")))


def test_a_chat_goes_out_as_a_grail_transcript_and_comes_back(pocket, tmp_path, monkeypatch, capsys):
    grail = pocket.NEST / "grail"
    (grail / "agents").mkdir(parents=True)
    (pocket.NEST / "chats").mkdir()
    (grail / "VERSION").write_text("0.6.16\n")
    (grail / "agents" / "my_agent.py").write_text("SAVED = [1]")
    (grail / "agents" / "manage_memory_agent.py").write_text("stock")
    pocket.MARK.write_text("{}")
    sent = []

    def answer(path, data):
        sent.append(data)
        return {"response": "Logged \u00e9", "session_id": data["session_id"], "model": "own-ai", "agent_logs": "[Trainer] ok"}

    monkeypatch.setattr(pocket, "call", answer)
    pocket.ask(Namespace(text="8 of 10", chat="main", new=False, json=False))
    pocket.export(Namespace(folder=str(tmp_path / "out"), chat="main"))
    [file] = (tmp_path / "out").glob("brainstem-chat-*.json")
    data = json.loads(file.read_text(encoding="utf-8"))
    assert list(data) == ["exported_at", "session_id", "brainstem_version", "model", "turns"]
    assert [t["role"] for t in data["turns"]] == ["user", "assistant"]
    assert data["turns"][1]["agent_logs"] == "[Trainer] ok" and data["brainstem_version"] == "0.6.16"
    assert [p.name for p in (tmp_path / "out/agents").iterdir()] == ["my_agent.py"]

    pocket.bring(Namespace(file=str(file), chat="back", new=False))
    pocket.ask(Namespace(text="again", chat="back", new=False, json=False))
    assert sent[1]["session_id"] == sent[0]["session_id"]
    assert [m["content"] for m in sent[1]["conversation_history"]] == ["8 of 10", "Logged \u00e9"]
    with pytest.raises(pocket.Stop, match="already a chat"):
        pocket.bring(Namespace(file=str(file), chat="back", new=False))


@pytest.mark.parametrize("turns", [[], [{"role": "system", "content": "x"}], [{"role": "user"}], "no"])
def test_a_transcript_the_grail_would_refuse_is_refused(pocket, turns):
    with pytest.raises(pocket.Stop):
        pocket.transcript({"turns": turns})
