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
