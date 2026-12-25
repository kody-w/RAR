"""A deck that keeps work (CARDS.md §9): made cards, carried whole by one more made card. No new card rule."""
import base64
import importlib.util
import json
import re
import sys
from pathlib import Path

import pytest

from tests.test_rar_card import PAGE, _js_go

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture()
def cm(monkeypatch):
    monkeypatch.setenv("RAR_HOME", str(ROOT))            # the engine from this checkout, at the pinned fingerprints
    spec = importlib.util.spec_from_file_location("card_maker_under_test", ROOT / "cards" / "press" / "card_maker_agent.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    monkeypatch.setattr(m.urllib.request, "urlopen", lambda *a, **k: pytest.fail("a deck is kept with no network"))
    return m


PNG = bytes.fromhex("89504e470d0a1a0a0000000d4948445200000001000000010806000000" "1f15c4890000000d49444154789c6360606060000000050001a5f645400000000049454e44ae426082")
CODE = "fn main() { println!(\"=== not a mark | 3 bytes ===\"); }\n"


def deck(tmp_path, **more):
    (tmp_path / "main.rs").write_text(CODE)
    (tmp_path / "empty.txt").write_text("")
    (tmp_path / "helper.py").write_text("x = 1\n")
    (tmp_path / "tide_agent.py").write_text("class TideAgent: pass\n")
    (tmp_path / "shot.png").write_bytes(PNG)
    (tmp_path / "why.md").write_text("# Why\n\nBecause <it> failed & we looked.\n")
    d = {"title": "Night Work", "what": "What was found.", "by": "Sam", "made": "2026-12-24", "files": {"patch.diff": "main.rs"}, "cards": [
        {"title": "The Loop", "what": "It ran one step too far.", "text": [{"keyword": "Fix", "text": "Stop at the end."}], "picture": "shot.png",
         "files": {"src/main.rs": "main.rs", "src/helper.py": "helper.py", "empty.txt": "empty.txt", "pictures/shot.png": "shot.png"}, "notes": "why.md"},
        {"title": "Still To Do", "what": "Try it by hand.", "files": ["tide_agent.py"]}], **more}
    (tmp_path / "deck.json").write_text(json.dumps(d))
    return tmp_path / "deck.json"


def rcard(cm, r):
    return cm._engine().read_cartridge(Path(r["file"]).read_bytes())


def test_a_deck_is_one_card_that_gives_every_card_and_file_back(cm, tmp_path):
    r = cm.keep(deck(tmp_path), tmp_path / "out")
    assert [c["title"] for c in r["cards"]] == ["The Loop", "Still To Do"] and r["private"] is True
    got = cm.check(r["file"])
    assert got["checked"] and got["cards"][0]["files"] == ["CARD.md", "empty.txt", "pictures/shot.png", "src/helper.py", "src/main.rs"]
    u = cm.unpack(r["file"], tmp_path / "back")
    b = Path(u["folder"])
    one = b / "files" / "001-the-loop"
    assert (one / "src/main.rs").read_text() == CODE and (one / "empty.txt").read_bytes() == b"" and (one / "pictures/shot.png").read_bytes() == PNG
    assert (b / "files/002-still-to-do/tide_agent.py").read_text() == (tmp_path / "tide_agent.py").read_text() and (b / "patch.diff").read_text() == CODE
    assert rcard(cm, r)["files"]["cards/001-the-loop.card.html"] == (tmp_path / "out/the-loop.card.html").read_bytes()   # whole, not as text
    # the cards inside are the very files that were pressed beside it
    assert (b / "cards/001-the-loop.card.html").read_bytes() == (tmp_path / "out/the-loop.card.html").read_bytes()
    with pytest.raises(ValueError, match="isn't empty"):
        cm.unpack(r["file"], tmp_path / "back")


def test_it_is_an_ordinary_card_and_reads_without_scripts(cm, tmp_path):
    r = cm.keep(deck(tmp_path), tmp_path / "out")
    rc = cm._engine()
    got = rc.read_cartridge(Path(r["file"]).read_bytes())            # RAR's own reader, no knowledge of decks
    assert got["card"]["kind"] == "made" and got["card"]["chant"] == r["chant"]
    still = re.sub(r"<script[\s\S]*?</script>", "", Path(tmp_path / "out/the-loop.card.html").read_text())
    assert "println!" in still and "Because &lt;it&gt; failed &amp; we looked." in still
    assert "The Loop" in re.sub(r"<script[\s\S]*?</script>", "", Path(r["file"]).read_text())


def test_a_card_shows_the_pictures_it_carries_and_no_others(cm, tmp_path):
    cm.keep(deck(tmp_path), tmp_path / "out")
    rc = cm._engine()
    text = (tmp_path / "out/the-loop.card.html").read_text()
    still = re.sub(r"<script[\s\S]*?</script>", "", text)
    assert still.count('<img data-file="pictures/shot.png"') == 1 and base64.b64encode(PNG).decode() in still
    got = rc.read_cartridge(text.encode())
    tag = rc.card_pictures(got["card"], got["files"])[0][1]
    other = tag.replace(base64.b64encode(PNG).decode(), base64.b64encode(PNG + b"x").decode())
    for bad in (text.replace(tag, other, 1), text.replace(tag, tag + other, 1)):
        with pytest.raises(ValueError, match="picture"):
            rc.check_card_text(bad, got["card"], got["files"])
        with pytest.raises(ValueError):                                         # and the page's own fingerprint refuses it too
            rc.read_cartridge(bad.encode())
    rc.check_card_text(text.replace(tag, ""), got["card"], got["files"])        # a card made before pictures were shown


def test_the_browser_makes_the_same_card_with_its_pictures(cm, tmp_path):
    cm.keep(deck(tmp_path), tmp_path / "out")
    rc = cm._engine()
    data = (tmp_path / "out/the-loop.card.html").read_bytes()
    got = rc.read_cartridge(data)
    js = _js_go("""function go(a) { var f = {}; Object.keys(a.files).forEach(function (p) { f[p] = new Uint8Array(a.files[p]); });
      return RarCard.cartridge(a.page, a.card, f, new Uint8Array(a.orientation)); }""",
                {"page": PAGE.read_text(), "card": got["card"], "files": {p: list(b) for p, b in got["files"].items()},
                 "orientation": list((ROOT / "cards/vendor/rapp-1/protocols/rapp-html/1/orientation.txt").read_bytes())})
    assert js.encode() == data


def test_only_an_agent_is_hotloaded_from_a_kept_card(cm, tmp_path):
    cm.keep(deck(tmp_path), tmp_path / "out")
    rc = cm._engine()
    agents = tmp_path / "agents"
    agents.mkdir()
    assert rc.load_cartridge((tmp_path / "out/still-to-do.card.html").read_bytes(), agents) == [("tide_agent.py", "loaded")]
    with pytest.raises(ValueError, match="carries no agent"):
        rc.load_cartridge((tmp_path / "out/the-loop.card.html").read_bytes(), agents)   # helper.py is only read


def test_the_same_deck_has_the_same_words_again(cm, tmp_path):
    a, b = cm.keep(deck(tmp_path), tmp_path / "a"), cm.keep(deck(tmp_path), tmp_path / "b")
    assert a["chant"] == b["chant"] and Path(a["file"]).read_bytes() == Path(b["file"]).read_bytes()


def test_a_private_card_is_never_pressed_into_a_gist(cm, tmp_path, monkeypatch):
    rc = cm._engine()
    monkeypatch.setattr(rc, "press_gist", lambda *a, **k: "pressed")
    r = cm.keep(deck(tmp_path), tmp_path / "out")
    for f in (r["file"], tmp_path / "out/the-loop.card.html"):
        for public in (True, False):
            with pytest.raises(ValueError, match="private"):
                cm.press_gist(f, public)
    r = cm.keep(deck(tmp_path, private=False), tmp_path / "open")
    assert cm.press_gist(r["file"]) == "pressed"


def test_a_changed_deck_and_a_key_are_refused(cm, tmp_path):
    r = cm.keep(deck(tmp_path), tmp_path / "out")
    data = Path(r["file"]).read_text()
    (tmp_path / "bad.card.html").write_text(data.replace("What was found.", "What was lost!!", 1))
    with pytest.raises(ValueError):
        cm.check(tmp_path / "bad.card.html")
    with pytest.raises(ValueError, match="isn't a deck"):
        cm.check(tmp_path / "out/the-loop.card.html")
    d = deck(tmp_path)
    (tmp_path / "main.rs").write_text("token = ghp_" + "a" * 36)
    with pytest.raises(ValueError, match="key or a token"):
        cm.keep(d, tmp_path / "leak")


def test_a_deck_says_what_it_needs(cm, tmp_path):
    for bad in ({"cards": []}, {"by": ""}, {"made": "today"}):
        with pytest.raises(ValueError):
            cm.keep(deck(tmp_path, **bad), tmp_path / "out")
    d = json.loads(deck(tmp_path).read_text())
    d["cards"][1]["title"] = "the loop"
    (tmp_path / "deck.json").write_text(json.dumps(d))
    with pytest.raises(ValueError, match="same title"):
        cm.keep(tmp_path / "deck.json", tmp_path / "out")


def test_one_card_with_a_picture_and_files_from_a_chat(cm, tmp_path):
    deck(tmp_path)
    agent = cm.CardMakerAgent()
    r = json.loads(agent.perform(action="make", title="One Find", what="A thing.", by="Sam", files=[str(tmp_path / "main.rs")], picture=str(tmp_path / "shot.png"), out=str(tmp_path)))
    got = cm._engine().read_cartridge(Path(r["file"]).read_bytes())
    assert json.loads(got["face"])["front"]["art"].keys() == {"png"} and cm._carried(got["files"]) == {"main.rs": CODE.encode(), "picture.png": PNG}
    k = json.loads(agent.perform(action="keep", deck=str(tmp_path / "deck.json"), out=str(tmp_path / "out")))
    assert json.loads(agent.perform(action="check", file=k["file"]))["checked"] is True
