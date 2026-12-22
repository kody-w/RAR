"""The pocket-grail plugin stays pinned, listed, and careful about what it touches. Offline: nothing is hatched."""

import hashlib
import importlib.util
import json
import re
from argparse import Namespace
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "pocket-grail"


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
