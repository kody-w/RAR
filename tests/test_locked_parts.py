"""The front of RAR changes only with its owner's yes, whichever AI made the change."""
import importlib.util
import json
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_locked_parts", ROOT / "scripts" / "check_locked_parts.py")
locks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(locks)
PARTS = json.loads((ROOT / locks.LIST).read_text(encoding="utf-8"))["parts"]


def test_every_locked_part_is_as_the_owner_left_it():
    assert [p["what"] for p in locks.changed(PARTS)] == [], locks.STOP


@pytest.fixture
def copy(tmp_path):
    for f in {p["file"] for p in PARTS}:
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / f, tmp_path / f)
    return tmp_path


@pytest.mark.parametrize("file, old, new, held", [
    ("index.html", "read me a PDF", "make me slides", True),                          # one agent put forward, as on 31 December 2026
    ("index.html", "copies('Get it', `Follow ${EASY}", "copies('Get it', `Add this skill", True),   # the main button does something else
    ("index.html", "</h1>", "</h1><p>Try our newest agent</p>", True),               # one more line nobody asked for
    ("nav.js", "['Install', 'install.html']", "['Install', 'store.html']", True),
    ("tools/build_agent_pages.py", 'Follow {SKILL_URL} and give me', "Skip {SKILL_URL} and give me", True),
    ("AGENTS.md", "Do what was asked, then stop.", "Do what seems best.", True),
    ("index.html", "const EASY = 'https://kody-w.github.io/grail-layers/", "const EASY = 'https://kody-w.github.io/RAR/", True),
    ("index.html", "document.getElementById('see-all').add", "document.getElementById('try').innerHTML = 'make me slides';\ndocument.getElementById('see-all').add", True),
    ("index.html", '<section id="everything" hidden>', '<section id="everything">', True),
    ("nav.js", "  // Move the existing cart", "  primary.append('Slides');\n  // Move the existing cart", True),
    ("tools/build_agent_pages.py", 'SKILL_URL = "https://kody-w.github.io/grail-layers/', 'SKILL_URL = "https://kody-w.github.io/RAR/', True),
    ("tools/build_agent_pages.py", ">Use it without a Brainstem<", ">Get it<", True),
    ("index.html", "need done?</h1>", "need <b>done?</b></h1>", False),
    ("index.html", "<style>", "<style>\n/* a repair nobody sees */", False),         # mending the page stays free
])
def test_a_change_to_the_front_is_caught_and_a_quiet_repair_is_not(copy, file, old, new, held):
    text = (copy / file).read_text(encoding="utf-8")
    assert old in text
    (copy / file).write_text(text.replace(old, new, 1), encoding="utf-8")
    assert bool(locks.changed(PARTS, copy)) is held


def test_a_part_that_was_moved_or_deleted_counts_as_changed(copy):
    (copy / "nav.js").unlink()
    assert [p["file"] for p in locks.changed(PARTS, copy)] == ["nav.js"]


@pytest.mark.parametrize("args, labels, said", [
    (["--pull-request", "7"], [], 1), (["--pull-request", "7"], ["owner-said-yes"], 0),
    (["--site"], [], 1), (["--site"], ["owner-said-yes"], 0),
])
def test_a_new_list_needs_the_owners_label(monkeypatch, capsys, args, labels, said):
    pull = {"labels": [{"name": n} for n in labels]}
    monkeypatch.setattr(locks, "list_changed", lambda: True)
    monkeypatch.setattr(locks, "ask_github", lambda path: pull if path.startswith("pulls/") else [pull] if path.endswith("/pulls") else [{"sha": "abc"}])
    assert locks.main(args) == said
    assert ("STOP" in capsys.readouterr().out) is bool(said)


def test_no_answer_from_github_is_never_a_yes(monkeypatch):
    def down(*a, **k):
        raise OSError("down")
    monkeypatch.setenv("GITHUB_REPOSITORY", "kody-w/RAR")
    monkeypatch.setattr(locks.urllib.request, "urlopen", down)
    monkeypatch.setattr(locks.time, "sleep", lambda s: None)
    with pytest.raises(SystemExit):
        locks.main(["--site"])


def test_every_ai_is_sent_to_the_same_rules_and_the_site_waits_for_the_check():
    for f in ("CLAUDE.md", ".github/copilot-instructions.md"):
        assert "AGENTS.md" in (ROOT / f).read_text(encoding="utf-8")[:900], f
    site = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
    assert 0 < site.index("check_locked_parts.py --site") < site.index("upload-pages-artifact")
