"""One page per skill, agent or stack: it says what the front page said, shows the file, and offers nothing it can't give."""
import json
import re
from html import unescape
from pathlib import Path

import pytest

from tools.build_agent_pages import get_line

ROOT = Path(__file__).resolve().parent.parent
CARDS = json.loads((ROOT / "api/v1/find.json").read_text(encoding="utf-8"))["cards"]
HERE, AWAY = [c for c in CARDS if "elsewhere" not in c], [c for c in CARDS if "elsewhere" in c]


def page(card):
    assert card["page"] == f"a/{card['name']}/"
    return unescape((ROOT / card["page"] / "index.html").read_text(encoding="utf-8"))


@pytest.mark.parametrize("card", HERE, ids=lambda c: c["name"])
def test_the_page_says_what_the_front_page_said(card):
    text = page(card)
    assert card.get("say", card["what"]) in text
    assert not card.get("needs") or f"You'll need {card['needs']}." in text
    assert (f'data-copy="{get_line(card["name"])}"' in text) == (not card.get("stuck") and not card.get("built_in") and not card.get("opens"))
    assert not card.get("opens") or f">{card['opens'][0]}</a>" in text


@pytest.mark.parametrize("card", HERE, ids=lambda c: c["name"])
def test_the_file_can_be_read_on_the_page(card):
    """GitHub Pages hands out a .py as a download: a link to one shows nothing."""
    text = page(card)
    assert all((ROOT / f).is_file() for f in re.findall(r'data-file="([^"]+)"', text))
    assert not re.search(r'href="https://kody-w\.github\.io/RAR/[^"]+\.py"', text)


@pytest.mark.parametrize("card", AWAY, ids=lambda c: c["name"])
def test_a_signpost_offers_nothing_to_load(card):
    """Until 26 December 2026 all 262 of these offered to load RAR's stand-in file under the real one's name."""
    note = (ROOT / card["page"] / "agent.md").read_text(encoding="utf-8")
    for text in (page(card), note):
        assert card["elsewhere"]["url"] in text and card["elsewhere"]["say"] in text
        assert not re.search(r"data-copy|curl |localhost:7071", text, re.I)


@pytest.mark.parametrize("card", [c for c in HERE if c["kind"] == "stack" and "opens" not in c and "stuck" not in c], ids=lambda c: c["name"])
def test_a_stack_shows_all_that_it_puts_in(card):
    """"Read it first" has to mean all of it: its own files, the parts it seeds, and the other stacks that come along."""
    pack = json.loads((ROOT / "stacks" / card["name"] / "pack.json").read_text(encoding="utf-8"))
    install, text = pack.get("install") or {}, page(card)
    goes = {f for f in pack["files"] if re.search(r"_(agent|sense|page|organ)\.py$", f)}
    goes |= {p["file"] for p in install.get("parts") or [] if p["id"] in install.get("seed", [p["id"]])}
    assert {f.rsplit("/", 1)[-1] for f in re.findall(r'data-file="([^"]+)"', text)} == goes
    assert all(f'href="../{name}/"' in text and (ROOT / "a" / name / "index.html").is_file() for name in install.get("includes") or [])


def test_an_agent_can_go_to_an_ai_without_a_brainstem():
    """The window on the front page had this button. The folder it names is there, whole, with its SKILL.md."""
    without = []
    for card in [c for c in HERE if c["kind"] == "agent"]:
        folder = re.search(r"Add this one skill to yourself: https://github\.com/kody-w/RAR/tree/main/(\S+) ", page(card))
        assert not folder or (ROOT / folder[1] / "SKILL.md").is_file(), card["name"]
        without += [] if folder else [card["name"]]
    assert set(without) == {"@rapp/basic_agent"} | {c["name"] for c in HERE if c.get("built_in")}


def test_the_front_page_and_the_pages_copy_the_same_line():
    front = (ROOT / "index.html").read_text(encoding="utf-8")
    easy = re.search(r"const EASY = '([^']+)'", front)[1]
    assert "`Follow ${EASY} and give me ${c.name}. Test it for me.${asked}`" in front
    assert get_line("x") == f"Follow {easy} and give me x. Test it for me."
