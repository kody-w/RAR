"""One page per skill, agent or stack: it says what the front page said, shows the file, and offers nothing it can't give."""
import json
import subprocess
import re
from html import unescape
from pathlib import Path

import pytest

from tools.build_agent_pages import FOLDERS, build_agent_pages, get_line

ROOT = Path(__file__).resolve().parent.parent
CARDS = json.loads((ROOT / "api/v1/find.json").read_text(encoding="utf-8"))["cards"]
HERE, AWAY = [c for c in CARDS if "elsewhere" not in c], [c for c in CARDS if "elsewhere" in c]
RETIRED = [p for p in json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))["stack_packs"] if p.get("status") == "retired"]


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


@pytest.mark.parametrize("card", [c for c in HERE if c["kind"] == "agent"], ids=lambda c: c["name"])
def test_an_ai_hears_it_too(card):
    """Somebody's AI reads agent.md, not the page. Until 26 December 2026 that gave steps for a skill that can't run, without a word about it."""
    text = (ROOT / card["page"] / "agent.md").read_text(encoding="utf-8")
    assert f"Needs {card.get('needs')}." in text or not card.get("needs")
    assert f"Can't run in today's Brainstem: {card.get('stuck')}." in text or not card.get("stuck")
    assert ("Every Brainstem already has this." in text) == bool(card.get("built_in"))


def test_a_retired_stack_answers_at_its_old_address(tmp_path):
    """It says why it is gone and what to take. One that never had a page gets no new address."""
    assert RETIRED
    for stack in RETIRED:
        (tmp_path / "a" / stack["name"]).mkdir(parents=True)
        build_agent_pages([], tmp_path, [stack])
        text, use = unescape((tmp_path / "a" / stack["name"] / "index.html").read_text(encoding="utf-8")), stack["retired"].get("replacement")
        assert stack["retired"]["reason"] in text and "data-copy" not in text
        assert not use or f'href="../{use}/">Take this one instead</a>' in text
    assert build_agent_pages([], tmp_path / "new", RETIRED) == 0 and not (tmp_path / "new").exists()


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
        assert not re.search(r"data-copy|curl -fsSL|localhost:7071", text, re.I)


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
    # A brand-new agent gets its folder only after its approval: build_scout_exports.py reads the commit.
    new = {c["name"] for c in HERE if c["kind"] == "agent" and c["name"] not in FOLDERS}
    assert set(without) == new | {c["name"] for c in HERE if c["kind"] == "agent" and (c.get("built_in") or "RAR doesn't have" in c.get("stuck", ""))}


def test_the_front_page_and_the_pages_copy_the_same_line():
    front = (ROOT / "index.html").read_text(encoding="utf-8")
    easy = re.search(r"const EASY = '([^']+)'", front)[1]
    assert "`Follow ${EASY} and give me ${c.name}. Test it for me.${asked}`" in front
    assert get_line("x") == f"Follow {easy} and give me x. Test it for me."


def test_every_button_that_copies_has_a_place_to_answer():
    """Until 26 December 2026 the four starter pages copied the line and said nothing."""
    silent = [str(p.relative_to(ROOT)) for p in (ROOT / "a").rglob("index.html") if "data-copy=" in (t := p.read_text(encoding="utf-8")) and 'class="done"' not in t]
    assert not silent


def test_a_name_stays_text_inside_an_attribute():
    """esc() is used inside attributes too, so a double quote has to be escaped. Names and addresses come from other people."""
    for name in ("index.html", "store.html"):
        page = (ROOT / name).read_text(encoding="utf-8")
        line = next(x for x in page.splitlines() if x.startswith("function esc(s)"))
        program = ("const document={createElement:()=>({set textContent(v){this.innerHTML=String(v).replace(/&/g,'&amp;').replace(/</g,'&lt;')}})};"
                   + line + "console.log(esc(process.argv[1]))")
        out = subprocess.run(["node", "-e", program, 'X" onfocus="alert(1)'], capture_output=True, text=True, check=True).stdout
        assert '"' not in out, name
