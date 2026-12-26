"""A locked card of a deck says what a product is. It changes only with a reason that stays in the deck (ghostdeck.py lock)."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

KIT = Path(__file__).resolve().parent.parent / "stacks" / "ghost-deck"
STACK = KIT / "decks" / "full-stack"
EIGHT = ["on-your-device", "only-files", "any-brainstem", "by-card", "ai-leads", "one-install", "top-closed", "eats-ais"]


def tool(*args):
    return subprocess.run([sys.executable, "-B", str(KIT / "ghostdeck.py"), *map(str, args)], capture_output=True, text=True, encoding="utf-8")


def test_the_full_stack_is_locked_and_nobody_changed_it():
    deck = json.loads((STACK / "deck.json").read_text(encoding="utf-8"))
    assert [c["id"] for c in deck["improve"] if c["who"] == "locked"] == EIGHT
    assert deck["lock"] and all(x["why"].strip() for x in deck["lock"])
    said = tool("check", STACK, "--public")
    assert said.returncode == 0, said.stdout


@pytest.mark.parametrize("name, cards", [
    ("cards-and-decks", ["one-file", "reads-itself", "card-is-agent", "any-table", "proves-itself", "one-game", "your-folder", "earned", "howards-base"]),
    ("public-rar", ["one-agent-one-file", "address-forever", "your-name", "you-can-read-it", "no-account", "your-own-rar", "only-tidier"]),
])
def test_rar_and_its_cards_are_locked_and_nobody_changed_them(name, cards):
    deck = json.loads((KIT / "decks" / name / "deck.json").read_text(encoding="utf-8"))
    assert [c["id"] for c in deck["improve"] if c["who"] == "locked"] == cards
    said = tool("check", KIT / "decks" / name, "--public")
    assert said.returncode == 0 and "a locked card was changed" not in said.stdout, said.stdout


@pytest.mark.parametrize("change, held", [
    (lambda d: d["improve"][0].update(better="The AI lives in our cloud."), True),
    (lambda d: d["improve"].pop(1), True),
    (lambda d: d["improve"][2].update(who="open"), True),
    (lambda d: d["improve"][4].update(wrong="Today: built, and tried on two devices."), False),
])
def test_what_is_promised_is_held_and_how_far_it_is_true_is_not(tmp_path, change, held):
    mine = tmp_path / "deck"
    mine.mkdir()
    deck = json.loads((STACK / "deck.json").read_text(encoding="utf-8"))
    change(deck)
    (mine / "deck.json").write_text(json.dumps(deck), encoding="utf-8")
    said = tool("check", mine)
    assert (said.returncode != 0 and "a locked card was changed" in said.stdout) is held, said.stdout
    if held:
        assert tool("lock", mine).returncode != 0          # no reason, no change
        assert tool("lock", mine, "The owner decided it.").returncode == 0
        assert tool("check", mine).returncode == 0
        assert json.loads((mine / "deck.json").read_text(encoding="utf-8"))["lock"][-1]["why"] == "The owner decided it."
