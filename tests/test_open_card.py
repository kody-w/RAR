"""On the front page every agent and stack opens as its RAR card, in a frame on the page itself."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = (ROOT / "index.html").read_text(encoding="utf-8")
CODE = (ROOT / "scripts/open_card.js").read_text(encoding="utf-8")


def test_every_answer_and_every_name_in_the_list_opens_a_card():
    does = PAGE[PAGE.index("if (r.kind === 'does')"):PAGE.index("if (r.kind === 'rar')")]
    boxes = [line for line in does.splitlines() if "return box(" in line]
    assert len(boxes) == 4 and all("its" in line for line in boxes)
    assert 'data-card="${esc(c.name)}">Open the card</a>' in does
    assert PAGE.count('<a href="a/${esc(a.name)}/" data-card="${esc(a.name)}">') == 2
    assert '<script src="scripts/open_card.js" defer></script>' in PAGE


def test_everything_listed_has_a_card():
    registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    cards = {c["name"]: c for c in json.loads((ROOT / "api/v1/cards.json").read_text(encoding="utf-8"))["cards"]}
    listed = {a["name"] for a in registry["agents"]} | {p["name"] for p in registry["stack_packs"] if p["status"] != "retired"}
    assert listed <= set(cards) and all(len(c["chant"].split()) == 7 for c in cards.values())


def test_it_asks_only_for_lists_that_are_the_same_for_everybody():
    """What somebody typed stays in the page. The card itself is asked for when they press."""
    assert re.findall(r"\bget\('([^']+)'\)", CODE) == ["cards.json", "faces.json"]
    assert len(re.findall(r"\bfetch\(", CODE)) == 1 and not re.search(r"ask-words|location\.hash|localStorage", CODE)


def test_the_other_pages_open_cards_too():
    for name, link in (("distros.html", "data-card='"), ("discover.html", 'data-card="${esc(a.name)}">Open the card</a>'), ("store.html", 'data-card="${esc(a.name)}"')):
        page = (ROOT / name).read_text(encoding="utf-8")
        assert link in page and '<script src="scripts/open_card.js" defer></script>' in page, name


def test_the_stacks_the_press_has_not_printed_have_a_front():
    """Not a rule for new cards: a new stack without a front must not stop anybody's build."""
    faces = json.loads((ROOT / "api/v1/faces.json").read_text(encoding="utf-8"))["cards"]
    fronts = json.loads((ROOT / "cards/faces/stacks/pack.json").read_text(encoding="utf-8"))["cards"]
    assert fronts and all("stacks" in faces.get(name, []) for name in fronts)
