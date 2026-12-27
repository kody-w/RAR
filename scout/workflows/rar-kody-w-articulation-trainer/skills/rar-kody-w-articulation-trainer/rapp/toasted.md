---
name: "rar-kody-w-articulation-trainer"
description: "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, carries your scores and next level inside its own file, and opens a record-and-compare trainer page."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/articulation_trainer_agent", "rar_sha256": "e34b58b6286a13da990611273c335db1c7cac25e810d8458c7dc5393e0a98ebd", "source_kind": "rar-agent", "source_commit": "bd9eba12772a5bb98267993e781f07f726fe668e", "version": "1.1.0", "author": "Kody Wildfeuer", "tags": ["articulation", "speech", "pronunciation", "diction", "public-speaking", "rapplication"]}
---

Articulation Trainer: practice saying English speech sounds clearly.

Ask things like:
  "Give me a five minute articulation warm-up"
  "I want to work on my R sound"
  "Here is what dictation heard when I read that line. What did I miss?"
  "I got 8 out of 10 on S words" / "How is my practice going?"
  "Open the articulation trainer"

One file, standard library only, no network, no keys. It holds:
  * a drill bank: 20 targets, each with a placement cue, syllables, words by
    position, phrases, a sentence, a tongue twister and sound-alike pairs;
  * a practice log (JSON) that decides when to move up a level;
  * a trainer page (action="app"): one offline HTML file with a model voice,
    record-and-compare, scoring, and a copyable result the agent can import.

This file carries your practice. After every logged round the agent writes your
rounds into the SAVED line below, in the installed copy of this file. Hot-load that
copy in any other chat or Brainstem and your levels, history and trainer page come
with it. So the file is personal once used: share the catalog's copy, not yours.

A second copy of the log and the trainer page live in
$BRAINSTEM_DATA_DIR/articulation_trainer when that is set, else
~/.brainstem/articulation_trainer. Updating the agent keeps your practice, because
the two copies are always joined, by round.

Limits: this is practice, not assessment or therapy. `check` compares words in a
transcript; it cannot hear you, and dictation both fixes and invents mistakes.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Default: session. To open the trainer, use app.",
      "enum": [
        "session",
        "sounds",
        "lesson",
        "check",
        "log",
        "progress",
        "app",
        "save",
        "import",
        "reset"
      ],
      "type": "string"
    },
    "confirm": {
      "description": "reset: leave out at first. The answer names a number; send it only after the person then says yes.",
      "type": "integer"
    },
    "correct": {
      "description": "log: tries that sounded right.",
      "type": "integer"
    },
    "data": {
      "description": "import: the text copied from the trainer page.",
      "type": "string"
    },
    "heard": {
      "description": "check: the dictation transcript, unedited.",
      "type": "string"
    },
    "level": {
      "description": "Default: the next level from the log.",
      "enum": [
        "syllables",
        "words",
        "phrases",
        "sentences",
        "twister"
      ],
      "type": "string"
    },
    "minutes": {
      "description": "Session length, 3 to 30. Default 5.",
      "type": "integer"
    },
    "position": {
      "description": "Where the sound sits in a word.",
      "enum": [
        "initial",
        "medial",
        "final"
      ],
      "type": "string"
    },
    "sound": {
      "description": "One of: . th is think, dh is this. Use endings for mumbling or general clarity. log: the sound just practiced in this chat.",
      "type": "string"
    },
    "target": {
      "description": "check: the line the person meant to say.",
      "type": "string"
    },
    "total": {
      "description": "log: tries in all.",
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `articulation_trainer_agent.py` and embedded as the fenced Python below (sha256 e34b58b6286a13da…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `articulation_trainer_agent.py` first:

```bash
python3 articulation_trainer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 articulation_trainer_agent.py   # or on stdin
python3 articulation_trainer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/articulation_trainer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/articulation_trainer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/articulation_trainer_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Articulation Trainer: practice saying English speech sounds clearly.

Ask things like:
  "Give me a five minute articulation warm-up"
  "I want to work on my R sound"
  "Here is what dictation heard when I read that line. What did I miss?"
  "I got 8 out of 10 on S words" / "How is my practice going?"
  "Open the articulation trainer"

One file, standard library only, no network, no keys. It holds:
  * a drill bank: 20 targets, each with a placement cue, syllables, words by
    position, phrases, a sentence, a tongue twister and sound-alike pairs;
  * a practice log (JSON) that decides when to move up a level;
  * a trainer page (action="app"): one offline HTML file with a model voice,
    record-and-compare, scoring, and a copyable result the agent can import.

This file carries your practice. After every logged round the agent writes your
rounds into the SAVED line below, in the installed copy of this file. Hot-load that
copy in any other chat or Brainstem and your levels, history and trainer page come
with it. So the file is personal once used: share the catalog's copy, not yours.

A second copy of the log and the trainer page live in
$BRAINSTEM_DATA_DIR/articulation_trainer when that is set, else
~/.brainstem/articulation_trainer. Updating the agent keeps your practice, because
the two copies are always joined, by round.

Limits: this is practice, not assessment or therapy. `check` compares words in a
transcript; it cannot hear you, and dictation both fixes and invents mistakes.
"""

import ast
import contextlib
import difflib
import json
import os
import re
import shutil
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:
            def __init__(self, name, metadata):
                self.name = name
                self.metadata = metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/articulation_trainer_agent",
    "version": "1.1.0",
    "display_name": "Articulation Trainer",
    "description": (
        "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, "
        "carries your scores and next level inside its own file, and opens a record-and-compare trainer page."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["articulation", "speech", "pronunciation", "diction", "public-speaking", "rapplication"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "session", "sound": "r", "minutes": 5}},
}

# Your practice: [id, sound, level, correct, total, when]. The agent rewrites this one line; leave it on one line.
SAVED = []

LEVELS = ("syllables", "words", "phrases", "sentences", "twister")
POSITIONS = ("initial", "medial", "final")
PASS_MARK = 0.8      # share right that counts as a pass
PASS_ROUNDS = 2      # passes in a row, at PASS_ITEMS or more tries each, to move up
PASS_ITEMS = 5
VOWELS = ("ah", "ee", "oo", "ay", "oh")
DISCLAIMER = ("Practice only, not an assessment. If a sound stays hard, if speech changes suddenly, "
              "or if speaking hurts, see a speech-language pathologist or doctor.")


def _s(label, cue, initial, medial, final, phrases, sentence, twister, pairs, spell=None):
    return {
        "label": label, "cue": cue,
        "words": {"initial": initial.split(), "medial": medial.split(), "final": final.split()},
        "phrases": [p.strip() for p in phrases.split("|")],
        "sentences": [p.strip() for p in sentence.split("|")],
        "twister": twister,
        "pairs": [p.split("/") for p in pairs.split()],
        "spell": spell,
    }


SOUNDS = {
    "p": _s("P as in pie", "Press both lips together, let air build, then pop it open. No voice: a hand at your lips feels a puff.",
            "pie pen park pocket", "happy paper open apple", "cup map sleep stop",
            "a paper cup|a happy puppy|stop and park", "Please put the paper cup on top.|Pam kept a pen in her pocket.",
            "Peter Piper picked a peck of pickled peppers.", "pie/buy pack/back cap/cab"),
    "b": _s("B as in boy", "Same lips as P, but switch your voice on. Your throat buzzes and there is almost no puff.",
            "boy bed big basket", "baby rabbit table number", "cab web job tub",
            "a big basket|the baby's bed|grab the tub", "Bob brought a big blue bag.|The rabbit hid by the table.",
            "Betty bought a bit of better butter.", "buy/pie berry/very cab/cap"),
    "t": _s("T as in tie", "Tongue tip on the ridge just behind your top teeth. Hold the air, then release it crisply.",
            "tie ten top table", "attack hotel return guitar", "cat hot light seat",
            "ten hot teas|sit tight|the hotel table", "Tell Tom to take the last seat.|It took ten minutes to get a ticket.",
            "Two tiny tigers took two taxis to town.", "tie/die ten/den seat/seed"),
    "d": _s("D as in dog", "Same spot as T, with your voice on. Finish the D at the end of a word: do not let it fade.",
            "dog day door dinner", "today ladder middle under", "red bed food road",
            "a red door|a good day|under the bed", "Dad had dinner at the red diner.|The dog hid under the bed.",
            "Did Dad's dog dig a dozen deep ditches?", "die/tie seed/seat day/they"),
    "k": _s("K as in key", "Lift the back of your tongue to the soft palate, tip down, then release a burst of air.",
            "key cat cup kitchen", "bacon pocket cookie walking", "book back lake milk",
            "a cup of milk|back to work|cook the bacon", "Kate can cook a cake.|Pack the book in the black backpack.",
            "How can a clam cram in a clean cream can?", "key/tea coat/goat back/bag"),
    "g": _s("G as in go", "Same place as K, with your voice on. Feel the buzz before the tongue lets go.",
            "go gate game garden", "tiger wagon sugar again", "bag dog leg big",
            "a big bag|go again|the garden gate", "Greg got a good game.|The dog dug a big hole again.",
            "Green glass globes glow greenly.", "goat/coat bag/back gate/date"),
    "f": _s("F as in fan", "Rest your top teeth lightly on your bottom lip and blow a steady stream. No voice.",
            "fan five foot family", "coffee before office muffin", "leaf off laugh knife",
            "five coffees|half off|a funny laugh", "Fay found four fresh figs.|The coffee is left in the office.",
            "Four furious friends fought for the phone.", "fan/van fast/past leaf/leave"),
    "v": _s("V as in van", "Teeth on lip as for F, then add voice. The lip should tickle.",
            "van very voice visit", "over seven river never", "five love give move",
            "a very old van|over the river|give five", "Vera never drives over seven miles.|Give every visitor a seat.",
            "Vivid violet vines wove over Vera's velvet vest.", "van/fan very/berry vest/west"),
    "th": _s("TH as in think (no voice)", "Put your tongue tip lightly between your teeth and blow over it. The air keeps flowing.",
             "think three thumb thank", "bathtub nothing birthday author", "bath mouth both teeth",
             "three thin books|both teeth|thank you for nothing", "Beth thinks it is her fourth birthday.|I thought both baths were free.",
             "Thirty-three thieves thought they thrilled the throne on Thursday.",
             "think/sink three/free thin/tin mouth/mouse bath/bass", "th"),
    "dh": _s("TH as in this (voiced)", "Tongue between the teeth as in think, but hum. You should feel the tip buzz.",
             "this they that those", "mother weather other father", "breathe smooth bathe clothe",
             "this and that|the other brother|breathe in", "They gathered their other clothes.|This weather bothers my mother.",
             "Whether the weather be fine, or whether the weather be not.",
             "they/day those/doze then/den breathe/breeze", "th"),
    "s": _s("S as in sun", "Teeth close together, tongue behind them and not between, sides up against the top molars. Send a thin stream of air down the middle.",
            "sun sit soup seven", "lesson pencil basic answer", "bus face house class",
            "a sunny seat|six pencils|yes, of course", "Sue saw six students at the bus stop.|The class sits in the house.",
            "Six slippery snails slid slowly seaward.", "sip/ship sink/think sue/zoo pass/path"),
    "z": _s("Z as in zoo", "Make an S, then turn your voice on. A finger on your throat should feel it buzz.",
            "zoo zip zero zone", "busy music easy lazy", "nose buzz eyes cheese",
            "a busy zoo|easy music|close your eyes", "Zoe is busy at the zoo.|His nose is always cold.",
            "Zany zebras zigzag through the zoo.", "zoo/sue zip/sip eyes/ice"),
    "sh": _s("SH as in shoe", "Round your lips a little and pull the tongue back from where S is made. Wide, soft air: shhh.",
             "shoe ship shop shower", "washing nation machine ocean", "fish wash push fresh",
             "fresh fish|a shiny shoe|push the machine", "She should wash the dishes.|The ship crossed the ocean.",
             "She sells seashells by the seashore.", "ship/sip shoe/sue shop/chop"),
    "ch": _s("CH as in chair", "Start with the tongue stopped as for T, then release into SH. One quick sound.",
             "chair cheese chin chicken", "teacher kitchen picture matches", "watch lunch beach each",
             "a cheese lunch|watch the teacher|each chair", "Charlie chose cheese for lunch.|The teacher watched each match.",
             "Chester chewed a chunk of cheap cheddar cheese.", "chop/shop chin/gin chair/share"),
    "j": _s("J as in jam", "Same movement as CH with your voice on.",
            "jam job juice giant", "magic pajamas danger angel", "age page bridge orange",
            "orange juice|a huge job|magic pajamas", "Jane enjoys orange juice.|George turned the page.",
            "Jolly jugglers juggle jars of jam.", "gin/chin jeep/cheap jet/yet"),
    "l": _s("L as in light", "Tongue tip on the ridge behind your top teeth, voice on, air passing round the sides. At the end of a word, still lift the tip.",
            "light leg lunch lemon", "yellow color hello balloon", "ball feel school apple",
            "a little light|yellow balloons|feel the ball", "Lily will call Bill at school.|I would love a little lemon.",
            "Red lorry, yellow lorry, red lorry, yellow lorry.", "light/right lead/weed fly/fry"),
    "r": _s("R as in red", "Bunch your tongue up and back, or curl the tip up, without touching the roof. Sides press the back teeth. Keep the lips from doing the work.",
            "red run rain road", "carrot story very around", "car door four ear",
            "a red car|around the corner|a rainy road", "Rory ran around the red barn.|Four carrots are near the door.",
            "Rhys watched Ross switch his Irish wristwatch for a Swiss wristwatch.", "red/wed right/light rake/wake"),
    "ng": _s("NG as in sing", "Back of the tongue up as for G, but let the sound hum through your nose. Do not add a hard G or slide to N.",
             "", "singer hanging longing ringing", "sing long morning reading",
             "a long morning|singing and ringing|bring nothing", "I am reading and writing this morning.|The king is bringing a long string.",
             "Swimming, singing, springing, swinging: strong young things.", "sing/sin thing/thin wing/win"),
    "clusters": _s("Consonant clusters", "Say every consonant, slowly, without slipping a vowel in between: s-t-r, not suh-tuh-ruh. Then speed up.",
                   "street splash scratch three", "instruct explain monster hundred", "texts asked months strengths",
                   "the next street|six strong texts|twelve months", "She asked for the next three texts.|The monster splashed across the street.",
                   "The sixth sick sheikh's sixth sheep's sick.", "street/treat asked/ask texts/text"),
    "endings": _s("Crisp word endings", "Finish the last consonant of each word before starting the next. This is the quickest win for sounding clear.",
                  "", "", "last went hold find kept world test friend",
                  "hold the test|went last|find a friend", "I told my friend that we kept the best gift.|The guest just left the last desk.",
                  "The best test guests rest just west of the coast.", "cold/coal guest/guess mind/mine"),
}

ALIASES = {
    "voiceless th": "th", "voiced th": "dh", "soft th": "th", "hard th": "dh", "lisp": "s", "c": "k",
    "ing": "ng", "blends": "clusters", "cluster": "clusters", "blend": "clusters", "ending": "endings",
    "final consonants": "endings", "mumbling": "endings", "clarity": "endings", "diction": "endings",
}

WARMUP = [
    "Breathe in low for 4 counts, out on a steady 'sss' for 8. Twice.",
    "Lip trills (brrr) for 10 seconds, gliding low to high.",
    "Big slow chewing with lips closed, then 5 wide yawns and tight puckers.",
    "'puh-tuh-kuh' 10 times: even first, fast second.",
]

ACTIONS = ("session", "sounds", "lesson", "check", "log", "progress", "app", "save", "import", "reset")


class TrainerError(Exception):
    """A problem worth telling the person about in one line."""


# --- drills ---------------------------------------------------------------

def find_sound(text):
    key = re.sub(r"\s+", " ", re.sub(r"[/\[\]\"'-]", " ", str(text or "").lower())).strip()
    key = re.sub(r"^the | sounds?$", "", key).strip()
    key = ALIASES.get(key, key)
    if key not in SOUNDS:
        raise TrainerError(f"I have no drills for '{text}'. Pick one of: {', '.join(SOUNDS)}.")
    return key


def syllables(key):
    if key == "clusters":
        return ["strah", "stree", "sploo", "skray", "throh"]
    if key == "endings":
        return ["aht", "eed", "ook", "ayst", "ohld"]
    spell = SOUNDS[key]["spell"] or key
    if key == "ng":
        return [v + spell for v in VOWELS]
    return [spell + v for v in VOWELS] + [v + spell for v in VOWELS[:3]]


def items_for(key, level, position=None):
    sound = SOUNDS[key]
    if level == "syllables":
        return syllables(key)
    if level == "words":
        if position:
            words = sound["words"][position]
            if not words:
                raise TrainerError(f"'{key}' has no {position} words. Try another position.")
            return list(words)
        return [w for p in POSITIONS for w in sound["words"][p]]
    if level == "twister":
        return [sound["twister"]]
    return list(sound[level])


# --- practice log -----------------------------------------------------------

def data_dir():
    root = os.environ.get("BRAINSTEM_DATA_DIR")
    base = Path(root).expanduser() if root else Path.home() / ".brainstem"
    return base / "articulation_trainer"


@contextlib.contextmanager
def locked():
    """One writer at a time, across threads and processes, where the system offers file locks."""
    folder = data_dir()
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / ".lock", "w") as handle:
        try:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX)
        except ImportError:
            pass
        yield


SAVED_LINE = re.compile(rb"^SAVED = (\[.*\])\r?$", re.M)


def carried():
    """The rounds inside this file, read fresh from disk. Rows that make no sense are skipped."""
    try:
        found = SAVED_LINE.search(Path(__file__).read_bytes())
        rows = json.loads(found.group(1)) if found else []
    except (OSError, ValueError, NameError):
        return []
    good = []
    for row in rows:
        with contextlib.suppress(TrainerError, TypeError):
            good.append(clean_row(dict(zip(("id", "sound", "level", "correct", "total", "at"), row))))
    return good


def carry(rows):
    """Write the rounds into this file's SAVED line and nothing else. False when the file cannot be changed."""
    try:
        path = Path(__file__).resolve()
        old = path.read_bytes()
        line = json.dumps([[r["id"], r["sound"], r["level"], r["correct"], r["total"], r["at"]] for r in rows]).encode()
        new, count = SAVED_LINE.subn(lambda m: b"SAVED = " + line, old)
        if count != 1:
            return False
        ast.parse(new)
        if new != old:
            write_atomic(path, new.decode("utf-8"))
        return True
    except (OSError, ValueError, SyntaxError, NameError):
        return False


def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        if path.exists():
            shutil.copymode(path, tmp)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def clean_row(row):
    """A valid log row, or TrainerError. Everything read or imported passes here."""
    if not isinstance(row, dict):
        raise TrainerError("Each result must be an object.")
    sound, level = row.get("sound"), row.get("level")
    if sound not in SOUNDS or level not in LEVELS:
        raise TrainerError("A result needs a known sound and level.")
    correct, total = whole(row.get("correct"), "correct"), whole(row.get("total"), "total")
    if not (0 < total <= 1000 and 0 <= correct <= total):
        raise TrainerError("Scores need total from 1 to 1000 and correct between 0 and total.")
    try:
        at = datetime.fromisoformat(str(row.get("at")).replace("Z", "+00:00"))
    except ValueError:
        raise TrainerError("A result has a bad date.") from None
    if at.tzinfo is None:
        at = at.replace(tzinfo=timezone.utc)
    return {"id": str(row.get("id") or uuid.uuid4().hex)[:64], "sound": sound, "level": level,
            "correct": correct, "total": total,
            "at": at.astimezone(timezone.utc).isoformat(timespec="seconds")}


def whole(value, name):
    try:
        if isinstance(value, bool) or float(value) != int(float(value)):
            raise ValueError
        return int(float(value))
    except (TypeError, ValueError, OverflowError):
        raise TrainerError(f"'{name}' must be a whole number.") from None


def load_rows():
    path = data_dir() / "log.json"
    try:
        kept = json.loads(path.read_text(encoding="utf-8"))["rows"] if path.exists() else []
        rows = {r["id"]: r for r in carried() + [clean_row(r) for r in kept]}
        return sorted(rows.values(), key=lambda r: r["at"])
    except (ValueError, KeyError, TypeError, TrainerError) as exc:
        raise TrainerError(f"The practice log at {path} is damaged, so I left it alone. "
                           f"Fix or move that file, then try again. ({exc})") from None


def save_rows(rows):
    write_atomic(data_dir() / "log.json", json.dumps({"schema": "articulation-log/1", "rows": rows}, indent=1))
    return carry(rows)


NOT_CARRIED = " It is in the practice folder only: I could not write to my own file, so moving the file will not bring it."


def level_for(rows, key):
    """First level not yet passed: the last PASS_ROUNDS full rounds must all pass."""
    for level in LEVELS:
        full = [r for r in rows if r["sound"] == key and r["level"] == level and r["total"] >= PASS_ITEMS]
        last = full[-PASS_ROUNDS:]
        if len(last) < PASS_ROUNDS or any(r["correct"] / r["total"] < PASS_MARK for r in last):
            return level
    return LEVELS[-1]


def recent_score(rows, key):
    last = [r for r in rows if r["sound"] == key][-3:]
    return sum(r["correct"] for r in last) / sum(r["total"] for r in last) if last else None


def choose_sound(rows):
    """The practiced sound with the lowest recent score; word endings when nothing is logged."""
    practiced = {r["sound"] for r in rows}
    return min(sorted(practiced), key=lambda k: recent_score(rows, k)) if practiced else "endings"


# --- transcript check ---------------------------------------------------------

def words_in(text):
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", str(text).lower().replace("\u2019", "'"))


def compare(target, heard):
    """Word alignment: (matched count, [(wanted, got)], [extra words])."""
    want, got = words_in(target), words_in(heard)
    matched, missed, extra = 0, [], []
    for tag, a, b, c, d in difflib.SequenceMatcher(None, want, got, autojunk=False).get_opcodes():
        if tag == "equal":
            matched += b - a
            continue
        left, right = want[a:b], got[c:d]
        for i, word in enumerate(left):
            missed.append((word, right[i] if i < len(right) else ""))
        extra.extend(right[len(left):])
    return matched, missed, extra


def sound_hint(wanted, got):
    """Name a sound only when the swap is a known sound-alike pair or a dropped ending."""
    for key, sound in SOUNDS.items():
        if [wanted, got] in sound["pairs"]:
            return key
    if got and wanted != got and wanted.startswith(got) and len(wanted) - len(got) <= 2 and wanted[-1] not in "aeiouwy":
        return "endings"
    return ""


# --- agent ------------------------------------------------------------------

class ArticulationTrainerAgent(BasicAgent):
    def __init__(self):
        self.name = "ArticulationTrainer"
        self.metadata = {
            "name": self.name,
            "description": (
                "Speech articulation coach for clear English. Use when someone wants to speak more clearly, stop "
                "mumbling, warm up their voice before talking, or practice a sound (R, S, TH...), pronunciation or "
                "tongue twisters. Call it for every tongue twister or drill request; never make up your own. Also use it, with action check, whenever someone says what they meant to say and what "
                "their phone, dictation or a listener heard instead; do not work that out yourself. "
                "session = timed plan; lesson = drills for one sound; check = compare those two lines; log = save a score; progress = history and next step; app = open, show "
                "or launch the trainer or its page; import = load results copied from that page; save = take the practice "
                "to another chat or Brainstem; reset = erase the practice log: call it at once when asked, since the "
                "first call only asks the person; sounds = list. "
                "Never diagnose. Show drills word for word."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": list(ACTIONS), "description": "Default: session. To open the trainer, use app."},
                    "sound": {"type": "string", "description": "One of: " + ", ".join(SOUNDS) + ". th is think, dh is this. "
                              "Use endings for mumbling or general clarity. log: the sound just practiced in this chat."},
                    "level": {"type": "string", "enum": list(LEVELS), "description": "Default: the next level from the log."},
                    "position": {"type": "string", "enum": list(POSITIONS), "description": "Where the sound sits in a word."},
                    "minutes": {"type": "integer", "description": "Session length, 3 to 30. Default 5."},
                    "target": {"type": "string", "description": "check: the line the person meant to say."},
                    "heard": {"type": "string", "description": "check: the dictation transcript, unedited."},
                    "correct": {"type": "integer", "description": "log: tries that sounded right."},
                    "total": {"type": "integer", "description": "log: tries in all."},
                    "data": {"type": "string", "description": "import: the text copied from the trainer page."},
                    "confirm": {"type": "integer", "description": "reset: leave out at first. The answer names a number; send it only after the person then says yes."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs) -> str:
        action = str(kwargs.get("action") or "session").strip().lower()
        if action not in ACTIONS:
            return f"Unknown action '{action}'. Use one of: {', '.join(ACTIONS)}."
        try:
            if action in ("log", "import", "reset"):
                with locked():
                    return getattr(self, "do_" + action)(kwargs)
            return getattr(self, "do_" + action)(kwargs)
        except TrainerError as exc:
            return str(exc)
        except OSError as exc:
            return f"Nothing was saved: I could not use the practice folder {data_dir()} ({exc})."

    @staticmethod
    def pick(kwargs, name, allowed):
        value = str(kwargs.get(name) or "").strip().lower()
        if value and value not in allowed:
            raise TrainerError(f"'{name}' must be one of: {', '.join(allowed)}.")
        return value or None

    def do_sounds(self, kwargs):
        return "Sounds you can train:\n" + "\n".join(f"- {k}: {s['label']}" for k, s in SOUNDS.items())

    def do_lesson(self, kwargs):
        rows = load_rows()
        key = find_sound(kwargs["sound"]) if kwargs.get("sound") else choose_sound(rows)
        position = self.pick(kwargs, "position", POSITIONS)
        level = self.pick(kwargs, "level", LEVELS) or ("words" if position else level_for(rows, key))
        sound = SOUNDS[key]
        lines = [f"{sound['label']}: {level}" + (f" ({position})" if position and level == "words" else ""),
                 f"How: {sound['cue']}", "", "Say each one slowly, then at normal speed:"]
        lines += [f"- {item}" for item in items_for(key, level, position)]
        lines += ["", "Tell the difference: " + ", ".join(f"{a} / {b}" for a, b in sound["pairs"]),
                  "", "Record yourself, listen back, and count the clear ones. Tell me the score, "
                  "for example '8 out of 10', and I will log it.", DISCLAIMER]
        return "\n".join(lines)

    def do_session(self, kwargs):
        rows = load_rows()
        key = find_sound(kwargs["sound"]) if kwargs.get("sound") else choose_sound(rows)
        minutes = whole(kwargs["minutes"], "minutes") if kwargs.get("minutes") is not None else 5
        if not 3 <= minutes <= 30:
            raise TrainerError("'minutes' must be between 3 and 30.")
        level = self.pick(kwargs, "level", LEVELS) or level_for(rows, key)
        sound = SOUNDS[key]
        warm = max(1, round(minutes * 0.2))
        close = max(1, round(minutes * 0.2))
        why = "" if kwargs.get("sound") else (
            " (your lowest recent score)" if rows else " (a good place to start; name a sound to change it)")
        lines = [f"{minutes} minute session: {sound['label']}{why}", "", f"1. Warm up, {warm} min"]
        lines += [f"   - {step}" for step in WARMUP[:max(2, min(4, warm + 1))]]
        lines += ["", f"2. Drill {level}, {minutes - warm - close} min", f"   How: {sound['cue']}"]
        lines += [f"   - {item}" for item in items_for(key, level)]
        lines += ["   Go round again until time is up. Aim for 10 scored tries.", "",
                  f"3. Finish, {close} min", f"   - {sound['twister'] if level != 'twister' else sound['sentences'][0]}",
                  "   Slow and exact first. Speed only counts if it stays clear.", "",
                  "Then tell me how many of your 10 tries were clear, and I will log it.", DISCLAIMER]
        return "\n".join(lines)

    def do_check(self, kwargs):
        target, heard = kwargs.get("target"), kwargs.get("heard")
        if not words_in(target or "") or not words_in(heard or ""):
            raise TrainerError("I need 'target' (the line you meant to say) and 'heard' (what dictation wrote).")
        matched, missed, extra = compare(target, heard)
        total = matched + len(missed)
        lines = [f"Dictation caught {matched} of {total} words."]
        hints = []
        for wanted, got in missed:
            key = sound_hint(wanted, got)
            lines.append(f"- '{wanted}' " + (f"came out as '{got}'" if got else "was not heard")
                         + (f": possible {SOUNDS[key]['label']} slip" if key else ""))
            if key and key not in hints:
                hints.append(key)
        if extra:
            lines.append("Extra words heard: " + ", ".join(extra))
        for key in hints:
            lines.append(f"Try this for {SOUNDS[key]['label']}: {SOUNDS[key]['cue']}")
        lines.append("This compares words, not sound. Dictation can fix your slips or add its own, so "
                     "trust a recording and a listener over it. I have not logged this as a score.")
        return "\n".join(lines)

    def do_log(self, kwargs):
        if not kwargs.get("sound"):
            raise TrainerError("Which sound was that score for?")
        rows, key = load_rows(), find_sound(kwargs["sound"])
        before = level_for(rows, key)
        row = clean_row({"sound": key, "level": self.pick(kwargs, "level", LEVELS) or before,
                         "correct": kwargs.get("correct"), "total": kwargs.get("total"),
                         "at": datetime.now(timezone.utc).isoformat()})
        rows.append(row)
        kept = "" if save_rows(rows) else NOT_CARRIED
        after = level_for(rows, key)
        text = f"Logged {row['correct']}/{row['total']} on {SOUNDS[key]['label']}, {row['level']}.{kept} "
        if LEVELS.index(after) > LEVELS.index(before):
            return text + f"You passed {before}. Next level: {after}."
        return text + f"Current level: {after}. " + self.rule()

    @staticmethod
    def rule():
        return (f"To move up, score {PASS_MARK:.0%} or better in {PASS_ROUNDS} rounds in a row "
                f"of at least {PASS_ITEMS} tries.")

    def do_progress(self, kwargs):
        rows = load_rows()
        if not rows:
            return "No practice logged yet. Ask for a session, then tell me your score."
        only = find_sound(kwargs["sound"]) if kwargs.get("sound") else None
        keys = [only] if only else [k for k in SOUNDS if any(r["sound"] == k for r in rows)]
        lines = [f"Rounds logged: {len(rows)}. Days practiced: {len({r['at'][:10] for r in rows})}."]
        for key in keys:
            mine = [r for r in rows if r["sound"] == key]
            if not mine:
                lines.append(f"- {SOUNDS[key]['label']}: nothing logged yet")
                continue
            lines.append(f"- {SOUNDS[key]['label']}: level {level_for(rows, key)}, last 3 rounds "
                         f"{recent_score(rows, key):.0%}, last practiced {mine[-1]['at'][:10]}")
        lines += [f"Next up: {SOUNDS[only or choose_sound(rows)]['label']}.", self.rule()]
        return "\n".join(lines)

    def do_import(self, kwargs):
        raw = kwargs.get("data")
        try:
            data = json.loads(raw) if isinstance(raw, str) else raw
            incoming = [clean_row(r) for r in data["rows"]]
        except (ValueError, KeyError, TypeError):
            raise TrainerError("That is not a trainer result. On the page, press 'Copy results' and paste all of it.") from None
        rows = load_rows()
        seen, added = {r["id"] for r in rows}, 0
        for row in incoming:
            if row["id"] not in seen:
                seen.add(row["id"])
                rows.append(row)
                added += 1
        kept = "" if not added or save_rows(sorted(rows, key=lambda r: r["at"])) else NOT_CARRIED
        return f"Imported {added} new rounds, skipped {len(incoming) - added} already logged.{kept}"

    def do_save(self, kwargs):
        with locked():
            rows = load_rows()
            if not rows:
                return "There is no practice to take along yet."
            if not save_rows(rows):
                raise TrainerError(f"I could not write to my own file, so it cannot carry your practice. "
                                   f"The log is safe in {data_dir()}.")
        return (f"This file carries all {len(rows)} rounds: {Path(__file__).resolve()}\nCopy it into the agents folder of any "
                "other Brainstem, or give it to another chat, and your practice comes with it. It is personal: "
                "do not publish this copy.")

    def do_app(self, kwargs):
        bank = {k: {"label": s["label"], "cue": s["cue"], "pairs": s["pairs"],
                    "items": {level: items_for(k, level) for level in LEVELS}} for k, s in SOUNDS.items()}
        blob = json.dumps({"sounds": bank, "levels": LEVELS, "rows": load_rows(), "note": DISCLAIMER,
                           "mark": PASS_MARK, "rounds": PASS_ROUNDS, "min": PASS_ITEMS})
        path = data_dir() / "trainer.html"
        write_atomic(path, PAGE.replace("__DATA__", blob.replace("<", "\\u003c")))
        return (f"Trainer page ready: {path}\nOpen it in a browser: {path.resolve().as_uri()}\n"
                "It works offline. Recordings stay in the page and are gone when you close it. "
                "When you finish, press 'Copy results' and paste them here so I can log them.")

    def do_reset(self, kwargs):
        # The number is the round count, so a model cannot confirm on the person's behalf before it has asked.
        count = len(load_rows())
        if not count:
            return "There is no practice logged, so there is nothing to erase."
        if isinstance(kwargs.get("confirm"), bool) or str(kwargs.get("confirm")) != str(count):
            return (f"Nothing is erased yet. This erases all {count} logged rounds for good. Stop and ask the person if they "
                    f"are sure. Only after they answer yes in a new message, call reset with confirm={count}.")
        if not carry([]):
            raise TrainerError("Nothing was erased: I could not clear the practice carried in my own file.")
        path = data_dir() / "log.json"
        if path.exists():
            path.unlink()
        return "Practice log erased, here and in this file. Rounds saved by the trainer page, and other copies of this file, are not affected."


PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Articulation Trainer</title><meta name="claude:search" content="A speech practice trainer for clear English. Pick a sound, hear a word, record yourself, compare, and score ten tries. Levels run from syllables to tongue twisters. Pronunciation, diction, speech drills.">
<style>
:root{color-scheme:light dark;--bg:#eef3f1;--card:#fff;--ink:#14302b;--dim:#55706a;--line:#c9d8d3;--go:#0b6b57;--on:#fff;--miss:#a33a1f}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0e1b18;--card:#162824;--ink:#e6f1ed;--dim:#9bb5ae;--line:#2d4640;--go:#6fd3b8;--on:#08251e;--miss:#f39a80}}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark;--bg:#0e1b18;--card:#162824;--ink:#e6f1ed;--dim:#9bb5ae;--line:#2d4640;--go:#6fd3b8;--on:#08251e;--miss:#f39a80}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:1000px;margin:auto;padding:20px 16px 48px;display:grid;gap:24px;grid-template-columns:230px minmax(0,1fr)}
h1{font-size:20px;margin:0;grid-column:1/-1}h2{font-size:15px;margin:0 0 8px}p{margin:0}
button,select{font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:9px 14px;min-height:44px;cursor:pointer}
button:hover:not(:disabled){border-color:var(--go)}button:disabled{opacity:.45;cursor:default}
:focus-visible{outline:3px solid var(--go);outline-offset:2px}
#sounds{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}#sounds button{padding:6px 2px;font-weight:600}
#sounds .wide{grid-column:span 2}[aria-pressed=true]{background:var(--go)!important;color:var(--on);border-color:var(--go)}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
#card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px}
#cue{color:var(--dim);max-width:62ch;margin:4px 0 16px}
#item{min-height:190px;display:grid;place-items:center;text-align:center;font-weight:650;line-height:1.2;overflow-wrap:anywhere;padding:16px 0;text-wrap:balance}
.short{font-size:clamp(44px,10vw,84px)}.long{font-size:clamp(26px,4.6vw,40px)}
#good{background:var(--go);color:var(--on);border-color:var(--go)}#bad{color:var(--miss);border-color:var(--miss)}
.score{margin-top:16px;padding-top:16px;border-top:1px solid var(--line)}.score button{flex:1 1 130px;font-weight:600}
#count,#say,.dim{color:var(--dim);font-size:14px}#count{margin-top:10px}#say{min-height:42px;margin-top:12px}
table{border-collapse:collapse;width:100%;font-size:14px}td,th{text-align:left;padding:7px 8px 7px 0;border-bottom:1px solid var(--line)}
td{font-variant-numeric:tabular-nums}section+section{margin-top:24px}textarea{width:100%;height:90px;margin-top:8px}
@media(max-width:720px){main{grid-template-columns:minmax(0,1fr)}#sounds{grid-template-columns:repeat(6,1fr)}}
</style></head><body><main>
<h1>Articulation Trainer</h1>
<nav aria-label="Sounds"><h2>Pick a sound</h2><div id="sounds"></div></nav>
<div><section id="card">
<h2 id="label"></h2><p id="cue"></p>
<div class="row" id="levels" role="group" aria-label="Level"></div>
<div id="item" aria-live="polite"></div>
<div class="row"><button id="hear">Hear it</button><button id="rec">Record</button><button id="play" disabled>Play mine</button>
<label class="dim">Voice speed <select id="rate"><option value=".6">Slow</option><option value=".9" selected>Normal</option></select></label></div>
<div class="row score"><button id="good">Sounded clear</button><button id="bad">Not yet</button><button id="skip">Skip</button></div>
<p id="count"></p><p id="say" role="status"></p></section>
<section><h2>Sound-alikes</h2><p class="dim">Say both. A listener should be able to tell which one you meant.</p><div class="row" id="pairs" style="margin-top:8px"></div></section>
<section><h2>Your rounds</h2><div id="history"></div>
<div class="row" style="margin-top:12px"><button id="copy">Copy results</button><span class="dim" id="where"></span></div><div id="manual"></div></section>
<section><p class="dim" id="note"></p></section></div></main>
<script>
const D=__DATA__,$=id=>document.getElementById(id),KEY='articulation-trainer/1',ROUND=10;
let rows=[],saved=true,db=null;
function join(list){const ids=new Set(rows.map(r=>r.id));for(const r of list)
 if(r&&typeof r.id==='string'&&D.sounds[r.sound]&&D.levels.includes(r.level)&&r.total>0&&r.correct>=0&&r.correct<=r.total&&!isNaN(Date.parse(r.at))&&!ids.has(r.id)){ids.add(r.id);rows.push(r)}
 rows.sort((a,b)=>Date.parse(a.at)-Date.parse(b.at))}
join(D.rows);try{join(JSON.parse(localStorage.getItem(KEY)||'[]'))}catch(e){}
const S={sound:null,level:null,queue:[],item:'',good:0,total:0};let rec=null,asking=false,clip=null,player=null,take=0;
const say=t=>$('say').textContent=t;
const el=(tag,text)=>{const e=document.createElement(tag);e.textContent=text;return e};
function levelFor(k){for(const l of D.levels){const f=rows.filter(r=>r.sound===k&&r.level===l&&r.total>=D.min).slice(-D.rounds);
 if(f.length<D.rounds||f.some(r=>r.correct/r.total<D.mark))return l}return D.levels[D.levels.length-1]}
function stopAudio(){take++;if(rec&&rec.state!=='inactive')rec.stop();if(player){player.pause();player=null}
 if(window.speechSynthesis)speechSynthesis.cancel();if(clip){URL.revokeObjectURL(clip);clip=null}$('play').disabled=true;$('rec').textContent='Record'}
function deal(){stopAudio();if(!S.queue.length){S.queue=D.sounds[S.sound].items[S.level].slice();
 for(let i=S.queue.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[S.queue[i],S.queue[j]]=[S.queue[j],S.queue[i]]}
 if(S.queue.length>1&&S.queue[S.queue.length-1]===S.item)S.queue.unshift(S.queue.pop())}
 S.item=S.queue.pop();$('item').textContent=S.item;$('item').className=S.item.length<12?'short':'long';
 $('count').textContent='Try '+(S.total+1)+' of '+ROUND+'. '+S.good+' clear so far.'}
function press(box,v){for(const b of box.children)b.setAttribute('aria-pressed',b.dataset.v===v)}
function start(sound,level){S.sound=sound;S.level=level||levelFor(sound);S.queue=[];S.good=S.total=0;const s=D.sounds[sound];
 $('label').textContent=s.label;$('cue').textContent=s.cue;press($('sounds'),sound);press($('levels'),S.level);
 $('pairs').replaceChildren(...s.pairs.map(p=>{const b=el('button',p.join(' / '));b.onclick=()=>speak(p.join('. '));return b}));deal()}
// As a Claude artifact the page also keeps rounds in the person's account, so they follow them to any device or chat.
async function keep(r){await db.doc('rounds/'+r.id).set({id:r.id,sound:r.sound,level:r.level,correct:r.correct,total:r.total,at:r.at})}
async function account(){const d=window.claude&&claude.use?await claude.use('db'):null;if(!d)return;
 const have=new Set(D.rows.map(r=>r.id)),snap=await d.collection('rounds').limit(1000).get();db=d;
 const kept=snap.docs.map(x=>x.data());kept.forEach(r=>have.add(r.id));join(kept);
 for(const r of rows)if(!have.has(r.id))await keep(r);
 history();if(!S.total)start(rows.length?rows[rows.length-1].sound:S.sound);$('where').textContent='Rounds are saved to your Claude account.'}
function score(ok){S.total++;if(ok)S.good++;if(S.total<ROUND){say('');return deal()}
 const g=S.good,was=S.level,before=levelFor(S.sound);
 rows.push({id:Date.now().toString(36)+Math.random().toString(36).slice(2,10),sound:S.sound,level:was,correct:g,total:ROUND,at:new Date().toISOString()});
 try{localStorage.setItem(KEY,JSON.stringify(rows))}catch(e){saved=false}
 if(db){saved=true;keep(rows[rows.length-1]).catch(()=>say('That round was not saved to your account. Copy your results before you close the page.'))}
 const next=levelFor(S.sound),up=D.levels.indexOf(next)>D.levels.indexOf(before);start(S.sound,up?next:was);history();
 say(g+' of '+ROUND+' clear on '+was+'. '+(up?'Level passed, now on '+next+'.':'Starting another round.')+(saved?'':' This browser is not saving results, so copy them before you close the page.'))}
function speak(t){if(!window.speechSynthesis)return say('This browser has no built-in voice. Use the cue above.');
 speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-US';const v=speechSynthesis.getVoices().find(v=>v.localService&&/^en/i.test(v.lang));if(v)u.voice=v;u.rate=+$('rate').value;
 u.onerror=e=>{if(e.error!=='canceled'&&e.error!=='interrupted')say('The voice did not play. Check that this device has an English voice.')};speechSynthesis.speak(u)}
async function record(){if(rec&&rec.state==='recording'){rec.stop();return}if(asking)return;
 if(!navigator.mediaDevices||!window.MediaRecorder)return say('Recording is not available in this browser. Use a phone voice memo instead.');
 stopAudio();const mine=take;let stream;asking=true;try{stream=await navigator.mediaDevices.getUserMedia({audio:true})}
 catch(e){return say('No microphone here. If you just allowed it, press Record again. Otherwise use a phone voice memo.')}finally{asking=false}
 const free=()=>stream.getTracks().forEach(t=>t.stop());if(mine!==take)return free();
 try{const bits=[],r=rec=new MediaRecorder(stream);r.ondataavailable=e=>bits.push(e.data);
 r.onstop=()=>{free();if(mine!==take)return;clip=URL.createObjectURL(new Blob(bits,{type:r.mimeType}));$('play').disabled=false;$('rec').textContent='Record again';say('Play yours, then the model. Do they match?')};
 r.start();$('rec').textContent='Stop';say('Recording. Nothing leaves this page.')}catch(e){free();say('Recording did not start. Use a phone voice memo instead.')}}
function history(){const last=rows.slice(-8).reverse();if(!last.length)return $('history').replaceChildren(el('p','Finish a round of '+ROUND+' and it shows up here.'));
 const t=document.createElement('table'),h=t.insertRow();['Sound','Level','Clear','Date'].forEach(x=>h.append(el('th',x)));
 for(const r of last){const w=t.insertRow();[D.sounds[r.sound].label,r.level,r.correct+' of '+r.total,new Date(r.at).toLocaleDateString()].forEach(x=>w.append(el('td',x)))}$('history').replaceChildren(t)}
$('copy').onclick=async()=>{const text=JSON.stringify({rows});try{await navigator.clipboard.writeText(text);say('');$('manual').replaceChildren(el('p','Copied. Paste it to your assistant and ask it to import the results.'))}
 catch(e){const a=el('textarea',text);a.readOnly=true;a.setAttribute('aria-label','Results');$('manual').replaceChildren(el('p','Copy this text:'),a);a.select()}};
$('hear').onclick=()=>speak(S.item);$('rec').onclick=record;$('good').onclick=()=>score(true);$('bad').onclick=()=>score(false);$('skip').onclick=()=>{say('');deal()};
$('play').onclick=()=>{if(clip){if(player)player.pause();player=new Audio(clip);player.play().catch(()=>say('That recording did not play. Try again.'))}};
for(const k in D.sounds){const b=el('button',k==='th'?'think':k==='dh'?'this':k);b.dataset.v=k;b.title=D.sounds[k].label;b.setAttribute('aria-label',D.sounds[k].label);
 if(k.length>2||k==='th'||k==='dh')b.className='wide';b.onclick=()=>{say('');start(k)};$('sounds').append(b)}
for(const l of D.levels){const b=el('button',l);b.dataset.v=l;b.onclick=()=>{say('');start(S.sound,l)};$('levels').append(b)}
$('note').textContent=D.note;history();start(rows.length?rows[rows.length-1].sound:'endings');
account().catch(()=>{$('where').textContent='Your account could not be reached, so rounds stay in this browser.'});
</script></body></html>
"""


if __name__ == "__main__":
    # python articulation_trainer_agent.py '{"action": "lesson", "sound": "r"}'
    try:
        args = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {"action": "sounds"}
    except ValueError:
        args = None
    print(ArticulationTrainerAgent().perform(**args) if isinstance(args, dict)
          else 'Pass one JSON object, for example: {"action": "lesson", "sound": "r"}')
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
