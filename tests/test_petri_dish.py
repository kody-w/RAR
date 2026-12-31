"""The Petri Dish card: RAR's reader takes it, its egg is a valid RAPP/1 session egg, and its agent is the stack's."""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STACK = ROOT / "stacks" / "petri-dish"
sys.path.insert(0, str(ROOT / "cards"))
import rar_card  # noqa: E402

CARD = (STACK / "petri-dish.card.html").read_bytes()
SHA256 = "4c040bf2da71815f79279b59b36a8174731e2888489e71b92a87080db75cd2d8"


def _agent():
    spec = importlib.util.spec_from_file_location("petri_dish_agent", STACK / "petri_dish_agent.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.PetriDishAgent()


def test_the_card_never_changes():
    assert hashlib.sha256(CARD).hexdigest() == SHA256


def test_rar_reads_the_card_and_its_agent_is_the_stacks():
    files = rar_card.read_cartridge(CARD)["files"]
    assert files["petri_dish_agent.py"] == (STACK / "petri_dish_agent.py").read_bytes()
    egg = json.loads(files["rapp-papers.petri.egg"])
    assert egg["schema"] == "rapp/1-egg" and egg["variant"] == "session"
    assert len(egg["payload"]["transcript"][0]["payload"]["cells"]) == 8


def test_the_agent_checks_the_card_and_writes_the_next_turn(tmp_path):
    card = tmp_path / "petri-dish.card.html"
    card.write_bytes(CARD)
    agent = _agent()
    assert all(json.loads(agent.perform(file=str(card), action="test")).values())
    head = json.loads(agent.perform(file=str(card), action="status"))["frame_hash"]
    turn = {"on": head, "by": {"kind": "person", "name": "A", "written_by": "A"}, "said": "Good."}
    made = json.loads(agent.perform(file=str(card), action="turn", turn=turn))
    assert json.loads(Path(made["file"]).read_text(encoding="utf-8"))["seq"] == 1
    assert card.read_bytes() == CARD
