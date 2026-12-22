---
name: "rar-kody-w-articulation-trainer"
description: "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, carries your scores and next level inside its own file, and opens a record-and-compare trainer page."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/articulation_trainer_agent", "rar_sha256": "e34b58b6286a13da990611273c335db1c7cac25e810d8458c7dc5393e0a98ebd", "source_kind": "rar-agent", "source_commit": "bd9eba12772a5bb98267993e781f07f726fe668e", "version": "1.1.0", "author": "Kody Wildfeuer", "tags": ["articulation", "speech", "pronunciation", "diction", "public-speaking", "rapplication"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/articulation_trainer_agent`. The original RAPP
agent is preserved byte-for-byte in `articulation_trainer_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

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
