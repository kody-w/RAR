"""Creature sheets: folded they can be read, one sheet and its chant open a key, two open it without, and the page sends nothing."""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import rapp_sdk

ROOT = Path(__file__).resolve().parents[1]
PAGE = (ROOT / "cards/creatures.html").read_text()
CODE = {n: (ROOT / "cards" / n).read_text() for n in ("creature.js", "creature-page.js")}


@pytest.fixture(scope="module")
def seen():
    if not shutil.which("node"):
        pytest.skip("no JavaScript engine (node) here")
    r = subprocess.run(["node", str(ROOT / "tests/creature_check.js")], input=(ROOT / "tests/fixtures/creature_sheets.json").read_text(), capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-2000:]
    return json.loads(r.stdout)


def test_it_speaks_the_words_every_card_speaks(seen):
    assert seen["words"] == list(rapp_sdk.MNEMONIC_WORDS)
    assert seen["heard"] == ["FORGE ANVIL BLADE RUNE", "XQZZT"]


def test_reader_and_writer_share_their_tables(seen):
    card = (ROOT / "cards/card.js").read_text()
    for name, mine in zip(("QR_ECC", "QR_BLOCKS"), json.loads(seen["tables"])):
        theirs = re.search(r"var %s = (\{.*?\});" % name, card, re.S)[1]
        assert mine == json.loads(re.sub(r"(\w): ?\[", r'"\1": [', theirs))


def test_sheets_another_program_printed_open_here(seen):
    assert seen["foreign"] == [True, True, True] and seen["foreignTwo"] is True and seen["foreignWrong"] is None


def test_our_own_sheets_open_and_never_carry_their_chant(seen):
    assert seen["own"] is True and seen["chantLeft"] is False and seen["link"].endswith("/RAR/cards/#p/forge-anvil-blade-rune-shard-smelt-temper") and seen["noLink"] is None
    assert seen["strange"] == [None, None, None]                          # only a real card's words, only at RAR


def test_every_folded_sheet_reads_and_no_flat_one_does(seen):
    assert len(seen["photos"]) == 24 and [k for k, v in seen["photos"].items() if not v[0]] == [] and seen["nothing"] is None


def test_a_sheet_has_its_creature_and_its_fold_lines(seen):
    for folds, svg in seen["svg"].items():
        assert svg.count("<polygon") > 15 and svg.count(">A</text>") == svg.count(">B</text>") == int(folds)
        assert svg.count("stroke-width='.5'") == (4 if folds == "1" else 8)
    assert "raw" not in seen


def test_the_page_can_not_send_or_keep_anything():
    policy = re.search(r'Content-Security-Policy" content="([^"]+)"', PAGE)[1]
    assert "default-src 'none'" in policy and "connect-src 'none'" in policy and "form-action 'none'" in policy and "script-src 'self';" in policy
    assert re.findall(r'<script src="([^"]+)"', PAGE) == ["card.js", "creature.js", "creature-page.js"] and "<script>" not in PAGE
    for name, code in CODE.items():
        assert not re.search(r"\bfetch\(|XMLHttpRequest|sendBeacon|WebSocket|localStorage|sessionStorage|indexedDB|document\.cookie|innerHTML|console\.", code), name
