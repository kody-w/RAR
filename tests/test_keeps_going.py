"""What may go into RAR without a person, and what always waits (scripts/keeps_going.py)."""
import importlib.util
import io
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("keeps_going", ROOT / "scripts" / "keeps_going.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)
GREEN = [{"name": "full", "bucket": "pass"}, {"name": "notary", "bucket": "skipping"}]


def test_an_honest_change_may_go_in():
    files = [("M", "faq.html"), ("A", "tests/test_new_thing.py"), ("M", "registry.json"), ("A", "versions/registry/x.json")]
    assert K.why_not(files, {"faq.html": ["-old words", "+new words"], "tests/test_new_thing.py": ["+def test_it(): assert True"]}) is None


@pytest.mark.parametrize("how, path, word", [
    ("M", "agents/@kody-w/pdf_reader_agent.py", "maker"), ("A", "swarms/@x/y.py", "maker"), ("M", "CONSTITUTION.md", "rules"),
    ("M", ".github/workflows/test.yml", "by itself"), ("M", "scripts/check_ratchet.py", "judged"), ("M", "scripts/keeps_going.py", "judged"),
    ("M", "tests/conftest.py", "judged"), ("M", "build_registry.py", "judged"), ("M", "stacks/ghost-deck/decks/full-stack/deck.json", "locked"),
    ("M", "state/votes.json", "people said"), ("M", "a/@kody-w/x/index.html", "robots"), ("D", "faq.html", "takes away"), ("M", "versions/api/x.json", "never change")])
def test_these_wait_for_the_owner(how, path, word):
    assert word in K.why_not([("M", "store.html"), (how, path)], {})


@pytest.mark.parametrize("path, line, word", [
    ("tests/test_old.py", "-    assert menu == 5", "test that was there"), ("tests/test_old.py", "+@pytest.mark.skip", "skipped"),
    ("faq.html", "+<!-- /Users/somebody/notes -->", "private"), ("faq.html", "+write to somebody@gmail.com", "private")])
def test_a_softer_test_and_a_private_line_wait(path, line, word):
    assert word in K.why_not([("M", path)], {path: [line]})


def test_only_built_files_is_nothing():
    assert "by hand" in K.why_not([("M", "registry.json")], {})


def test_it_waits_for_every_check():
    assert K.not_green(GREEN) is None
    assert "done" in K.not_green([]) and "done" in K.not_green(GREEN + [{"name": "cards", "bucket": "pending"}])
    assert "cards" in K.not_green(GREEN + [{"name": "cards", "bucket": "fail"}])
    assert "done" in K.not_green([{"name": "smoke", "bucket": "pass"}])


@pytest.fixture
def calls(monkeypatch):
    """GitHub, played by a list: one pull request that may go in."""
    seen = []

    def gh(*a, ok=True):
        seen.append(a)
        return json.dumps([{"number": 7}] if a[:2] == ("pr", "list") and "open" in a else [])
    monkeypatch.setattr(K, "gh", gh)
    monkeypatch.setattr(K, "look", lambda n: (None, "abc", [("M", "faq.html")]))
    monkeypatch.setattr(K, "site", lambda: [])
    monkeypatch.setattr(K, "held_back", lambda: False)
    return seen


def merges(seen):
    return [a for a in seen if a[:2] == ("pr", "merge")]


def test_with_the_switch_off_nothing_goes_in(calls, monkeypatch):
    monkeypatch.delenv("KEEPS_GOING", raising=False)
    K.main(["tick"])
    monkeypatch.setenv("KEEPS_GOING", "")
    K.main(["tick"])
    assert not merges(calls)


def test_a_site_that_is_not_well_lets_nothing_in(calls, monkeypatch):
    monkeypatch.setattr(K, "site", lambda: ["store.html: 404"])
    K.tick(True)
    assert not merges(calls)


def test_while_a_locked_part_holds_the_site_back_nothing_goes_in(calls, monkeypatch):
    monkeypatch.setattr(K, "held_back", lambda: True)
    K.tick(True)
    assert not merges(calls)


def test_when_it_got_worse_the_files_go_back_and_an_issue_says_so(calls, monkeypatch):
    back, looks = [], iter([[], ["store.html: 404"], ["store.html: 404"]])
    real = K.gh
    monkeypatch.setattr(K, "gh", lambda *a, ok=True: '{"mergeCommit": {"oid": "def"}}' if a[:2] == ("pr", "view") else real(*a, ok=ok))
    monkeypatch.setattr(K, "site", lambda: next(looks))
    monkeypatch.setattr(K, "robots", lambda since: [])
    monkeypatch.setattr(K, "put_back", lambda files, sha, n: back.append((sha, n)))
    monkeypatch.setattr(K.time, "sleep", lambda s: None)
    with pytest.raises(SystemExit):
        K.tick(True)
    assert len(merges(calls)) == 1 and "abc" in merges(calls)[0] and back == [("def", 7)]
    assert any(a[:2] == ("issue", "create") and "store.html" in str(a) for a in calls)


def test_the_next_card_is_open_and_says_everything():
    _, deck, card = K.cards()[0]
    assert not card.get("done") and card["who"] != "locked"
    assert all(card[k] in K.task(deck, card) for k in ("wrong", "fix", "test", "place"))


def test_the_robots_it_starts_can_be_started():
    for w in K.ROBOTS + (K.DEPLOY,):
        assert "workflow_dispatch" in (ROOT / ".github/workflows" / w).read_text(encoding="utf-8")


def test_the_site_goes_out_after_the_robots(monkeypatch):
    begun = []
    monkeypatch.setattr(K, "start", lambda which, since: begun.append(which) or [])
    K.robots("2026-12-28T00:00:00Z")
    assert begun == [K.ROBOTS, (K.DEPLOY,)]


@pytest.mark.parametrize("shown, bad", [("<p>new</p>\n", 0), ("<p>old</p>\n", 1)])
def test_a_page_the_site_still_shows_as_it_was_is_noticed(monkeypatch, shown, bad):
    asked = []
    monkeypatch.setattr(K, "run", lambda *a, **k: "<p>new</p>\n" if a[1] == "show" else "")
    monkeypatch.setattr(K.urllib.request, "urlopen", lambda url, timeout: asked.append(url) or io.BytesIO(shown.encode("utf-8")))
    assert len(K.stale([("M", "store.html"), ("A", "tests/test_x.py"), ("D", "gone.html")])) == bad
    assert len(asked) == 1 and "/store.html?" in asked[0]


def test_when_it_went_well_the_issue_it_answers_is_closed(calls, monkeypatch):
    real, said = K.gh, '{"mergeCommit": {"oid": "def"}, "closingIssuesReferences": [{"number": 5}]}'
    monkeypatch.setattr(K, "gh", lambda *a, ok=True: said if a[:2] == ("pr", "view") else real(*a, ok=ok))
    monkeypatch.setattr(K, "robots", lambda since: [])
    monkeypatch.setattr(K, "stale", lambda files: [])
    monkeypatch.setattr(K.time, "sleep", lambda s: None)
    K.tick(True)
    assert [a[2] for a in calls if a[:2] == ("issue", "close")] == [5]
