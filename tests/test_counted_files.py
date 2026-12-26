"""Every agent.py and card is a file on a GitHub release that GitHub counts, and a page never points at one that isn't there."""
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import counted_files as cf  # noqa: E402
import fetch_download_counts as fetch  # noqa: E402

SHA = "ab" * 32
AGENT = {"name": "@one/two_agent", "_file": "agents/@one/two_agent.py", "_install_filename": "rar_one_two_agent.py", "_sha256": SHA}
CARD = {"name": "@one/two_agent", "verified": True, "files": {"agents/@one/two_agent.py": SHA}}


def release(tag, **files):
    return {"id": 1, "tag_name": tag, "assets": [{"name": n, "download_count": c} for n, c in files.items()]}


def test_a_name_holds_whose_it_is_and_a_fingerprint():
    assert cf.agent_file(AGENT) == "rar_one_two__abababababab_agent.py"
    assert cf.agent_file(AGENT).endswith("_agent.py")                     # a Brainstem loads *_agent.py
    assert cf.agent_file({**AGENT, "_stub_sha256": "x"}) is None and cf.agent_file({**AGENT, "_sha256": ""}) is None
    assert re.fullmatch(r"one-two_agent__[0-9a-f]{12}\.card\.html", cf.card_file(CARD))
    assert cf.card_file(CARD) != cf.card_file({**CARD, "files": {"agents/@one/two_agent.py": "cd" * 32}})
    assert cf.card_file({**CARD, "verified": False}) is None


def test_every_name_in_rar_is_its_own_and_reads_back():
    files = fetch.counted_files()
    agents = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))["agents"]
    assert len(files["agents"]) == len([a for a in agents if a.get("_sha256") and not a.get("_stub_sha256")])
    assert len(files["cards"]) == len([c for c in json.loads((ROOT / "api/v1/cards.json").read_text(encoding="utf-8"))["cards"] if c["verified"]])
    for kind in files:
        assert all(cf.COUNTED.match(f) for f in files[kind])
        stems = [cf.COUNTED.match(f)["stem"] for f in files[kind]]
        assert len(stems) == len(set(stems)), "two of them would share one count"


def test_a_full_release_makes_room_on_the_next():
    full = {"agent-downloads": {str(i) for i in range(cf.ROOM)}}
    assert cf.shelf("agents", {}) == "agent-downloads" and cf.shelf("agents", full) == "agent-downloads-2" and cf.shelf("cards", full) == "card-downloads"
    assert cf.is_shelf("agent-downloads-2") and not cf.is_shelf("deck-downloads") and not cf.is_shelf("v2.0.0")


def test_only_what_is_missing_is_made_and_a_changed_file_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(cf, "ROOT", tmp_path)
    code = b"print('hi')\n"
    a = {**AGENT, "_sha256": hashlib.sha256(code).hexdigest()}
    for p, b in {"agents/@one/two_agent.py": code, "registry.json": json.dumps({"agents": [a]}).encode(), "api/v1/cards.json": b'{"cards": []}',
                 "cards/index.html": b""}.items():
        (tmp_path / p).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / p).write_bytes(b)
    assert cf.stage({}, tmp_path / "out", 300) == (1, 0)
    assert (tmp_path / "out/agent-downloads" / cf.agent_file(a)).read_bytes() == code
    assert cf.stage({"agent-downloads": {cf.agent_file(a)}}, tmp_path / "again", 300) == (0, 0) and not (tmp_path / "again").exists()
    (tmp_path / "agents/@one/two_agent.py").write_bytes(b"something else")
    with pytest.raises(SystemExit):
        cf.stage({}, tmp_path / "bad", 300)


def test_versions_add_up_and_only_the_one_of_today_is_offered():
    now, card = cf.agent_file(AGENT), cf.card_file(CARD)
    old = now.replace("abababababab", "000000000000")
    d = fetch.build_snapshot([release("v3.0.0", **{"rar_one_two_agent.py": 5}), release("agent-downloads", **{old: 7, "rar_gone__000000000000_agent.py": 2}),
                              release("agent-downloads-2", **{now: 1}), release("card-downloads", **{card: 4}), release("deck-downloads", **{"x-0a1b2c3d.card.html": 9})],
                             {"rar_one_two_agent.py": "@one/two_agent"}, {}, {"agents": {now: "@one/two_agent"}, "cards": {card: "@one/two_agent"}})
    assert d["agents"]["@one/two_agent"] == {"downloads": 13, "asset": "rar_one_two_agent.py", "file": f"agent-downloads-2/{now}"}
    assert d["cards"]["@one/two_agent"] == {"downloads": 4, "file": f"card-downloads/{card}"}
    assert d["totals"]["downloads"] == 5 + 7 + 2 + 1 + 4 + 9 and d["totals"]["card_downloads"] == 4
    behind = fetch.build_snapshot([release("agent-downloads", **{old: 7})], {}, {}, {"agents": {now: "@one/two_agent"}, "cards": {}})
    assert behind["agents"]["@one/two_agent"] == {"downloads": 7}         # nothing to link to: it comes from raw


def test_no_page_or_kit_takes_an_agent_from_the_newest_seasonal_release():
    """From October on that gave people an old file, or none: 170 of 391 agents weren't in it, and 221 had changed."""
    for f in ("store.html", "cards/index.html", "rapp_sdk.py"):
        text = (ROOT / f).read_text(encoding="utf-8")
        assert "releases/latest/download" not in text, f
        assert "api/v1/stats/downloads.json" in text, f


@pytest.mark.parametrize("served, counted", [("print('new')\n", True), ("print('old')\n", False), (None, False)])
def test_the_kit_installs_what_the_registry_lists(tmp_path, monkeypatch, served, counted):
    import rapp_sdk
    new = "print('new')\n"
    a = {**AGENT, "_sha256": hashlib.sha256(new.encode()).hexdigest()}
    asked = []

    class Answer:
        def __init__(self, text): self.text = text
        def __enter__(self): return self
        def __exit__(self, *x): return False
        def read(self): return self.text.encode()

    def get(req, timeout=0):
        asked.append(req.full_url)
        if req.full_url.endswith("downloads.json"):
            return Answer(json.dumps({"agents": {a["name"]: {"file": "agent-downloads/" + cf.agent_file(a)}} if served else {}}))
        return Answer(served if "/releases/download/" in req.full_url else new)
    monkeypatch.setattr(rapp_sdk, "get_agent_info", lambda name: a)
    monkeypatch.setattr(rapp_sdk, "_get_token", lambda: None)
    monkeypatch.setattr(rapp_sdk.urllib.request, "urlopen", get)
    assert Path(rapp_sdk.install_agent(a["name"], str(tmp_path))).read_text(encoding="utf-8") == new
    assert any("raw.githubusercontent.com" in u and u.endswith("two_agent.py") for u in asked) is not counted


def test_a_real_card_is_pressed_and_opens(tmp_path):
    pytest.importorskip("cryptography")
    card = next(c for c in json.loads((ROOT / "api/v1/cards.json").read_text(encoding="utf-8"))["cards"] if c["kind"] == "agent")
    html = cf.press(card, (ROOT / "cards/index.html").read_text(encoding="utf-8"))
    assert html.startswith(b"<!") and len(html) < 5_000_000


def test_our_own_check_is_not_a_download():
    import fetch_download_counts as fdc
    asset = lambda n, c: {"name": n, "download_count": c}
    rel = [{"tag_name": "v2.0.0", "assets": [asset("a_agent.py", 1), asset("b_agent.py", 4), asset("rar-stack-x.zip", 2)]}, {"tag_name": "v1.0.0", "assets": [asset("b_agent.py", 2)]}]
    snap = fdc.build_snapshot(rel, {"a_agent.py": "@p/a", "b_agent.py": "@p/b"}, {"rar-stack-x.zip": "x"})
    assert snap["agents"].get("@p/a", {"downloads": 0})["downloads"] == 0 and snap["agents"]["@p/b"]["downloads"] == 5 and snap["stacks"]["x"]["downloads"] == 2
