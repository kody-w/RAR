---
name: "rar-kody-w-articulation-trainer"
description: "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, carries your progress inside its own file, and opens a one-tap, 3 minute practice game."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/articulation_trainer_agent", "rar_sha256": "5c311d248e7c4e51809663552dd188e69972e881e454744164111c71ab25dbf3", "source_kind": "rar-agent", "source_commit": "55cbfeb03a528ca06ac6e28b695560961e39842f", "version": "1.2.0", "author": "Kody Wildfeuer", "tags": ["articulation", "speech", "pronunciation", "diction", "public-speaking", "rapplication"]}
---

Articulation Trainer: practice saying English speech sounds clearly.

Ask things like:
  "I have a break"
  "I want to work on my R sound"
  "Here is what dictation heard when I read that line. What did I miss?"
  "I got 8 out of 10 on S words" / "How is my practice going?"
  "Open the articulation trainer"

One file, standard library only, no network, no keys. The "app" is a 3 minute game: tap
the mouth, say the word, tap when it is clear. It picks the sound, levels you up and
stops by itself. The agent coaches 20 sounds in chat and reads the same log.

This file carries your practice: each logged round is written into the SAVED line
below, in the installed copy. Hot-load that copy anywhere and your progress and game
come with it. So a used file is personal: share the catalog's copy, not yours.

A second copy of the log, and the page, live in $BRAINSTEM_DATA_DIR/articulation_trainer,
else ~/.brainstem/articulation_trainer. The two are always joined, by round.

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
      "description": "Set it when the person names one. Default: the next level.",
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
      "description": "Session length, 3 to 30. Default 3.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `articulation_trainer_agent.py` and embedded as the fenced Python below (sha256 5c311d248e7c4e51…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `articulation_trainer_agent.py` first:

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
  "I have a break"
  "I want to work on my R sound"
  "Here is what dictation heard when I read that line. What did I miss?"
  "I got 8 out of 10 on S words" / "How is my practice going?"
  "Open the articulation trainer"

One file, standard library only, no network, no keys. The "app" is a 3 minute game: tap
the mouth, say the word, tap when it is clear. It picks the sound, levels you up and
stops by itself. The agent coaches 20 sounds in chat and reads the same log.

This file carries your practice: each logged round is written into the SAVED line
below, in the installed copy. Hot-load that copy anywhere and your progress and game
come with it. So a used file is personal: share the catalog's copy, not yours.

A second copy of the log, and the page, live in $BRAINSTEM_DATA_DIR/articulation_trainer,
else ~/.brainstem/articulation_trainer. The two are always joined, by round.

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
    "version": "1.2.0",
    "display_name": "Articulation Trainer",
    "description": (
        "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, "
        "carries your progress inside its own file, and opens a one-tap, 3 minute practice game."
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
FIRST = ("endings", "s", "r", "th", "l")   # the usual trouble spots come first
PASS_MARK = 0.8      # share right that counts as a pass
PASS_ROUNDS = 2      # passes in a row, at PASS_ITEMS or more tries each, to move up
PASS_ITEMS = 5
VOWELS = ("ah", "ee", "oo", "ay", "oh")
DISCLAIMER = ("Practice only, not an assessment. If a sound stays hard, if speech changes suddenly, "
              "or if speaking hurts, see a speech-language pathologist or doctor.")


# One block a sound: key, label, cue, words (start, middle, end), phrases, sentences, tongue twister, sound-alikes,
# and, where the key is not how it is spelled, the spelling.
BANK = """
p
P as in pie
Press both lips together, let air build, then pop it open. No voice: a hand at your lips feels a puff.
pie pen park pocket
happy paper open apple
cup map sleep stop
a paper cup|a happy puppy|stop and park
Please put the paper cup on top.|Pam kept a pen in her pocket.
Peter Piper picked a peck of pickled peppers.
pie/buy pack/back cap/cab
==
b
B as in boy
Same lips as P, but switch your voice on. Your throat buzzes and there is almost no puff.
boy bed big basket
baby rabbit table number
cab web job tub
a big basket|the baby's bed|grab the tub
Bob brought a big blue bag.|The rabbit hid by the table.
Betty bought a bit of better butter.
buy/pie berry/very cab/cap
==
t
T as in tie
Tongue tip on the ridge just behind your top teeth. Hold the air, then release it crisply.
tie ten top table
attack hotel return guitar
cat hot light seat
ten hot teas|sit tight|the hotel table
Tell Tom to take the last seat.|It took ten minutes to get a ticket.
Two tiny tigers took two taxis to town.
tie/die ten/den seat/seed
==
d
D as in dog
Same spot as T, with your voice on. Finish the D at the end of a word: do not let it fade.
dog day door dinner
today ladder middle under
red bed food road
a red door|a good day|under the bed
Dad had dinner at the red diner.|The dog hid under the bed.
Did Dad's dog dig a dozen deep ditches?
die/tie seed/seat day/they
==
k
K as in key
Lift the back of your tongue to the soft palate, tip down, then release a burst of air.
key cat cup kitchen
bacon pocket cookie walking
book back lake milk
a cup of milk|back to work|cook the bacon
Kate can cook a cake.|Pack the book in the black backpack.
How can a clam cram in a clean cream can?
key/tea coat/goat back/bag
==
g
G as in go
Same place as K, with your voice on. Feel the buzz before the tongue lets go.
go gate game garden
tiger wagon sugar again
bag dog leg big
a big bag|go again|the garden gate
Greg got a good game.|The dog dug a big hole again.
Green glass globes glow greenly.
goat/coat bag/back gate/date
==
f
F as in fan
Rest your top teeth lightly on your bottom lip and blow a steady stream. No voice.
fan five foot family
coffee before office muffin
leaf off laugh knife
five coffees|half off|a funny laugh
Fay found four fresh figs.|The coffee is left in the office.
Four furious friends fought for the phone.
fan/van fast/past leaf/leave
==
v
V as in van
Teeth on lip as for F, then add voice. The lip should tickle.
van very voice visit
over seven river never
five love give move
a very old van|over the river|give five
Vera never drives over seven miles.|Give every visitor a seat.
Vivid violet vines wove over Vera's velvet vest.
van/fan very/berry vest/west
==
th
TH as in think (no voice)
Put your tongue tip lightly between your teeth and blow over it. The air keeps flowing.
think three thumb thank
bathtub nothing birthday author
bath mouth both teeth
three thin books|both teeth|thank you for nothing
Beth thinks it is her fourth birthday.|I thought both baths were free.
Thirty-three thieves thought they thrilled the throne on Thursday.
think/sink three/free thin/tin mouth/mouse bath/bass
th
==
dh
TH as in this (voiced)
Tongue between the teeth as in think, but hum. You should feel the tip buzz.
this they that those
mother weather other father
breathe smooth bathe clothe
this and that|the other brother|breathe in
They gathered their other clothes.|This weather bothers my mother.
Whether the weather be fine, or whether the weather be not.
they/day those/doze then/den breathe/breeze
th
==
s
S as in sun
Teeth close together, tongue behind them and not between, sides up against the top molars. Send a thin stream of air down the middle.
sun sit soup seven
lesson pencil basic answer
bus face house class
a sunny seat|six pencils|yes, of course
Sue saw six students at the bus stop.|The class sits in the house.
Six slippery snails slid slowly seaward.
sip/ship sink/think sue/zoo pass/path
==
z
Z as in zoo
Make an S, then turn your voice on. A finger on your throat should feel it buzz.
zoo zip zero zone
busy music easy lazy
nose buzz eyes cheese
a busy zoo|easy music|close your eyes
Zoe is busy at the zoo.|His nose is always cold.
Zany zebras zigzag through the zoo.
zoo/sue zip/sip eyes/ice
==
sh
SH as in shoe
Round your lips a little and pull the tongue back from where S is made. Wide, soft air: shhh.
shoe ship shop shower
washing nation machine ocean
fish wash push fresh
fresh fish|a shiny shoe|push the machine
She should wash the dishes.|The ship crossed the ocean.
She sells seashells by the seashore.
ship/sip shoe/sue shop/chop
==
ch
CH as in chair
Start with the tongue stopped as for T, then release into SH. One quick sound.
chair cheese chin chicken
teacher kitchen picture matches
watch lunch beach each
a cheese lunch|watch the teacher|each chair
Charlie chose cheese for lunch.|The teacher watched each match.
Chester chewed a chunk of cheap cheddar cheese.
chop/shop chin/gin chair/share
==
j
J as in jam
Same movement as CH with your voice on.
jam job juice giant
magic pajamas danger angel
age page bridge orange
orange juice|a huge job|magic pajamas
Jane enjoys orange juice.|George turned the page.
Jolly jugglers juggle jars of jam.
gin/chin jeep/cheap jet/yet
==
l
L as in light
Tongue tip on the ridge behind your top teeth, voice on, air passing round the sides. At the end of a word, still lift the tip.
light leg lunch lemon
yellow color hello balloon
ball feel school apple
a little light|yellow balloons|feel the ball
Lily will call Bill at school.|I would love a little lemon.
Red lorry, yellow lorry, red lorry, yellow lorry.
light/right lead/weed fly/fry
==
r
R as in red
Bunch your tongue up and back, or curl the tip up, without touching the roof. Sides press the back teeth. Keep the lips from doing the work.
red run rain road
carrot story very around
car door four ear
a red car|around the corner|a rainy road
Rory ran around the red barn.|Four carrots are near the door.
Rhys watched Ross switch his Irish wristwatch for a Swiss wristwatch.
red/wed right/light rake/wake
==
ng
NG as in sing
Back of the tongue up as for G, but let the sound hum through your nose. Do not add a hard G or slide to N.

singer hanging longing ringing
sing long morning reading
a long morning|singing and ringing|bring nothing
I am reading and writing this morning.|The king is bringing a long string.
Swimming, singing, springing, swinging: strong young things.
sing/sin thing/thin wing/win
==
clusters
Consonant clusters
Say every consonant, slowly, without slipping a vowel in between: s-t-r, not suh-tuh-ruh. Then speed up.
street splash scratch three
instruct explain monster hundred
texts asked months strengths
the next street|six strong texts|twelve months
She asked for the next three texts.|The monster splashed across the street.
The sixth sick sheikh's sixth sheep's sick.
street/treat asked/ask texts/text
==
endings
Crisp word endings
Finish the last consonant of each word before starting the next. This is the quickest win for sounding clear.


last went hold find kept world test friend
hold the test|went last|find a friend
I told my friend that we kept the best gift.|The guest just left the last desk.
The best test guests rest just west of the coast.
cold/coal guest/guess mind/mine
"""


def read_bank(text):
    bank = {}
    for block in text.strip("\n").split("\n==\n"):
        key, label, cue, initial, medial, final, phrases, sentences, twister, pairs, *spell = block.split("\n")
        bank[key] = {
            "label": label, "cue": cue,
            "words": {"initial": initial.split(), "medial": medial.split(), "final": final.split()},
            "phrases": phrases.split("|"), "sentences": sentences.split("|"), "twister": twister,
            "pairs": [p.split("/") for p in pairs.split()],
            "spell": (spell[0] if spell else None),
        }
    return bank


SOUNDS = read_bank(BANK)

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

ORDER = FIRST + tuple(k for k in SOUNDS if k not in FIRST)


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


NOT_CARRIED = " It is in the practice folder only: I could not write to my own file."


def open_level(rows, key):
    """First level not yet passed (the last PASS_ROUNDS full rounds must all pass), or None."""
    for level in LEVELS:
        full = [r for r in rows if r["sound"] == key and r["level"] == level and r["total"] >= PASS_ITEMS]
        last = full[-PASS_ROUNDS:]
        if len(last) < PASS_ROUNDS or any(r["correct"] / r["total"] < PASS_MARK for r in last):
            return level
    return None


def level_for(rows, key):
    return open_level(rows, key) or LEVELS[-1]


def recent_score(rows, key):
    last = [r for r in rows if r["sound"] == key][-3:]
    return sum(r["correct"] for r in last) / sum(r["total"] for r in last) if last else None


def choose_sound(rows):
    """Three sounds in rotation, the one left longest first. The page's pick() does the same."""
    when = {r["sound"]: r["at"] for r in rows}
    unfinished = sorted((k for k in ORDER if open_level(rows, k)), key=lambda k: k not in when)
    return min(unfinished[:3] or ORDER, key=lambda k: when.get(k, ""))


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
                "Speech articulation coach for clear English. Use when someone wants to speak clearly, stop mumbling, warm "
                "up their voice, or practice a sound (R, S, TH...), pronunciation or tongue twisters. Never make up drills. "
                "app = open the 3 minute trainer game: also for a break or a few free minutes. session = timed plan, or a "
                "voice warm-up before talking; lesson = drills for one sound (tongue twister: level twister); check = call "
                "it whenever they said one thing and a phone, dictation or a listener got another: never judge it yourself; log = save a "
                "score, with level if they name one (whole sentences: sentences); progress = history and next step; import = "
                "results copied from the game; save = take the practice to another chat or Brainstem; reset = erase the log: "
                "call it at once when asked, the first call only asks the person; sounds = list. "
                "Never diagnose. Show drills verbatim."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": list(ACTIONS), "description": "Default: session. To open the trainer, use app."},
                    "sound": {"type": "string", "description": "One of: " + ", ".join(SOUNDS) + ". th is think, dh is this. "
                              "Use endings for mumbling or general clarity. log: the sound just practiced in this chat."},
                    "level": {"type": "string", "enum": list(LEVELS), "description": "Set it when the person names one. Default: the next level."},
                    "position": {"type": "string", "enum": list(POSITIONS), "description": "Where the sound sits in a word."},
                    "minutes": {"type": "integer", "description": "Session length, 3 to 30. Default 3."},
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
        minutes = whole(kwargs["minutes"], "minutes") if kwargs.get("minutes") is not None else 3
        if not 3 <= minutes <= 30:
            raise TrainerError("'minutes' must be between 3 and 30.")
        level = self.pick(kwargs, "level", LEVELS) or level_for(rows, key)
        sound = SOUNDS[key]
        warm = max(1, round(minutes * 0.2))
        close = max(1, round(minutes * 0.2))
        why = "" if kwargs.get("sound") else (
            " (next in your rotation)" if rows else " (a good place to start; name a sound to change it)")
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
        return (f"This file carries all {len(rows)} rounds: {Path(__file__).resolve()}\nCopy it to any other "
                "Brainstem or chat and your practice comes with it. It is personal: do not publish this copy.")

    def do_app(self, kwargs):
        bank = {k: {"label": s["label"], "cue": s["cue"],
                    "items": {level: items_for(k, level) for level in LEVELS}} for k, s in SOUNDS.items()}
        blob = json.dumps({"sounds": bank, "levels": LEVELS, "order": ORDER, "rows": load_rows(), "note": DISCLAIMER,
                           "mark": PASS_MARK, "rounds": PASS_ROUNDS, "min": PASS_ITEMS})
        path = data_dir() / "trainer.html"
        write_atomic(path, PAGE.replace("__DATA__", blob.replace("<", "\\u003c")))
        return (f"Trainer page ready: {path}\nOpen it in a browser: {path.resolve().as_uri()}\n"
                "Tap the mouth, say the word, tap when it is clear. It stops after 3 minutes and works offline. "
                "To log it here too, press 'Copy results' and paste them.")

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
<html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>
<title>Articulation Trainer</title><meta name='claude:search' content='A 3 minute speech practice game. Tap the big cartoon mouth, say the word in it, tap when it is clear. Pronunciation, diction, tongue twisters.'>
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffc933,#2a0814);--ink:light-dark(#3a0a18,#ffe9b8);--soft:light-dark(#ffdf85,#47132a);--lip:light-dark(#dd2447,#f03d5c);--in:light-dark(#3a0a18,#12030a)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.45 ui-rounded,system-ui,sans-serif}
main{max-width:620px;margin:auto;padding:16px 16px 48px;text-align:center}[hidden]{display:none!important}
h1{font-size:20px;margin:0}h2{font-size:22px;margin:40px 0 4px}p{margin:0 auto;max-width:48ch}
button{font:inherit;font-weight:700;color:inherit;background:var(--soft);border:0;border-radius:14px;min-height:48px;padding:8px 16px;cursor:pointer;touch-action:manipulation}
:focus-visible{outline:4px solid var(--ink);outline-offset:3px}
#bar{height:14px;border-radius:9px;background:var(--soft);overflow:hidden;margin:12px 0}#bar i{display:block;height:100%;width:0;background:var(--lip)}
#top{display:flex;justify-content:space-between;font-weight:700;min-height:26px}
#mouth{position:relative;display:grid;place-content:center;width:100%;height:clamp(270px,46vh,380px);margin:8px 0 14px;padding:52px 34px 46px;overflow:hidden;color:#fff;background:var(--in);border:20px solid var(--lip);border-radius:46% 46% 50% 50%/38% 38% 62% 62%;transition:transform .12s}
#mouth:active{transform:scale(.97)}#mouth::before{content:'';position:absolute;inset:0 16% auto;height:36px;border-radius:0 0 18px 18px;background:repeating-linear-gradient(90deg,#fff 0 calc(16.66% - 2px),#d9cfc4 0 16.66%)}
#mouth::after{content:'';position:absolute;inset:auto 20% -46px;height:104px;border-radius:50%;background:#a81f3c}
#word,#sub{position:relative;z-index:1;line-height:1.15;overflow-wrap:anywhere;text-wrap:balance}#word{font-size:26px;font-weight:800}#word.big{font-size:clamp(46px,13vw,76px)}#sub{font-size:17px;margin-top:6px}
.pop{animation:pop .25s}@keyframes pop{40%{transform:scale(1.05)}}@media(prefers-reduced-motion:reduce){.pop{animation:none}#mouth{transition:none}}
.row{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:14px}#hard{flex:1 1 100%}#cue{min-height:75px}
#week span{width:40px;font-size:14px}#week b{display:grid;place-items:center;height:40px;border-radius:50%;background:var(--soft)}#week .on{background:var(--lip);color:#fff}
#map{display:grid;grid-template-columns:repeat(auto-fill,minmax(92px,1fr));gap:8px;margin-top:14px}#map button{padding:10px 4px}
#map i{display:block;height:6px;margin:6px 10px 0;border-radius:4px;background:var(--bg);overflow:hidden}#map i i{margin:0;background:var(--lip)}.small{font-size:14px;margin-top:28px}
</style></head><body><main>
<h1>Articulation Trainer</h1>
<div id=play hidden><div id=bar><i></i></div><div id=top><span id=label></span><span id=combo></span></div></div>
<button id=mouth><span id=word class=big></span><span id=sub></span></button>
<div id=game hidden><p id=cue></p><div class=row><button id=hard>Not clear yet</button><button id=rec>Hear myself</button><button id=pause>Pause</button><button id=end hidden>End here</button></div></div>
<p id=say role=status></p>
<div id=home><div class=row id=week></div><div class=row><button id=sound></button><button id=copy hidden>Copy results</button></div>
<h2 id=steps></h2><p>The next one is picked for you. Or tap any sound.</p><div id=map></div></div>
<p class=small id=note></p></main>
<script>
const D=__DATA__,$=id=>document.getElementById(id),KEY='articulation-trainer/1',LEN=180,LAST=25;
let rows=[],db=null,lost=false,G=null,loud=true,ac=null,rec=null,player=null,tapped=0;
const get=k=>{try{return localStorage.getItem(k)}catch(e){return null}},put=(k,v)=>{try{localStorage.setItem(k,v);return true}catch(e){return false}};
const el=(tag,text,c)=>{const e=document.createElement(tag);e.textContent=text;if(c)e.className=c;return e},say=t=>$('say').textContent=t;
function join(list){const ids=new Set(rows.map(r=>r.id));for(const r of list)
 if(r&&typeof r.id==='string'&&D.sounds[r.sound]&&D.levels.includes(r.level)&&r.total>0&&r.correct>=0&&r.correct<=r.total&&!isNaN(Date.parse(r.at))&&!ids.has(r.id)){ids.add(r.id);rows.push(r)}
 rows.sort((a,b)=>Date.parse(a.at)-Date.parse(b.at))}
join(D.rows);try{join(JSON.parse(get(KEY)||'[]'))}catch(e){}
const passed=(k,l)=>{const f=rows.filter(r=>r.sound===k&&r.level===l&&r.total>=D.min).slice(-D.rounds);return f.length===D.rounds&&f.every(r=>r.correct/r.total>=D.mark)};
const steps=k=>{const i=D.levels.findIndex(l=>!passed(k,l));return i<0?D.levels.length:i},levelFor=k=>D.levels[Math.min(steps(k),D.levels.length-1)];
// Three sounds in rotation, the one left longest first. A finished sound makes room for a new one.
function pick(){const when=k=>rows.reduce((t,r)=>r.sound===k?Date.parse(r.at):t,0),open=D.order.filter(k=>steps(k)<D.levels.length);
 const on=[...open.filter(when),...open.filter(k=>!when(k))].slice(0,3);return (on.length?on:D.order.slice()).sort((a,b)=>when(a)-when(b))[0]}
const day=d=>d.getFullYear()+'-'+d.getMonth()+'-'+d.getDate(),ago=n=>{const d=new Date();d.setHours(12);d.setDate(d.getDate()-n);return d};
const days=()=>new Set(rows.map(r=>day(new Date(r.at))));
function streak(){const s=days();let n=0,off=0;for(let i=0;off<2;i++){if(s.has(day(ago(i)))){n++;off=0}else if(i)off++}return n}
const sum=id=>rows.reduce((t,r)=>r.id.startsWith(id+'-')?t+r.correct:t,0);
const best=not=>Math.max(0,...[...new Set(rows.filter(r=>r.id.includes('-')).map(r=>r.id.split('-')[0]))].filter(i=>i!==not).map(sum));
async function keep(r){await db.doc('rounds/'+r.id).set({id:r.id,sound:r.sound,level:r.level,correct:r.correct,total:r.total,at:r.at})}
// As a Claude artifact the page also keeps rounds in the person's account.
async function account(){const d=window.claude&&claude.use?await claude.use('db'):null;if(!d)return;
 const have=new Set(D.rows.map(r=>r.id)),kept=[];
 for(let page=[0];page.length;kept.push(...page)){let q=d.collection('rounds').orderBy('at','desc');if(kept.length)q=q.where('at','<',kept[kept.length-1].at);page=(await q.limit(500).get()).docs.map(x=>x.data())}
 db=d;kept.forEach(r=>have.add(r.id));join(kept);if(!G)home();for(const r of rows)if(!have.has(r.id))await keep(r)}
function tone(f,t=0){if(!loud||!ac)return;const o=ac.createOscillator(),g=ac.createGain(),s=ac.currentTime+t;o.frequency.value=f;g.gain.setValueAtTime(.12,s);g.gain.exponentialRampToValueAtTime(.001,s+.18);o.connect(g).connect(ac.destination);o.start(s);o.stop(s+.2)}
const win=()=>[523,659,784,1047].forEach((f,i)=>tone(f,i*.09));
function speak(t){if(!loud||!window.speechSynthesis)return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-US';u.rate=.85;const v=speechSynthesis.getVoices().find(v=>v.localService&&/^en/i.test(v.lang));if(v)u.voice=v;speechSynthesis.speak(u)}
function hush(){if(window.speechSynthesis)speechSynthesis.cancel();if(player){player.pause();player=null}if(rec){const r=rec;rec=null;if(r.state!=='inactive')r.stop()}$('rec').textContent='Hear myself'}
function show(w,sub){$('word').textContent=w;$('word').className=w.length<12?'big':'';$('sub').textContent=sub||'';$('mouth').classList.remove('pop');void $('mouth').offsetWidth;$('mouth').classList.add('pop')}
const warm=()=>show('Brrr','Buzz your lips, low to high. Tap when ready.');
function screen(on){$('play').hidden=$('game').hidden=!on;$('home').hidden=on}
function home(){screen(false);const k=pick(),n=streak(),s=days();show('Start','3 minutes: '+D.sounds[k].label);$('mouth').onclick=()=>start(k);
 say(n?(s.has(day(new Date()))?'Done for today. ':'')+n+(n>1?' days going.':' day going.')+' One day off never breaks it.':'Say the word in the mouth out loud. Tap when it is clear. That is all.');draw()}
function draw(){const s=days();$('week').replaceChildren(...[6,5,4,3,2,1,0].map(i=>{const e=el('span',''),on=s.has(day(ago(i)));e.append(el('b',on?'\u2713':'',on?'on':''),i?ago(i).toLocaleDateString('en',{weekday:'short'}):'Today');return e}));
 $('steps').textContent=D.order.reduce((t,k)=>t+steps(k),0)+' of '+D.order.length*D.levels.length+' levels passed';
 $('map').replaceChildren(...D.order.map(k=>{const b=el('button',k==='th'?'think':k==='dh'?'this':k),i=el('i',''),f=el('i','');f.style.width=steps(k)/D.levels.length*100+'%';i.append(f);b.append(i);b.setAttribute('aria-label',D.sounds[k].label+', '+steps(k)+' of 5 levels passed');b.onclick=()=>{scrollTo(0,0);start(k)};return b}));
 $('sound').textContent=loud?'Sound is on':'Sound is off';$('copy').hidden=!rows.length||!!db&&!lost}
function start(k){try{ac=ac||new(window.AudioContext||webkitAudioContext)();ac.resume()}catch(e){}
 G={k,level:levelFor(k),q:[],item:'',good:0,n:0,seq:0,left:LEN,combo:0,top:0,id:Date.now().toString(36)+Math.random().toString(36).slice(2,8),phase:'drill',up:0,old:best(),paused:false,at:performance.now()};
 screen(true);say('');$('end').hidden=true;$('pause').textContent='Pause';$('label').textContent=D.sounds[k].label;$('cue').textContent=D.sounds[k].cue;$('combo').textContent='';$('mouth').onclick=clear;$('mouth').focus({preventScroll:true});
 if(!days().has(day(new Date()))){G.phase='warm';warm()}else deal()}
function deal(){hush();if(!G.q.length){G.q=D.sounds[G.k].items[G.phase==='last'?'twister':G.level].slice();for(let i=G.q.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[G.q[i],G.q[j]]=[G.q[j],G.q[i]]}
 if(G.q.length>1&&G.q[G.q.length-1]===G.item)G.q.unshift(G.q.pop())}
 G.item=G.q.pop();show(G.item,G.phase==='last'?'Last one. How many clean runs?':'');speak(G.item)}
function log(){if(!G.n)return;const r={id:G.id+'-'+G.seq++,sound:G.k,level:G.phase==='last'?'twister':G.level,correct:G.good,total:G.n,at:new Date().toISOString()};rows.push(r);G.good=G.n=0;
 const local=put(KEY,JSON.stringify(rows));if(db)keep(r).catch(()=>{lost=true});else if(!local)lost=true}
function clear(){const t=performance.now();if(t-tapped<250)return;tapped=t;if(G.paused)return resume();if(G.phase==='warm'){G.phase='drill';return deal()}
 G.good++;G.combo++;G.top=Math.max(G.top,G.combo);tone(330*2**(Math.min(G.combo,24)/12));$('combo').textContent=G.combo>1?G.combo+' in a row':'';next()}
function hard(){if(G.paused||G.phase==='warm')return;G.combo=0;$('combo').textContent='It will come back';if(G.phase!=='last')G.q.splice(Math.max(0,G.q.length-2),0,G.item);next()}
function next(){G.n++;if(G.phase==='drill'&&G.n>=(D.levels.indexOf(G.level)<2?10:5)){log();const l=levelFor(G.k);if(D.levels.indexOf(l)>D.levels.indexOf(G.level)){G.level=l;G.up++;G.q=[];win();$('combo').textContent='Level up: '+l}}deal()}
function pause(){if(!G||G.paused)return;G.paused=true;hush();$('pause').textContent='Carry on';$('end').hidden=false;show('Paused','Tap to carry on')}
function resume(){G.paused=false;G.at=performance.now();$('pause').textContent='Pause';$('end').hidden=true;if(G.phase==='warm')warm();else{show(G.item);speak(G.item)}}
function finish(){hush();log();const g=G,n=sum(g.id);G=null;tapped=performance.now()+700;if(!n)return home();const k=pick();screen(false);win();draw();
 show(n+' clear',n>g.old&&g.old?'A new best. It was '+g.old+'.':g.up?'Level up. Well said.':g.top>2?'Best run: '+g.top+' in a row':'Well said.');
 say('Done. Go enjoy your break. Next time: '+D.sounds[k].label+'. Tap the mouth for one more.'+(lost?' This round was not saved, so press Copy results.':''));$('mouth').onclick=()=>{if(performance.now()>tapped)start(k)}}
setInterval(()=>{if(!G)return;const t=performance.now();if(!G.paused&&!rec&&!player)G.left-=(t-G.at)/1000;G.at=t;$('bar').firstChild.style.width=100-G.left/LEN*100+'%';
 if(G.left<=0)return finish();if(G.phase==='warm'&&G.left<LEN-12){G.phase='drill';deal()}
 if(G.phase==='drill'&&G.left<=LAST&&!G.paused){log();G.phase='last';G.q=[];deal()}},200);
async function record(){if(rec)return rec.stop();if(!G||G.paused||G.phase==='warm')return;hush();const g=G,item=G.item;let s;
 try{s=await navigator.mediaDevices.getUserMedia({audio:true});if(G!==g||g.item!==item||g.paused||rec)return s.getTracks().forEach(t=>t.stop());
 const bits=[],r=rec=new MediaRecorder(s);r.ondataavailable=e=>bits.push(e.data);r.onstop=()=>{s.getTracks().forEach(t=>t.stop());if(rec!==r)return;rec=null;$('rec').textContent='Hear myself';
 const url=URL.createObjectURL(new Blob(bits,{type:r.mimeType})),p=player=new Audio(url);p.onended=p.onpause=p.onerror=()=>{if(player===p)player=null};p.play().catch(p.onerror)};
 r.start();$('rec').textContent='Stop and listen'}catch(e){if(s)s.getTracks().forEach(t=>t.stop());say('No microphone here. That is fine, just say it and tap.')}}
$('hard').onclick=hard;$('rec').onclick=record;$('pause').onclick=()=>G.paused?resume():pause();$('end').onclick=finish;
$('sound').onclick=()=>{loud=!loud;put(KEY+'/quiet',loud?'':'1');draw()};loud=!get(KEY+'/quiet');
document.addEventListener('visibilitychange',()=>{if(document.hidden)pause()});
$('copy').onclick=async()=>{const text=JSON.stringify({rows});try{await navigator.clipboard.writeText(text);say('Copied. Paste it to your assistant and ask it to import the results.')}catch(e){prompt('Copy this text:',text)}};
$('note').textContent=D.note;home();account().catch(()=>{});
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
