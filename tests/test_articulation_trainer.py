"""The Articulation Trainer carries its practice inside its own agent.py, and loses none on the way."""

import importlib.util
import json
import re
import shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

SOURCE = Path(__file__).resolve().parents[1] / "agents/@kody-w/articulation_trainer_agent.py"


def hot_load(path):
    """A fresh load from disk, as a Brainstem does for every message."""
    spec = importlib.util.spec_from_file_location("trainer_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ArticulationTrainerAgent().perform


@pytest.fixture
def chat(tmp_path, monkeypatch):
    """chat(name) is a separate machine: its own data folder, and the agent file you put there."""
    def enter(name, file=SOURCE):
        home = tmp_path / name
        home.mkdir(exist_ok=True)
        monkeypatch.setenv("BRAINSTEM_DATA_DIR", str(home / "data"))
        copy = home / SOURCE.name
        if not copy.exists() or file != SOURCE:
            shutil.copy(file, copy)
        return copy
    return enter


def test_the_file_alone_brings_practice_to_a_new_chat(chat):
    first = chat("one")
    for _ in range(2):
        hot_load(first)(action="log", sound="r", correct=9, total=10)
    second = chat("two", first)
    assert "level words" in hot_load(second)(action="progress")
    hot_load(second)(action="app")
    page = (second.parent / "data/articulation_trainer/trainer.html").read_text()
    data = json.loads(re.search(r"const D=(\{.*?\}),\$=", page).group(1))
    assert len(data["rows"]) == 2


def test_only_the_saved_line_changes(chat):
    file = chat("one")
    file.chmod(0o644)
    before = file.read_text().splitlines()
    hot_load(file)(action="log", sound="s", correct=5, total=10)
    after = file.read_text().splitlines()
    assert len(before) == len(after)
    assert [a[:9] for a, b in zip(after, before) if a != b] == ["SAVED = ["]
    assert file.stat().st_mode & 0o777 == 0o644


def test_updating_the_agent_keeps_practice_and_reset_clears_both_copies(chat):
    file = chat("one")
    hot_load(file)(action="log", sound="s", correct=5, total=10)
    shutil.copy(SOURCE, file)
    assert "Rounds logged: 1" in hot_load(file)(action="progress")
    assert "erases all 1" in hot_load(file)(action="reset")
    for guess in (True, "true", 2):
        assert "Nothing is erased yet" in hot_load(file)(action="reset", confirm=guess)
    hot_load(file)(action="reset", confirm=1)
    assert "No practice" in hot_load(file)(action="progress")
    assert "SAVED = []" in file.read_text().splitlines()


def test_rounds_logged_at_once_are_all_kept(chat):
    file = chat("one")
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(lambda _: hot_load(file)(action="log", sound="k", correct=1, total=10), range(24)))
    assert "Rounds logged: 24" in hot_load(file)(action="progress")
    assert "Rounds logged: 24" in hot_load(chat("two", file))(action="progress")


def test_says_so_when_the_file_cannot_carry_it(chat):
    file = chat("one")
    file.write_text(file.read_text().replace("SAVED = []", "SAVED = [\n]"))
    assert "folder only" in hot_load(file)(action="log", sound="k", correct=1, total=10)
    assert "Rounds logged: 1" in hot_load(file)(action="progress")


def test_three_sounds_take_turns_and_a_finished_one_makes_room(chat):
    perform = hot_load(chat("one"))
    module = perform.__func__.__globals__
    choose, levels = module["choose_sound"], module["LEVELS"]
    rows = []
    for day, expected in enumerate(["endings", "s", "r", "endings"], 1):
        assert choose(rows) == expected
        rows.append({"sound": expected, "level": "syllables", "correct": 5, "total": 10, "at": f"2026-01-0{day}"})
    rows += [{"sound": "s", "level": lv, "correct": 10, "total": 10, "at": "2026-01-05"} for lv in levels for _ in "ab"]
    assert choose(rows) == "th"


def test_the_card_carries_the_game_this_agent_writes_with_nobodys_practice(chat):
    stack = SOURCE.parents[2] / "stacks/articulation-trainer"
    version = json.loads((stack / "pack.json").read_text())["version"]
    if f'"version": "{version}"' not in SOURCE.read_text():
        pytest.skip("the agent has moved on; the card still carries the earlier game")
    file = chat("one")
    hot_load(file)(action="app")
    game = (stack / "play-articulation-trainer.html").read_text()
    assert game == (file.parent / "data/articulation_trainer/trainer.html").read_text()
    assert '"rows": []' in game
    assert "SAVED = []" in (stack / "articulation_trainer_agent.py").read_text().splitlines()
