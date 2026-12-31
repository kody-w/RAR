"""The rapp/1 card: every cell is a valid rapp/1 frame, and the five files of the standard come out of it byte for byte."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STACK = ROOT / "stacks" / "rapp-1"
sys.path[:0] = [str(ROOT / "cards"), str(ROOT / "cards" / "vendor" / "rapp-1")]
import rapp  # noqa: E402
import rar_card  # noqa: E402

CARD = (STACK / "rapp-1.card.html").read_bytes()
SHA256 = "8f36cbe14087ef951d8aea64cccf635e305204f87c739071732f830bdf6fc0a2"
FILES = rar_card.read_cartridge(CARD)["files"]
DISH = json.loads(FILES["rapp-1.petri.egg"])["payload"]["transcript"][0]
CELLS = DISH["payload"]["cells"]


def _frames(chain):
    head = None
    for frame in chain:
        yield frame, head
        yield from _frames(frame["payload"]["cells"])
        head = frame


def _lines(frame):
    cell = frame["payload"]
    if "starts" in cell["about"]:
        yield cell["about"]["starts"]
    yield from cell["text"]
    for inner in cell["cells"]:
        yield from _lines(inner)


def test_the_card_never_changes_and_its_agent_is_petri_dishs():
    assert hashlib.sha256(CARD).hexdigest() == SHA256
    agent = (ROOT / "stacks" / "petri-dish" / "petri_dish_agent.py").read_bytes()
    assert FILES["petri_dish_agent.py"] == agent == (STACK / "petri_dish_agent.py").read_bytes()


def test_every_cell_is_a_frame_by_rapp_1s_own_program():
    assert rapp.verify_egg(FILES["rapp-1.petri.egg"])[0]
    assert rapp.verify_frame(DISH)[0]
    frames = list(_frames(CELLS))
    assert len(frames) == 149
    assert all(rapp.verify_frame(frame, head)[0] for frame, head in frames)


def test_the_five_files_come_out_whole():
    got = {c["payload"]["about"]["file"]: "\n".join(_lines(c)).encode() for c in CELLS[1:]}
    assert set(got) == {"SPEC.md", "CONSTITUTION.md", "rapp.py", "conformance/vectors.json", "rapp_check.py"}
    for c in CELLS[1:]:
        assert hashlib.sha256(got[c["payload"]["about"]["file"]]).hexdigest() == c["payload"]["about"]["sha256"]


def test_every_link_leads_to_the_cell_it_names():
    by_number = {}

    def number(chain, before=""):
        for i, frame in enumerate(chain):
            by_number[f"{before}{i}"] = frame["frame_hash"]
            number(frame["payload"]["cells"], f"{before}{i}.")

    number(CELLS)
    links = [link for frame, _ in _frames(CELLS) for link in frame["payload"]["links"]]
    assert len(links) == 378
    assert all(by_number[link["cell"]] == link["frame_hash"] for link in links)
