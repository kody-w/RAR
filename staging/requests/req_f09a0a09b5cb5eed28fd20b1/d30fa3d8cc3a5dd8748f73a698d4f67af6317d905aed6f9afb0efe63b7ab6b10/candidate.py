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
