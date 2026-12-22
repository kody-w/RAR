---
name: "rar-kody-w-articulation-trainer"
description: "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, logs scores to set the next level, and writes an offline record-and-compare trainer page."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/articulation_trainer_agent", "rar_sha256": "068200c9df4cb746c69e570a0183039952be2c4b49753f36b9f1ab069599bd18", "source_kind": "rar-agent", "source_commit": "356f61b2e0220ab1ee04ff031f1b43c589f8f1dc", "author": "Kody Wildfeuer", "tags": ["articulation", "speech", "pronunciation", "diction", "public-speaking", "rapplication"]}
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

Files live in $BRAINSTEM_DATA_DIR/articulation_trainer when that is set, else
~/.brainstem/articulation_trainer.

Limits: this is practice, not assessment or therapy. `check` compares words in a
transcript; it cannot hear you, and dictation both fixes and invents mistakes.

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `articulation_trainer_agent.py` and embedded as the fenced Python below (sha256 068200c9df4cb746…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `articulation_trainer_agent.py` first:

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

Files live in $BRAINSTEM_DATA_DIR/articulation_trainer when that is set, else
~/.brainstem/articulation_trainer.

Limits: this is practice, not assessment or therapy. `check` compares words in a
transcript; it cannot hear you, and dictation both fixes and invents mistakes.
"""

import difflib
import json
import os
import re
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
    "version": "1.0.0",
    "display_name": "Articulation Trainer",
    "description": (
        "Coaches clear English speech: drills 20 sounds from syllables to tongue twisters, "
        "logs scores to set the next level, and writes an offline record-and-compare trainer page."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["articulation", "speech", "pronunciation", "diction", "public-speaking", "rapplication"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "session", "sound": "r", "minutes": 5}},
}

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

ACTIONS = ("session", "sounds", "lesson", "check", "log", "progress", "app", "import", "reset")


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


def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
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
    if not path.exists():
        return []
    try:
        rows = json.loads(path.read_text(encoding="utf-8"))["rows"]
        return sorted((clean_row(r) for r in rows), key=lambda r: r["at"])
    except (ValueError, KeyError, TypeError, TrainerError) as exc:
        raise TrainerError(f"The practice log at {path} is damaged, so I left it alone. "
                           f"Fix or move that file, then try again. ({exc})") from None


def save_rows(rows):
    write_atomic(data_dir() / "log.json", json.dumps({"schema": "articulation-log/1", "rows": rows}, indent=1))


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
                "tongue twisters. Also use it, with action check, whenever someone says what they meant to say and what "
                "their phone, dictation or a listener heard instead; do not work that out yourself. "
                "session = timed plan; lesson = drills for one sound; check = compare those two lines; log = save a score; progress = history and next step; app = write the "
                "offline trainer page; import = load results copied from that page; sounds = list. "
                "Never diagnose. Show drills word for word."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": list(ACTIONS), "description": "Default: session."},
                    "sound": {"type": "string", "description": "One of: " + ", ".join(SOUNDS) + ". th is think, dh is this. "
                              "Use endings for mumbling or general clarity."},
                    "level": {"type": "string", "enum": list(LEVELS), "description": "Default: the next level from the log."},
                    "position": {"type": "string", "enum": list(POSITIONS), "description": "Where the sound sits in a word."},
                    "minutes": {"type": "integer", "description": "Session length, 3 to 30. Default 5."},
                    "target": {"type": "string", "description": "check: the line the person meant to say."},
                    "heard": {"type": "string", "description": "check: the dictation transcript, unedited."},
                    "correct": {"type": "integer", "description": "log: tries that sounded right."},
                    "total": {"type": "integer", "description": "log: tries in all."},
                    "data": {"type": "string", "description": "import: the text copied from the trainer page."},
                    "confirm": {"type": "boolean", "description": "reset: true only after the person agrees to erase the log."},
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
        save_rows(rows)
        after = level_for(rows, key)
        text = f"Logged {row['correct']}/{row['total']} on {SOUNDS[key]['label']}, {row['level']}. "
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
        if added:
            save_rows(sorted(rows, key=lambda r: r["at"]))
        return f"Imported {added} new rounds, skipped {len(incoming) - added} already logged."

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
        if kwargs.get("confirm") is not True:
            return f"This erases all {len(load_rows())} logged rounds. Call again with confirm=true if the person agrees."
        path = data_dir() / "log.json"
        if path.exists():
            path.unlink()
        return "Practice log erased. Results saved inside the trainer page's browser are not affected."


PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Articulation Trainer</title><style>
:root{color-scheme:light dark;--bg:#eef3f1;--card:#fff;--ink:#14302b;--dim:#55706a;--line:#c9d8d3;--go:#0b6b57;--on:#fff;--miss:#a33a1f}
@media(prefers-color-scheme:dark){:root{--bg:#0e1b18;--card:#162824;--ink:#e6f1ed;--dim:#9bb5ae;--line:#2d4640;--go:#6fd3b8;--on:#08251e;--miss:#f39a80}}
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
<div class="row" style="margin-top:12px"><button id="copy">Copy results</button></div><div id="manual"></div></section>
<section><p class="dim" id="note"></p></section></div></main>
<script>
const D=__DATA__,$=id=>document.getElementById(id),KEY='articulation-trainer/1',ROUND=10;
let rows=D.rows.slice(),saved=true;
try{const ids=new Set(rows.map(r=>r.id));for(const r of JSON.parse(localStorage.getItem(KEY)||'[]'))
 if(r&&D.sounds[r.sound]&&D.levels.includes(r.level)&&r.total>0&&!ids.has(r.id))rows.push(r)}catch(e){}
rows.sort((a,b)=>a.at<b.at?-1:1);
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
function score(ok){S.total++;if(ok)S.good++;if(S.total<ROUND){say('');return deal()}
 const g=S.good,was=S.level,before=levelFor(S.sound);
 rows.push({id:Date.now().toString(36)+Math.random().toString(36).slice(2,10),sound:S.sound,level:was,correct:g,total:ROUND,at:new Date().toISOString()});
 try{localStorage.setItem(KEY,JSON.stringify(rows))}catch(e){saved=false}
 const next=levelFor(S.sound),up=D.levels.indexOf(next)>D.levels.indexOf(before);start(S.sound,up?next:was);history();
 say(g+' of '+ROUND+' clear on '+was+'. '+(up?'Level passed, now on '+next+'.':'Starting another round.')+(saved?'':' This browser is not saving results, so copy them before you close the page.'))}
function speak(t){if(!window.speechSynthesis)return say('This browser has no built-in voice. Use the cue above.');
 speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-US';const v=speechSynthesis.getVoices().find(v=>v.localService&&/^en/i.test(v.lang));if(v)u.voice=v;u.rate=+$('rate').value;
 u.onerror=e=>{if(e.error!=='canceled'&&e.error!=='interrupted')say('The voice did not play. Check that this device has an English voice.')};speechSynthesis.speak(u)}
async function record(){if(rec&&rec.state==='recording'){rec.stop();return}if(asking)return;
 if(!navigator.mediaDevices||!window.MediaRecorder)return say('Recording is not available in this browser. Use a phone voice memo instead.');
 stopAudio();const mine=take;let stream;asking=true;try{stream=await navigator.mediaDevices.getUserMedia({audio:true})}
 catch(e){return say('No microphone. Allow it in the browser, or use a phone voice memo.')}finally{asking=false}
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

<!-- rci-capsule:v1:H4sIAAAAAAAC/4S7Z7PsyrEl9ld2XCnikQPyNtCwzYmRBA80vGsYXQUJ770HRf12YZ9zyfcm5knTsT90A1VZWZkrV648Eefvv4TrUvTTL3/5ReqT88stmyRL13T65U+/JOkcT+WwlH13v6b7MC7S+Stu0nD6Yru8Kefiax7SNC7+8pVMZdPMX0/wa+7XLpm/sqlvv+azacKouXct/f3X5Wv6tezlvKTT/Kevps/nrznup5/v53T5Wor0q0uP5atJt7T501fYJV/7VC73irD76rOsKbv0a0rvTcmf75d/jvt2CKfb6hTeb6avIczTX2/f0yNsh/vgX/7yf/5ff/qlvL//8pe//xI34Xw/+oWcljJem/D7avbPnWSedsu9sQm7/F4xnHdUuvv3kE5ZP7X3oyTNvn7/9Yc5bbI/ff2X/1Lv4ZTPf/z68//2NS/TX37rvn7/hPG37a//9v34Dz9X/Zqnyx9+++Xnm99++eNXP3399suczvPP37/eS8vhD3/8ten3dPrDH//dWJn9017XL19l90XStqip1n847/szpcs6dV/Zb784Xd31e/fPXf/2959f/vFvv345c/rV3zHss798/f3f/vT1b79Wfdn94XeLf/zHr7/98u9Wl+n8z8+4rxIu981+xuG3X5L+r7/98gX8fuAff7/xf7hCesTpsHz9Hmx2mu7Lh/P34//8gO+w3S//Rwua9T/ffEdA7Zei7PKv/V43h1ua/OVL/Ir7tUl+xHC9o/CNtWH69jhOv7K+SW74/D0Jl/CvSXmH/x9ff/j7fcI//nhH5Jd/3Bjqbp/WH/f7htD/8r98KWU89XOfLV/WbXn5mtZuKdv0t+63zi7K+ev++z5juqE8zeVdBr+vG6a+Sn9mps++/vZ/1Hfh/Xl/hP8BlH/9Hc9/Db9h+bdfv+zbUD+VedmFzZdJ6vpv3Y9X34cMdwGl033Hr+hc0j/fAP3z95dvoPzt/9vor8P5tx/1dS/7dtOk7wCFw7w26a/fV3CLtPvd4fiuvfRI4/U22vTx7UFW3rX1p/tqc99s36G83ZjrmwK+7tjdd+un84ftOyR/+Tb2t7/9LQrn4rfuZ13BXz+ZZX7cC/7lztef/3xf5S7xvFh+625a6W/k/uPfvv7vr/+/XT+Mf5+h37X9e8BvD9+Wpn7dIFzbe9mdizt7aZj8CPjf//F7QG8z35xxp6fMyvTn5ptg6jT5Z3QtgfzzE8W+ovSO6h3RdujvgN64Kpdfv8Ts61/+3od+v7pp6qvo5+UrSYe0S9IuPm+r4X2df0XyG37znY85O//0Lxz+LfpOze1i+9f4Xv63L4XWb07sm29ivN38seje3HflHf5/5f7n89vI9G/zF/VPE79+qd+Qu7lwCodiCn8/Iwt/5uW7eH7ffhsPb77df+u+GTL9DtUPpPwMz73ojkz8e0r//J3zu4TaNvzm99/P/rEmXG7s2X34zeu/dfPv2P6m5W+mvl05v/K1TMIuTv/r75Caix+1+B2/29NvS79nIfk9Kz8w+B95+p/c8Zd/L9o5PL9z8d/3on82oB99qjl/2pnrrx98MN/5rdMfrPHbL3x5Q7dN7xBkP76V3TfA/2PF3PQxtX9eh5+c+Nsv4v3gDtwdtr2f6ptHv9rzy/x54j/XCOk3UOav/c7jHbr4Z0S/itubu5d9F5X4jdDkBy6+4Zb++uX+XJvcr9pynv/3fz8vv9FCfH1H7EYuBH4faX0fnsw33z6+j+v379NuP/4Vlvwm9PxfNrQbiD8C/N9d7Hcq+F70W6fd/eA7u3+6afdO7rejTXkj8hssXXPDtOtvlCzfd/7xvU7P+Yb/ckO9SeYf0fwvdxR/aICvKOzqv3wLgeWuvnS5WSK9hcPXXi7FvWZowvgHzr7i9fu8fwqEP/281M1gPxl96Ofy29E/ff1E8L0gvBVCt9wllX5//+/VxA+y+ZGGP4ffGb6xX07zf/2nZ/8KzS05vv7wTQ1//Bn+JI3LW+b8zMud1vZG69c63Ft+CJB/GfiP8uLrDz+73H+7e/lwQ+OPf/m9of4UJ4KtyD+i+c8rt32SNl9bf5//p5+X+x/1y59+6KA7bT8lT3jX2XB+B+abYtfmpzD6WbXfZPyTh35Am/tm4jtd2w++/18pkxRVy2aVvzKkTf6VEc3/tK/8fuHvEHwzd7rcWWrmu3X9P49f/0VF/+nOH4fKZVsu819+8v6PDvQzvn/60VxvHr5FzY8k9z9q+6ah89evv93yMa7/9vX7leffM357Hf7W3da7n+z+X29u/SdPfhfN19mvP6Py78UU3d39jvHxQxZ+d7DtB8nftbOEdTp/C8Dmduemol/+0q1N86dfurBN/3Ph963xbqJs029R+i0S7/Z8y7yl/BaPf78b/5SO682AyU8puZzDt6E++m7h37rgRvTyUyH+/ZfbSPitIH4383uXv5fftfTn+Zv4HtCv4H3i/ftnA7vf/c/7/+8b5iK8e9G9A8SIJwjGryRD4ghHsBh7pSgOhiBEwCD8eqHPKH3GSIS8cBTOYCx6ZVAYgdgLfb2iBCJue3etTHH61286L7+dgFEsw6DomYLPJxhGUJqCSJaBMJRBEQLHKPHKiAxK4n/fWpdd8vvNfjr5j+9g/FOKfEfg9wv+/ZcIQ+6VAjKL5M8P/QA+r8jLInOS2+QBStQbidiKfVtTaFtWZfNx8nwPSL30j8ZWsFc5IqslirVMMTkpUX27SunDFHD6kXq4rjpJqnEDb+td9txRbO8MgG9WfMTHaUrXaTiuR5c9gOWBVI8OTxQ4QveSb55c4UHOJclx65gHplFbT7t0GOROZiWq0caQ9RBGzJm7DZnKp1hbaTa0XnxZpjSh1EJ2j2vFUPyMNW0BW7uVFWUx9bjc9orPNNYbD77ek1Eqkd1+t+sTcqBNi8GAAlvBPqxdNs5422svpfDchh91QWMiywCBliJvWPDJgPIEoTXSCnqmLw9710AqOIANScdaj/i1ProHXALpxU107j4+qE7PD2vTqgeQVfobhwJesbmLajs/RerQ51NUmncf3M4ItxV/jG/PX0Cd9SjJnQ0Cf2DUASp/8mOgEcITkbn+LmXKY+Oggi40jS+U8ANqq5WZwpGrfg1g+kG0Z8WfjuScPrPqcq5hgCnm70/JNUEVaR+JN00RebCPZ6TB9uvxXIRokx/jWUBhBd5TR1kWqpyvT7YNPWcOsukNrdh26l0FgFWWnRFtMyu2p7xXwPvCAtusIPVGMYh/3KERlP26hPQlf9zU98OVr56sngEOtO7CnQ+mUQYRYbauuoD1TMBDNfgjJud57t07/gsAINsK4E9Ip9zDX5HKRfnhqsh5lVWlYZoTfNHo20VcWz6otiHg1qgErRPscoqlKkkfkwXcVRbu5gjJ9UcUdCaT8Yta4C3b5aBDhE6opqtN9O5BPB5Vc3nZZ2C6h6qBSQJzTb3vnWq8uUI4ExOtnauidWX2ELughYf1jmusnJW8fGUAmAj2QxxtCe1auziSIgOrA+a5Y1MMvyXKz0F6VHqDPnzSkYomcrO7GdLig0Tv7ugFnGEVCkTgEe4MUkbZrVj7XsDLx8L3DlUa0qv2GUKwZYL/1ILC0YThl9qDmFpPSBlXJ7YDB1+iQ6xJ9IZA166Gw+7x4Em1kZCmKwiqMub3ap+BFvNSnPylj9PVvDTSCY2Lj9EDSTbfFwfkGvI3TD3SIxF4LgyeK8hiL06mP8X+EaTXx0WoGXjI1N7nMKdBAsh1IniFvVnU3AV1RiYwve2r9HVWhcLvOiHFO9dwHbvTa5YnSt6rU6ohT9IvzrzxYZ7HTk0qQDc0gaM6oE6ZS6YDCObtWJBilvxWXlYgl2zyOdjWJ6O3zoVgsisWCNWsE4RZ22EfXuzsMdGB56ubPihSZtSp9R3vS+eHPLxa6kvCGylJgJ7cjB0zQVoF+3mv+00MubHdWVsnNmHEAg/ODN5grCSGUXkNqJajFXoNHHKAwecINUXZ13VZuYGrWd7jSROjHHP3TYMUF6g23q+YPOXBnB2C9QdeAT3MCAZNN6tnyXfCoh4pQ2B+CtsQAGjdBiNLJqPgI9MjiHhs8mJYTVXME5VD28lqPVTp+j7Sgs9AH7bEXyyBlSRYWGqhE7NbrSMPq4ZkZpJR0hUIkWr4eqDTi50FDn41T5Vvj/nsiY1iHbIDrFLmZmcomFMwQToW3tZV9q8RzG+oCIaVGaRyKyErfHFES6tcTHmtXnoMGAgl9fqI9ci/MuOFRuHDhjm06SNYgoAPI/IUxS4TjtpiKIDPM9EwJT/FWaxz4YmEKH5VxMMoeFCQ5P5dFtFnmxkX0xU1gLyrIMuxTF88S5q08nnIEcjAF9iwgLbnQBVzLCIDHleeh6wgHyMvJwo2nsLhYsw7DmhGnT5SY24AT8T2cMijqvWrfMzokyXIqGaYrk+5nDNYoVKJ7RL8CpU1QxkyuSQpn6Jfm9xjWnWyWw+3M8mv08W2COwknraD9pnrRcpYndeU3mPGJvN8GtMtJSfmWUyeo72R0xlJB2RD82pqSJ8sozrrSBnPPpK2vW29HbaywaTQPmGfGjr2EyyeA5KDVt2KrjjQ1ii1qaiD8bnlNS+hNAkuZV3PSi3NUsBFWqe67scWPbrjQBzfQz9/eq9tvzSafjsXVtEVwtsld5mn/gb4k+920xY0QveyaRUi0znAdjqCoC1P2/lYANLuzwbZGkVEec80tKlkXoBY1oetLJnLh7sLInakQNr+Ru7L5R6bcc8uqgRwER/8++U6VpG8fR5mpIGLKzo79wrR+tOW8AC+ZUDK0ZIPlLakmsdD9JbXc7jG9GAAmvdlQN7ZLugqSYwYruOrfjXFCJUxNzZFfcw2pcdV6+0/tG1ZOu2GOfUistjb0JNak2W1PMv98JAGS5XGQgWPEq3qG5mnITJ1M1JyvtKNI4cuOGwWbHpEbVJbUliurJCXhm/EK+2i7iasp/5y27RMa+IlPs4zvPLpQ506yG8i2KsanLO2Ubav7PGIRu2zoD49r6YqyZSQngn5aXPkqMAgM/Q2dh6b6mjkgnCJl41h5/bQ9M4zHQKTe/8TNVmjkguae4Co9dg/4xocFUugSXfBKApsssc9gQan1gkMIchYgHnoZXbYFzBd+NpNY63IN1gaBj89aD6z3xzz0BuePUhJw7RWEA+OBjdBm5SmaJfWPussLIy14kn53u5oZde+65zl2N2uE67duh5IeNNSaYKxh5uzp8DfC160R3cDpbmdOLu1Rx4tQCi0h1kTEWHCqKXSGHVvpeDtBMbYU7kFkDCISfK7E4RinM+zXWo/noksmSdhF3dpGdLDgV4g8Qh5wF23Lor15eHyE0lU7xYiBHXfMXnZnSd3c9vUymnbd1uVFim0Fp4tYOhyC2ULdjA761vCnVLRNFRXemRxOj2QZ451oOWWQubV04ULNoNg80tnMKnmyp5x8WLTREKSi/fjThJeh7PAgv675NHoqDhLFSPYHCo1Nib0KSmFKX1gQxhlHbvWzZmcDHjSWPspxcIbC7LNrb27qoKDtPeER6FH7yXhJ/yGGS/uJvuS1LVLY1pRi1iFVj8REPpNimm+vGg74doFJogeJicyKysVAzm6xD9MTrQeVzrLN+1Gfusj0ZrDhKJCl+NArd7lmwRUyZZXdUx/8ibPjLNvAKf18LVKP6rF6A/bMXKaCKejeS8J+4FL8lXqXMvSj6nd5sqQtF1tjqvDyIEWjI+whyJM9+H68SjGwOaMkZ78GJeR8uqXvNmJbFGowCWzfcCEi6IJ+nJ2Wn2gyQtx53PnLD+SqwNQA2eiw42cuzE2qAftMYMo4HbDvITet92O4tNeyYFbn/pywVKHUVKAIWsZ43DGOy1fVJllA0i37g7D5Uei1lLQ6durGb1bdc2KwpimiL4zrMKuHqcDrTcddRU2j/1VKljMKllZYeLhBW0EUQ+KdCk/MElTfiRi2YlBG2aIEYusqz/E0gy0Oa0kAsIYltVNv9GNganglBd6T+u8jOfE0YlfJRyS5xuAb1FPokyqU9Xb2IOZzI/pKPSSyEaNdYP2YwajfojmqVVVlKX8PoeUSLGkx4N9b0n5vF/WviBxHbn2EJsdtza0AOXrisTZgfCHiRrUiFpA8aGyQbNHeh9RjvcDZ9tEro0TnGTD7EENAUvtTOCt+k2FoB+C5Tb0FTu6ginR7rtchYVJp5ie6CKYIU9hSI1kEEWvIxb8II1BS/pWmQ6juwUbRoYQ2PFK28aTEoaVZkxtAFz2NLOSvKZNWyccr8+PgHGRT94tRCGG3cspDFkJti9kWpoRzoa03Mhn25cPfdIKwyuS8LCasn/ec1bC1dm7EFja3B+leLSqwpcFkAXNUazCo76MZIeQ97GtV1E7Ilu8l7ORyKTUoSFYe5up9PwSajjJwZCI889Np03T3T1bllR+2phUQa2cjIPRV2hB2Xb1IyDCoaz22k5kd+GvT850S229pMJExj2+QNIbEme13w6QNAZq9Y6SBbKqsmu5HvIbDjWMty1DkNJ+3stcq1e7PEOq0ueLyhTMdd0Tu/hA7SMaGi6NrPunBNQI0kjzhw95rtbOS3rtReEa7r48LCFwmN6tX0LneCdkH5HJmSqaWmpjB9cSlKYysapdPpauYhlafIjSx+A/dBvU58YNg/KueF0ZkA974eJTiG2DptfcvU52JCh9iJwKceOyMyzZ2e8ptFWTnvuojdQO5BI/wUHBHUdLt6Ka7OW9n2w+VQj62lpbKQZDwxkVpM1hFF0Hek+szdpKTUVP4h4SchZpdckc/T1FnVrMObKga7E+HwdMtm2sY47bqMVhl7FTePH3Pz6rO7k0jklIbjGUIAO0I/vsUbPlJgENm1BpIK0KnvbLkpj5Ze45zTG3YlcQwY/OAPgowGdn1ToWPJFwIEj94NpBVS/eZ9fZzh9OxiR+l/vXFQW5p+ED/fYyRZNSIA841yAjhqSoRm9tnAx1ggyO3JWkPHu6Du6DJON2Pa9JvJFfioSrB0URBEODZuwo5fVkPxIpkO6hAIdnkWLnrjzJBCT43OkyfbSGe3xERvzWR4EEfuh0EEpFegMMaDNtTJ+oWszPdl0YMsnTUzfAA1DOFjTgtQI+bC7LSu/Zb5H1HWviqER/sb1wHuhKv2/Fc74SAj6MpwdxixkJnK/rr/gThIgaZOgqCdrSCHW3kKRKaQBq6A/TomUx8dXFtT9l6Z2uPHbFkeIRdvm4aIb8NXoTzQ+eztZEQVuvobPk9A3nWqNmQDCZfnYo7xTTxwf0FmlqcEnmFtGU5e+mp0KS6pDVgj9ZV7qlYjri1BG5LopcEVClJ1hQo/yqHxWTGHr0iAgVqEKglLGzbILp5KeWVbjA4d43lQhTfc9wK0B5hCwlDAPPZt5bcdvg1zTd8+vzM18hzLwCGlx5TvXsaj5g7fnmI2Jux565O+J1j6ZpWakuvM/v86or2J+lwaxfHb31akG6OEayyU0w8EQtXkIuQUWhfPARp8YgOFvzJ9vQVw5hpED8KNhAsJh4mg75hKXVewcgCooBzT2VxxYP2ziJMDiMsx7osM2ppeSpPjitcZE3LbOAjl0iz2DqaWw/moT3RUfwxUISu13w+kfGAy0mjGuzPCXLylyKcgjF5DhVW9ig1lVEmRij22kPVt73zDK/Uy/VDhUXqMI4LakrUICAaOyAaK8YPm3jN3BJJ+dw3k1fD8bXVDabZ2rW53HUwqD2kohYXojZ40GL+8scTTA2WlSQz8Bt59Vpxwy8Q6jf2maEHXMt9DPYBOZM3dFkINabX9XNtKZOvwzt86z2YqvgY35bZ3ZqNzdLBji+TzlcEdad497TX/zey0+nsLeV0IkoCwAZp89ICgcjte6Z8RluDE7wVvEg72nMtA2b+fSHMxiNMqeMZgkbxguEklhryoN8ykdbe777/FiqczatWrJg/Vg2apaLst5cHOk1vZ4Hm4cibZBpI3CeDqUrBtUJcie/bUgOGmCsS9WxmnY4TA+BIZ2S3hvTPDud/CBsqI2qoKz7Sfh7D0FMbNahVDG0yzHkc24ZGpAFfT51M2usqJZh4GTy4B6IqJYxbgHcap6U84ksl+cmvCOpBD4+NGAKS9BtnDdDKfofYveSK4SejYnPTDre4xijcItBpaaUewmmE4G2+mvn0EXonrpCuJt98qaTBXgpnd0evCqsHWOzSvf90Yz2K2QrXEBCULjcGCgXNbJKTsFU7wi8ZLbbrM6h4X33nFM0YKxSEClHNW9IE8DPgSzfL4+lQt5+5+/yePN4bi+cApQ179SKwM4k7Hl0Gexhj/aC1mg5k1m8S8X3iC1FUOU5Ml5B5t2bm6UU39JjhnTWVOG40FTXZjVdFHkY2LDsYgSMV5BLpPfqJYAicBTMcD5b0eOCjYYp/J5yKfqiny1AvcxPTYzSdSmT3rPIHquRErfjzj1JHfxQFprfvOnE0Anhszs0jps3c2hcbjJ2JnARVdO5Thyrt6jTAVkPtqbIx3vivOhbj9w2PzW7SpVtvsIDVd7DEVh5UrijYKdlMx8MZsqrCa1KmvCLjVaa3yEW3LRCalHu3R0GF82fzVxJeq55k+KO/FFgH7vHTlUB1H7QVlx8iYhoxuqsEYbwSW+qd3SRCiZbbYK2YoS8PUpRSGmGaBondK2ZmBvHv0ROw05in163KnlpTO1VTDmK0bC+ngZbaNfV4acQBuaDV949ZHrCFghiCvpBl4riAydNyBcqf75dnfjKDRwW0pzn20Tyt6T7cYG0KQVLfP15qM30nijVUupoCl3JHUakDqemfz/UvDy1p8Q5a/n5aB96mDrr7Mx7FBY/ZP3Gl+ohBum87cI+rm8WwdsStEtHyK2IyXE4j11mF59OmXUbOc6JFLnDBAbvdhzUAzfw8sFH44sBwkYDn5WXiHfDHVk9pUycQDHoHRjYtjaDsrCG9V736vSNpl/IaedHgc2JgX7M49mWF4zwbu8rM4yERQrqjScyb2NLA0WLjnGnU3Qz4rf41GenH5uUNlG65SPbkSywNUfMkjcbvBUWr0zlwxOxym1gjLyHnuecC9qzh/azpifgVRxe6lwSwSBbqo0XkSd5/jpSxpOFE0cmUshPIKkHIgHvcfKCTKQ1SpJ3AbChybGqDcq1AdbTRL9YCWNYblgEvvRUPlohlLGEmvc4WZOzAt/QTQe/EEWnO1q0z6mdlsl5oyK3mZsLen58zDxfslQZ3LBrBjwYN5UdQ0s+Ag9nFK9AwSxlPy/JgQ0JKt84pWdzL6vCCqjYExbjjfloPTpAy9EUECH6oRtt8Zm/qYo5XG1XIJwBpFdZvOsC/yzMsz6qtiLExzqlcPJm9ZAmDyr8mNx7mkvC48eiZJvRlOu0tHwjATuDBkBE2UVnTgKXMg/NeKAtdbnvlmt8sLNCCDI750koPEU8WZv2+1bOlx0Ag0mwJf/B9YSpiB7awHxRuisb+4EYM5tVPFnIVjS2PzazQgN7m+aRhyOaqgSZHKVBqEV2I3iklUMOyE9bb73cHCdcYQDESnzvHe1Z/Rw8t8fABhQ4tO07+XCxMu7qvEf4/dN/7gAz6YFTSDMOND48lDyHPM8F+O4tBKWPYFukkseCYTNteN5HXU9GzohP8HzeDdvG1B715MpiCxHoba/RCAL6zA/RpskJI9DstEDwllrIgx8yKcwDCZccCQDqLLjV1jN8tCbevqrWpqk3SofhjcQZmxp8fjexv08gL1Q7qnjO+HlgDYk0G/n2UWUeOVUmnUbrcTfjOytogl3tUwgT9cJ6kdOjieetUGy8sDrU9SQcHucLp8h3FkaMrGb2sq8rjtnsQRToBwOkWmngfMAcxs1EjrUKte3f/mZS7Wq799iovuCKfZn253XogulDOKm+/UeWCnLv41kfDMPnHpQ62JAfF+pfZWrU9Zbv1LLNfUyH3cbMO/tW7qRL4JlfR522rQmDjKw3o8DQzJkXjt+wFen6NK9UTT/t+WmV8Zu9R/RGFBOzLsclcm+u6WUb5WHPplSHxo2AKU/3bPbcUK0Sos3t3eh9K8wKdublM7v6vK3Uckr7uI6DdUcsf3mxQkvzaCtalyKP4eLJdwlFurGiNReL5VRnwqrS6cuQWkm++0+GuRFJf6wIO+6J+GOrfFp1MKUINITQgVzSzhbr6GSU6NSKNBgx5Y4MBSLKLHTre/2QggYXLs5l+k7rHeYEV/r5ZNlT3D0u9p4f3FZaGlIoWJuxB96TvoZQ0kWhsboHnX8052ej7g+cl3kvXRL2ee6YcCxdWyuh+RlDvA8LPGwVGnOWgibXd8oFYss3r5IWpxULPvYmU9WwgIwYxCu/tzwL+ZPv3ANaSp+JXaLhwY3FAQHtVEYVPJxaXSao77weadaBOOss90Qyj58KkjL9TffdHp6XplOTrmqqkjb3pBI0sXzwjGWZqh1NjIRvJVqHpcKdl1LE10kD74RxA39EYQHcCtjPpEI4wnlUg4bnR0dxxTRUxEvDm4yqNqi0e5FXnt5DG2zLnBdSdB4bDuIh8NgMlr9wTxWIIe9qDS+jCz95C0tsK9DHxk2gAe2mtL7kLH9An8U0zBbuxSDKDOzmn/m8zAbTjBukMa+S4S55ViaNxEdNSeWc2vnhKCBn1LNQsHLpKeUwkKzyvMrrlSCk4WJME77pDy+VDTEr2VxPjkctZsBLDbEEJ/TMt064lZX58j/vRnMMgNJV/sl0rkbQsO7OVlHF9idSRrgM0/YuV1re5hDfZfwNWpOqPd4PzlgtJKCkyQlku7RzTFtksSFas7Hs6pVvbw0M7HfTquuV5OIY5R3TdRtiZ8irlIRp1iO2sloJauZyoeNp1fGqS6IlbS84eize3XzBOIjLug85nW0b9HS8lbRSuDufLB4/HiIOa3m1rEM3wPCjqh4IIOrLy33dcibfSUeULcF7ZXdvDtInCtfPPAUNXH/UM/9SxI2Bs0s8WcTRIPsWewPAm+aiL++TqM7AKug+ClVtXuh+4w+LMl9EfpG2Fc/RK3CakXVGLWpBJG9hOXmhRgB0bTFhV+i5cbMRKdctke8tEVpFLpg/zLVuIJlTw6fjMo6qvfaQWnfITpyD6T4iH1LWiDmC9vZ3KEWbNBh63eKHJ8rhS26hT4S5PoZ8BQ5yvtXpsmBVjaH9Vp/qQtaL8fKhgk/Jh8ytcYevJ6VqsZV8ynZ5FSORrEjkKnavGm0ZhoiX+FYSogIuyVTEkK+NguU0g4vD/5AJl7LEBhoUaoT2g4fha7FsU3XDCLnUqv6Mp1uOgWa9DNt9r83jM7w1F8oYKxk1VHdoONtP0ADSFp5dVPYuUyL3HuXzYZEfMkJT3nJFPSL7HNxGNfRq/J1bOXJqtOESzLd54eAmn9dIFwqyPj+6/izlc4xv0efxO+D2HbPYGlbuui9PqvN60tFzikjTV7fhjq3RUkkqffJIOy5gSDjxkVSeiFQWQ9sBcSpFz9toh/keG++T4yhrNkfVvp/FfqpMa+MWukC6SbT6ffnlmT719E2LgozXpn0GQE0c4poiUIDXyYWBpFN6xSOENT6ULB4XSowRB0jor8Az7UGzI+bKY0BlwK64MALRZPhNAcSJtq4gIExyPkwp6hyfPacOMMRqtlfGeauJi5tmBtKFh+ijYYD7COjMrn/ME6PL2VWFhAF2jaovIApUQEOkviwUs2yap0Il3KCvC4YKB7oHGyz4qAC90HkRP+76uaWp20Inw35whTtuPQNlGakbjMNVI6oEoPlxggIj8+DhJpUN9jN75pX0qL2PBvOaKVeL2TQjShLcJ0EgQvBuBe4So0bGkRG+9JvPcMN7eVyW1NoZH7hyiydI2nAmyg2xDUjbptg1PTu7ouLcWSdQXmw8qjdMH/3O+1yXRX9kW2ZeAN/Pwpscmky4Gu/pek2iwiF5rI4tpZJLNgIXsYocn7t0MpcLmy/49ZAG3BXpKfa4flxZCzOk7m43hmwnQvgJigW92sgXn7wQ9C9i1Z5dOgM6hKGQ5TTd3UBnbFg24WoV5rGx5HvNjtmzq1aI+TcNNAcd97Hk482VnyQk0LmVgm29kdwYqcpCd86yP1SppssyxMWY6HYyB5xgUsm9kG2VOxuS5/HBtQ8d1J85A1fIAz+IBPEGYsj2RxlE5eUAqObMUI0SpyGFcl8Qr4Qyd6+JGC7gGOSI474NTXDSm3vIpRAPRDPJTndt316BzY1Pbo5UTO4gM4+6rqjVJxq89O4aNRidHzSTvPAHunBc5GoW4j6YzYMqjbGYZghMoPjgfBz10gE9e2yey1wg8Yt6RVWM4VDMsl7SsD7CTxufevxrOqJsR5nPMT1mZTNUXOiF93Pe4cJPBn7e+jfMS+pqDSi8H4g2xOsDnU1sv3vkMuLPqdrSAXq37cM9AdAdY75fNaKojmoY9DgdiP2478IUxtM6W/2i2ajdqgylTY4lAKl/X+rz8rih0kmMv0YrLqLuWjL+ki55tV5ZslV+8UgiMt3puOl2vB51chotbMxeA94SM5p8OnF7zYfIpt2S1JA50mlyhj2LdVUJkVfpM0hMgbib4O9rXgKOBSDI04l4mqFPZRYQJ86lGUN6LfJU5/vcESu1popLAMxISya2tg4oNu3gGmi3z2aN48/ER6AH+8gETFTXEtVv7yl3eQ0Tm0eq47R8kvRRIsiTYJEws7/NOF+lhCZVC4jdvUudcNWb7M3DKv5JFsGxx34rN1M9UKcFt4UqThAaL0EMOuGeRdBVpD0WdlnpdUHy+0GUiAHC9hSr9CdLEY/wPlgzS2/wwE7BYCaBBCDi5fcv+6yhNyQ0dOR0cN7xifooeJxYbubL5/C52Z+A83JYyfE0HPbL0z7hkWk1yC3vp85tqgzlkYnAI6j23svkwHtAY1r3JZEDBuh1XGNnNCqBBImbIanhiIVIpLLzcUoGkKcvdguJKe8dBcgSFpjdvmANvJGetAaYtxy/RQ/1jBP09eRfiPBozrtlvWdC8Vu6KSg8u27clxRhjxPMIg24XSBrlmG9a5+x0i1YFw3UzXezkL0hNzEs6kHQnz2SIOZ3W9nCog2Qvp42SXxqNtXec0gWk/hMgnviA6xl4KogvSlUnkbhtKg3oW18YcSNyMtgv052/dnfJN49xAXomLJogAK8jLuYEY67DNJ/F0jl1gKMwAK8IhuOpw9cTtAY1lNgQlzo7Ck3sOHX7B17povJ28lkOXTZ52dKoVV5aN3kW46nwWAdr6RuBzTaWZPXBS3n9JOYoPilKpDTh2F2Mz0PdZK+2KrCEPm6vdVDgia3RQbVNVDjuTk4ZHLrPR+HRVWc0z4RUnozeYLnE6z1gGsgUkrtQiWOmoK8IzFYkxdrvB/nRRzoG7dh4hNybWSr55AuauF0MpYNTcx4iGLwtD4sTbP2NM9Qs8RhJ3kXzfOw4TnqtNPFrli4CmYAZrYK4r3t+979RJ3UkFkSHy3ecyBaXT1zArUJpNVjyq0PdSSDXhUjK/s8z/Ip/lFZZqbNh1BT+7I2PACrDsfwVavLsyHlwFk+32rXtVwfgum05SHvu6BDSSRkOofkHrGaP/w9CXcalU6iU1l3hFXh/FgbWbWgiTjMC7GjGETpN0Rw9AW/Jy1gIAd7s1k3V4yuEqocPFWKZJvBPqWPjYJbHflpjOLu6iVWachTA2hSrkgPjuO9ieHdyJCE5tld5XmKibInbWTgKSDy793PBXnlk02YlEc2fD5pz2Mwhhl3Yz9fH0wHUKcMZWwH+x3L6hL2HmgHgf34Bmbf3Q/NA2rPhDi/oIlkD95MJkAzGMXkyST9rYaFpAYFs7gQNn5HcLYhFtRlHyMghXE1NI0dTEEnTXa9S5rt1zSk/a3F7NPxHy4ilpGQZjRC2hC9B8cHCgRi31U+mJoaGjh7DCq5N7qx7bkmQa5hqdb3OtjPKQAnPLqrNdceANHBmV+pR88mc48dMFBpoGUBxGXxdnh2y9CqkdCPxThuVX/Y6qz7cxopOwQNWQUoM9z0zCJIJO45qOoWTfvZ55XvnWv2Ldrfd0ws1Gc0Pj+9pRsXP8CBNwaX/o4CONzCi36D+uLK7lFUe44SGFqFL1Q1jjMNGaCV3pX46XXGDdOVdlBsEKXSgZ+djEoV8SmeUv5+9BxUY8f5HBDFn8EBbE+scnXxc97M76rEcLpbXl7k6wkV+ObYsIguYUwymeGYPmQoeoKytlDkKcaJt3ZpIbWnepnNrwIdgjXoW3oE7Fc3w2ajWPxo0nImRfqHR90XbCrvPN+vE7P2iEQNnkLi+5l6HJCfa4mF0jLLkbNuvCij4MAIHgxSdW8Kx1IvRnyCZ33YwiQltd1uecxER5okH7tULOpbVK0CjytH46gLbtz9/hPZnhYD0L4lRy+G3aPNyzWITwoL5wh+6wBXzgXgSGrUvm13jjQGbIV3G2tQAr3em4DsKi2A0t3ET1h0YbRv2Gb12DnCXmk0p8RRvyQqSZjOLhOwDSdU9nEOU3aZ6aMY8t6PjzPFek1LaajhD/scWpPF2frduXFxmAWDvF4HwJBANj2bxdTuFSubcGXGlwGmOlj6gU54wXxLMR/reKvPxtesOAneK4v0FXeGz+UD69RVk8UTe69VXhs5HXNzsSoJwGjUKQAnnb1JQSW0po8o9OQk1N2ygfYOXr2Fvgq+XG15BrRrS+8ZfrZGDgIX/+QbRylBpBmdNNMMtibkmcW1N/vaB9kN2FNXIXw4DurAgxmX+cXTTqaws08ZfeKSTf1YQRxgHUIXp7TI4gW+35n20uptG0ds/tgvjQaykZ1afxFHlD9YMnZoqDa2/B7PPd99hmej1RZUr4sL+Hwj82SVGI9QfOmwSlgvU1W6JOBlNLcMk8NFWqfDgVvsrIbIMYcAqiAdniS0roA7DrV4N7e7omlg72nFfPxy5No7sV0IdtLHH9G4XTgeqO4bIEbW4vzetNUGFpIULFM9saEpjMphoRno4LnOAZ10uUKatg+Rhx9vyeF4ROQCbcR7AXmuF1stji8rN1tyCDp8ZFx4Zskklz2jTnjLINyYHIOZ8vEYJTmykMI+vjuAxKfIe8ITlit8p94CMuwvuSpg8HO3AEUkC0BGpmT0Wz6KK+IypNqKXvohHYJOCdpFHSuBt2G/aGgaL1p6TknEQZDbcQ91gT84xNsvq95uFcRv7jbZljNdRjAGPjYEnoy8u3uW6S9oPKOwp3L9ZXrkFGEdYnUvvtyt1kkSaXRojHDJReCeufKBwmloWXog2EeE8pHDQi6YIikNc860AJ5pka86euCkFgAID3uvu2bvSn3D1i7R0ZAPgStJEHCwazREJzYP4jkLkFKyJhoaVGRzoC3WLFo5LlFzwz6PUz+9ybvUbrm2fuxQcKz8DXsQnBwXHFhUruiShlhDWo/belXbyfTceR6aBsmlb/N09bYvd+JrlYQzClprtMW4oYZ45OHSUvLceOIzo6j8Bgl74pXLjNzOXNKg6afx5teYVIl7yF/w+uCBNksMPITpGzMKxiTcCJFoE9Hb2UR5WK5H8sbbFxSvQho2OVTvH/1Kmnuc3x7WS7eFamjYfZ89fr6jYmrr65gGPaCZl9YFqtHeWAytrLhVBn032KfHIMRDiuSkKZusdM9Ie1AGTeoyrMOb1S+MsvKXKUpsYNMOwur4IGmy54L4NAKx/3hRdmT3yxrpsnyGdRzeI2s8tCA70hScZNP5CCSxtLhCehuQvqEJk+mWIna9zzBYWk7ImoMJMklJny/u7eF7yhdS8flNd6pk9ox6lk4R5t/Sxz10+BASAEIp93jVRrnLOVfynEvkg1mfyqWRTeAHbY4+4DIRBeHToqlrlkGWJvcchK8sZNnJLhCaXmuCUq0qq1rIuhprPh6RWU2k2BegfXgeDNzlibmSXOIjMDw/8WAR1X7duivZLCUscA5hFr2H22B07pb3cmyi8EwTSdzxeITgq99RHTSTeStag8ox7C2Fj6NE3pbeBKryvPnyekUcYAsf8BTe5QZkp/vNQESNS5XhCVGmBcpiAvLRsuq4ZoHRimqCm6Hj7lF9jliz1wV8jHALa8fGgGb1mi6k6N5OSTDYdl7iEaaA7e8wN9d7kA7X0zDeG4tXozdd8MIXgtqMdHz5p4ikQaRdAh+kWTO222LMUxDREdMtSl5QO26kWcJ8yndImnib4MdznidD3KKJ2DxnwTdm9H1nqwHOlfvHu+1jWrNKshvShCc/56Lg/Ed9WpTt09fNsxDmjw3as0anN5Mc0TvejrgdHaM6wU3uTmbdDcMHSnqs+zzbIlgpmLfvRgard+/ndPeZM/SyeuFiSR9IWsglrVcXuF4sXLz4tkEPTuXUhwO+IPFWqQEJ3fMSfj56KJMz8tXxnxRBWfG6Z69O9q9NLBaE5WkOe8BhvdLAOHyIBAkxVKKo8WErcjIlYEhmlU163gWsOdRyxEtIUx5tgf05NNnTsz1dtamnnw3BLiC3vKg/C6SPuXG2zsSKcKLYL7Rg53RHy24BPy/YkuyCaq5+2pLrM0SU1ejwOcCpabQEyAmy3Er3HKdp0gsuK5VcnafPfzhwp3B0kSo0M6Ogwk2RZqUqT/d8zNTXFuguxa/hhj5xWcXOualt/nUs4Mqa5ocPBtkf+sdZ1sS8A2kSVK+hRR/h4PprAHWcZ79WiIwBPqvI9wrHZDPayt2fn/uHWm+1Dy41qLho0Ipd0mBVdIHSYHSxUegI59CBTssw93BsPO7JvW1IxKqxsWOeptOwlv8Wsy5QEqdJgt2DiJg05vEW4+0EQ71FEAQKdtf4ketYGD+JrgDr3DLnZVFMjPUflpInom8YJ7/hdMv69UmncqQoS7s+xz1X6gN5QxtdZfJaDsFQRiDJhh8vDQvgAE/HDhoB2lL98XxOGx0LiqPEUduj4WeNkmesEzaR3+J9te8JzjidPKyCj7dcbjtQ6uqSnvIgImZcTR4+sJq21xG3zNbpVtePjWg7WZCw4o4u1sJ5jqoapnSTfuLFSelkNB8w/FiVq1PnIZ1Im+aYxc/ZFY0BOPy4YEfSutnmjW/jenR6xItnX9gtaq3ZmXcpYQeaDzC71JCLvhv1lQXpPWpNzLR1x7W9J+XwheawePVU5Tkw2A55xi1d4MHKxjTgRFQHJGeb8XDq1R5I3rTuVZGjv1w2LbHIwES5rkOLMx8h5smCWB4xfJObXNUeExoj4D/SQCmJjhqT17pLyLlKIFevUrOwq3i83956tMtkYLLuFMr+QHG7B5Zwia/Gx7N8nDu5hSOc8D/vNay6OteEJdBv66ERtUPLP89Afkf0fJIQeStSNp6C0iGILWkSSh8c8FE0/Flt193MUQAzY2TRZ3rAgU+AWxAjCIhspYO/Qnb06tuYqFD9rAXSdLRC0OMuzU46ZQMLE+6pYI7R9eRXuBvhMEYInx1upowULp9lAv+Ejc752IEundSnBFb47T2LLw2QwUEqbYdzDx1g99lfdVOVPqq3J+RCffBeTriDRGEhveUeB8xX6KVGZNgIN+PzOV81M71SKW8eYgku3lAwAdHzsRV05FKASBzNu06t7TERQAEP8ew0XjYX3Jq7W7T3GxHSJn7l5GN519OpRAtwuuVZiEm6vjN76i0xkpjRUfBHAk9s/ZHghllVMLx76OpyJLNn/YnTcxIvePE5llub+kiJ+SWvzWIZJiv+9mCmffCqtM0ryU18iwTTp0/U+vu/2NVLF9yclyoPr0qmdyU0GQnMbAZeifbYxupsyxckA3PzpsvDmSDEVh5XdQHuQcS6CdPy5qitm0FVHt9jdaSpqPhi9VnxsY9YX+iSoNmxo3EwD0RnA9RIP/PHeT6dW0Gbj1uAWfMHHZVmWTdgarQnsLBoIZvKmWpln7ByvCN4nLOoukvsKrHtqDFrgj1cVLad3SEorbRZjGn8PXqaA3OgAaVceLqYbJOnrIbjwvBwi9GUm3Snn+iCHUn5mhfeAFCLCwOIcd2XHLl5QwPEAHWyFFAO0fiqBKpvOS7b9eo+qqGcysMPny68U480hLzVZCI8zOKEYDIoc/JzZoRh4hpiriadYWM04ucOQqwshQQe7PX3KNXt3bN8aba0U6ticB0xfFW2bnoBrxXPYPzYNeaZCgzc3k0lW6gR8VMRSO2deV0oelHG3fnrC1TwlWDe+mr2eywBVUy7Qu7nzVFCDF72IYfrlCZfPC8PJ3ixWQNMbX+S9+AWr89yLcUcywR9IuFVS7du/X9b+Y4laJX1yHc5W3QD77TDu8ZDYyZmgW+8txHz7sN/jjQx2milXZuCSqo+k9nQmYnIQZkvX5jBn8S/Tf6uk37VgGHAoJ/ZEiRaSFB5U7p6UoNKVrHu41D6aDHGLiOZU2RReiegC3YOGCO6gCid56B1YP3JwoMHggXxOa4NMOVdRXowPOQTAaQQpGID6WrF4yWYpEJLPqNBuBEHBRwekWDd9XtMwfcRKteaLJ2ln8NmNT0s69E4zs1jGE4yMuStK38GbnqZdJF0Dp+A7NvdAhO6TEJPYjQQsR3qbr5z0saCEWBZ8rD7/SEvcz13gE8xAEUI7TB0C7WfxLRgk+Y5xT4J4KPmU23C16YgUu/Tr0bc7ZHo/ME+TuI2lmMasnF8eITAJ9i09RK4veLDk5AHIhsgsyYxLrtuDr2Ni29LrRz9EYTxtJAKN+EHB8j6JLqpltfK++X2VDw68+4/p8M4zSFaz1ArPeexwRM5Ox7AH758L+ue0+FL4N5oR7Xi5ZsyD7ehP1GLqRd5C7XSz/NJJOV4WVrHUwA/mN36S36CRPi1tkWXt1QZQrrUzDUzi8XIu08Ty4f4OCXzU2LqDAmnsKCxQpIPN+pNQQaSQ1tfUyyOl2/ZbwLf8ps6H39zAVJKWVNc+tL9cNiekeOYYSdfkyvOUmgICgAtuEzdLB9Y6TckQEoQiit0ox/zQmSyaWfnalLEYmCoxb0U2ebg80lzVdSVWctzGqQ/vmjRMXQVsFPimtkNfTjcBoP4CPFRXsoMYDqLsNaTvuvCsh70w5jWL1FYbCLD7MhWe+wJEe2NpVQ78uU3HlOG4h2rp9ZirbBE4KJ12Vxavp5SPBHCqihD6jwVRYCKVYmVh6y1bsb6GLXr/iSfJyYn3TiPjj1UqNauzlFaXJ13pKKpWmxuXDSxH5+fEI12gbCCqsi2WX1DRLtcXVKStTwVCriuxxD2fh1N09W5lR118Uakt5gdhjH3A/lEvPvnHzWwbreY/pUsK398yeLbHbDy3R0RX9LHCbugPAgUuu15t6PK4ZzTQG2AirZ8UrmCLxOqQUtgL8P6RbsaYf6sRg7vGacnFVn8+PFhgDxpjSuiQk2LHx0OH2vw3cAv7u5GMdsZg6BDW2JG3WB4TJpV0ZGZla3WQK0cHXnsPqojBwTsVGSCo/NqhQsI6rLZHTQHRIwSq1iFvEvcUpknpRQW7F0P1VCf++Q9p3kFF9XzOZUJJgBcTotzlskAnT2b5fUodIUGuX1htKYFk/hTpE4DYjhxHJm7bl8Xs0FNNWyjkeBGpSHQkNkTfAPrv6UlDgrz8e6yf1ahmNCjnoZut3PR1Tsb2TU7PL9oQjiJDhTVb1GAl0evMO+mCJWCZMCCMFOMIXAqmGYsgdmDIpjTZ2aRgbrZwMyV+aDVv0Ohl7fes2vSZItTUP5g0CNSoA6GY4mr0GQybw6S6YiN6BAO4fuaoCe2/y6hO0nlB4r6hUSNYCSlDRS30ZXquvKXQ1GFd5vLBI/WhzEVZxEE8OS4nlc3X/qJmj6OmI8WN4cSxwn4X+bzseVBPKkg6Fawb7jKALqZD30oSkA+kG3ccfJ9JHfw5ucPkeUO4tGaCq/n3qZf1qkbTl3FBIPY2NM+E6+GkgEN1iMMb/YXNOgYI2QHzXYORE/lpUD/CG8KkLcXVfCqVnEiNhf+AREofOtnpqJAiH4nYtmnxvAIaPUZYmgXYEMSn+8eUAIzdb3t97wejh7HEQr5b7TgsN3FUCzQSYIv5YPgbN2mek/Uv03weLXZSqi2TaVibsgPnvVAwYiRpdBmlIP+LtB58BJrA/dv6V2fyLTaOOvAjXsyo09UGpMZVA6p/LIrmGXdmaPZreJingAf6ZMtqF9qGvND3g2On/IC9ORsp0DNDeIc9SN1wDqw0cLklYZFcO8NoAcfuAH/mjUxnYiKP7EkRwtz0WMzapibQk4ol6ibIywKiQCSn5T7qUIgIQtjYabO9bIV0j2O4hVlQ2XKdJUJpYLnMNkmZSGwsZkflzeBSt5okGBgTddmloI/MPxk3poUOFKG4EOOho8t1AfbScT7vgXGxt6+SOvN0G3GhZYnqmZ2zOLNdwnoZmg+0XHn8i+Mi1mnaz3FX17OrCRnr5oC8le6pRbTUrTQGsHn5blKfJIOaKIHXVc5hQcC6e0SOIxCixoFiy6EcEp9U9Ok4RUHNa6B7fPOFMM0AORXGIR9QWS+KBNdRBFGK3IALj+Pp9JEGCLvsssnYJbkfd+gbYZUQHEQqdBoMz1hIlhto84AZCPAY+Wqo7dLyTcTn4IvPsWqKYd55VVuAXVZzL6MID7zbMei6iNGSs3s3+grdJEwskhw9KUGCQjIVNEB3Dk9rzwa0urKcE59kgsvc7w5ykSDjK+3pKCwXjt5X6yI1VWEmaZ7tI1GTZmORTrJHky49S0XnWUqLTjr+tBRgx4+zGly6uhjmMb2nAyfq73q3sec818L2zuPwVlsnAU6QoGbzD/Eba1HwYgemot2iVDnw+kAbLxSQ3cdj/+JPiKo9vteX9o2frVXshOMjVQIj77ZD9+h2xoLawItTaFOiCA8Ae7xgKEWMZ86UucUxdh3L9mCOGfUR4a7JyonIhw0o9rv7D1grlAWpXK+N6ElQRV72NGH6jgsamg+yrJ8w4QQu6SPW/8EqSNIviMKA4LKOPLbYUxL+wDkU7WO3ExwL79nNvA91fySOACU1zqU/PKF5Z3Mn3c/l2WNlH5A6xSlSQDry18ejt9jiukhbUKDyDoZQVm1P+1S0uCJwmNLyI+crofJnbGvb3Em89j4nEgcmYJX3B6hRJ54j+pgwmVDkPd5P1LyJydmTfnKNzMUfga4zTYy+14MQmw1LdCkW3FD5cEu2DOfKcyK6aAzM7uiRwIkbYl6Nxs+FaJQQF1HN1iG8Kk/8556Xdjah1ykVqrecV4itUbK6cg0yNSipHl0bQvUdyxygcPOjTUvwBttRSkYE7iP4v6BO0Jjdi7mgOSLl4nH0gB6CfBCfw/ohCdGRmbV3ahOic0jOErng7fcqZO0OOc9QRIv01w3Gc8Hq/XdsK/rcsKI9uYfArFDnMRoj6ehZd+fkqvKN/5AQDNiUQEe3ZKk8ocFHrbWNcFj55As8m8a8ygCRrIdsS/F//K8iNBI7L3u9DF/eHlIVwEkbdTn0xpA2sOf9RaPA5Y/GZAFE9/n1a+61MR2uitCtRob4fANlqiCuEqgVa5PajIlhRW2RE4L9kq6WAaZ5PuXze7Bc7TxePTqUEkcDPtzPr10kMcKNEopup3p1p3x4Zkkxl0AUb598UuodpuAnOFwzAQdR+MHUhgZBP+MWbJJb32Flsh+EHQ30jigXmmhacMXchF9rBTDO0+Lk1B8g5vI6XTw5Rfp8tVuNhlHGsn5xZnjK2yZx4KaOkV4Ya6lXHHVOCxQ32vAwXxrVyZoO0NZsbGNBSKjaINKtElR2ay0zMuxEYOvSIJNJ/t8VerVzwxofKfQ2RS1bghDIKPJFoHi8OLzcBHSafY+ipq2c2VXCAzRIHCpJYOezW2dJQPZUZBwNkWJDKEsV5OPncGtFGVl2ILJx3xRh9uqz5OZp2mUuViIkjrlAHMutVsQc+Nk5EhMmd9d5i+OjX0mjdixTughW6TIWwbXrlzDnxg4BtOHLeMqhCWiXHcSxdNfudGc8kZ39YUyPdq0QkPkZpy+H74PDTWG/WxtOTha4v0r9+JU/PkhdD+3w8bgp8YTKHjL+jgiZq/88WRZIxmGAUEswNza0yQghTJ6eFqdNmGQUO27drioGUif/FC84tSqDX5hQdDSSyAvv0dz0AzmNKEDJvzUV5r520Ox1DPlS1jdZXgcatbLYoxT61G82lFdUAVHMxvZMg7+mV0BQFvpDOKrSQ0oWnNUy5LrDIUarCdJb18dorbB6lc/wWG3nAvfRjeb9ajgNQAuPPLV5BoJde5Jw1ZqEwF/cy0jvPiL/DiAgi4Te1dPMMNfmSr25OaQekS2OFpTt2Q06iC0MNiqVJW4+XsVQeLDKBltnYQlgciki6ekG/DdkjoJ2uEN2X56RS9uu6D0YdkT4z3mKZk2t+JiPzsCaix7GYiZZm5ze9q023sgbgcld2RVy8Eh/65Ge7cEK09wrfORhRMtra4vr11hxF/wipBUpoXVjCnhHie6i9VtYrx598KMSvRdW2Vy2UZjjn+U2EVXb1UFgAku0RIP58uC2Xy5W0OqvnWDm6WGVtiGHUscxmk6dg+E7BpLJ7UGavFBJuAmOsi05Ozr44Rf0G8Uo4HHEcIUW/r1klUlBf1fdXP96ikBK46r61Y9n3zrKr2c6muWDq1eu0Jjdoy4bB1cqxAhjAaZ2EhkyXTq85y3yuW29heI3PQzu6REW/VZEKPjI3xwIcO9s72BEgqESCkf2oglIRV/TyKFM7EvehwLXeeZ17mxVPu45OYvqFwS1/K3RTr+Q1T6iTdA4PrDEfPJAFpBll9zSp5p33JED/9stdSfETh6wmHK7pc9UHH5S+dmZ6yalyXWVTfRjdFfadTj/kHHSaP/Pjj7yT0bjBMEQoMIjyIiJDmB9k59Q7iMXTHWxY4e1j7fJO4O+nT6FM551/scyvT3M+RtRG73h08NLTuCK0CADNo46uHJeNS54rc/E/r7FEAKHZz/0x97rX8xOMCCh92U0b4twXRWgFdJPZVeQQMvejBB1tAX+SQujMPgpCH/EtJLUPEVsiMZN6B5mYRDvxpZwu4YddV1oUaNzWnmeGvBT4aba87l9EuYV2SSO92etsiqKvZhdmBzkzVRRESMqao9cYTUbgPfEs017u8vvv0Tt0sKD/0RzShDzGp5LoNYCFJpmMnqRorbEZrjMCSox95EHDspI6mzVj3NCiBTxiC3AxKb4CEE/daY1vz8tstkH3sV3JUT/W/SzQhqWQMI7/IK+i+d6TXv10UHPRquxRQoLNbza1H4jE1WBZl4iBKDoztGmwT1sA3gJ4uXRoi/mqg4fNATYNngKwkrX/N6nf9ltuAWnfSKojlXiECJUOhDJJHTj+8ZAaJ5GUIhvO3VmwcbVnr1g9ngi0fVzLlEvI736eOEmhhHcX/g1FdPREWQdZwDmQBCvf03FW0o8szmCNAP9tXWg6fS3o5wEhjcb4feokkNb/N6Qu0xHQ97ZYw+FYmjXzv5+TV2hhpkdODVnFfWVlzOi9ykDzKsIzX4+iN8s0bjlwgzc0qGIjti/rl/KzxfWc7JVwsNZbIPAUQQaKNnVmfiL7vIANlwchWLOsRPL+oBjgcZrf2OAgR+61FE0uPFo3vvNySGEztbRtAG7eBweZck+H36hYt7b90Oz/QHpot+0Svy6d+UEJt721keubL7kCyrjvcENvNVTMlE9XJl//bkEsOY4gHpZ3rqoQaeAaIODwMhFwo9Y34e8tfhkOed5r71RSiTSWYSTWF03vAFWbWBUhI+hcHasMwty+Art6n/Xm14fNE7j7pEmEBoOQLJgQe30hhANwCH4GvYvz/E05fV/RyEhbyYvcIbbYb569/++mMD+h/Ok/+tEfMfV8X/MXPHf3wYx+Odecjeqf/XX3/sZv/977n+/b+H8b//7a8lq18Q/7hUrt1e/YfF4z8elf/6/w//1/b/DDTX+x/r4nF4w2j7T8/NLan++K//l0v/M/hvm96//gY57ENW/+cXf/w9/3k17WlXZ/96RyZtPVR/+19O0/vRP0NfmH9bav9trflCfcH+n/8LDdYdssleAAA= -->
