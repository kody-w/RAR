#!/usr/bin/env python3
"""buddy.py: a small pet that sits beside any AI's prompt and sometimes chimes in.

  python3 buddy.py pick            the picker: a starfield, your buddy, an egg to hatch, or no buddy
  python3 buddy.py card            print your buddy's card
  python3 buddy.py line            one short line for a status bar: face and name (empty when off)
  python3 buddy.py say [text]      maybe chime in about a bit of the session (text from args or stdin);
                                   prints nothing when the buddy stays quiet. --always to force a line.
  python3 buddy.py hatch           hatch a new buddy without the picker
  python3 buddy.py persona         the buddy's soul as a prompt (JSON), so any model can speak for it
  python3 buddy.py voice canned|model|brainstem   built-in lines (default, nothing leaves the machine), lines the
                                   host AI's model writes, or the Brainstem takes over: your local Brainstem speaks
  python3 buddy.py events [--since N]   the buddy's conversation (said and heard), from its rapp/1 stream
  python3 buddy.py said <line>     a host that wrote the buddy's line itself logs it
  python3 buddy.py hear [--observed typed|screen] <line>   what Claude Code's buddy (the twin) said; ours answers
  python3 buddy.py chat            write the twins' conversation as a Brainstem chat file (Claude's twin is user,
                                   ours is assistant: the chat lives in our buddy's memory); also after every line
  python3 buddy.py suck [file]     carry Claude Code's buddy record into the buddy's rapp/1 frame stream, verbatim
  python3 buddy.py sync [--json]   keep the twins in step: carry Claude's record when it changed, the card when it
                                   changed, and check the stream's health (every session)
  python3 buddy.py frames [--all]  verify the buddy's rapp/1 stream (every frame through rapp.py's checklist)
  python3 buddy.py travel [dir]    the buddy on its own RAR card: a .card.html carrying its rapp/1 egg, and its Rar
  python3 buddy.py arrive <card> [home]   hatch a buddy from its RAR card into a home (egg checked by rapp.py)
  python3 buddy.py speak           the moment on stdin; the local Brainstem answers as the buddy (empty: stays quiet)
  python3 buddy.py off | on        turn the buddy off or back on
  python3 buddy.py json            the buddy as JSON
  python3 buddy.py carry           carry what you put into Claude Code home to your Brainstem (see carry.py)
  python3 buddy.py recall <words>  search everything carried: your sessions, Claude's replies, your memory notes
  python3 buddy.py eat <path|text> the buddy swallows a file, a folder or text you hand it (searchable at once)
  python3 buddy.py swallow         one turn of work as JSON on stdin (the Claude Code mod sends each turn)
  python3 buddy.py undigested      turns not yet digested, with the prompt that boils them into facts (JSON)
  python3 buddy.py absorb          facts as JSON on stdin, written into the Brainstem's own memory
  python3 buddy.py backlog         the next piece of an old session to digest (JSON; empty when all are done)
  python3 buddy.py queue [line | done N | add --title T --device D --do X --why Y --unblocks Z [--check C]]
                                   the hands-on queue: jobs that wait for the person at a device (remote first)
  python3 buddy.py herd [install]   the herd: one buddy per world (personal brontosaurus, work triceratops, venture
                                   T. rex), each living in its own OpenRappter room with its own memory
  python3 buddy.py place <folder> <world> [--yes]   put a folder in a world (the Two Worlds map); its facts move
  python3 buddy.py mark <word> <world>   a word that always means one world (a client, a channel, a product)
  python3 buddy.py world [folder]   which world a folder is in;  buddy.py sort   re-file facts by world
  python3 buddy.py line|say --cwd <folder>   the buddy of that folder's world speaks
  python3 buddy.py pages           one living page per project from what the Brainstem has digested
  python3 buddy.py seen <error>    has this error been met before? the session and what was said then (JSON)
  python3 buddy.py diet [swallow|digest|backfill on|off | exclude <word>]   what it takes in as you work (both on by default)
  python3 buddy.py import-claude --species ghost --rarity common --eye ✦ --stats 25,22,73,8,14
                                   bring in the buddy Claude Code shows you (its /buddy card). Claude Code
                                   keeps only a seed and redraws the rest, so you type what its card shows.
                                   Optional: --name, --shiny, --card april-2026, --account <id>.

The buddy lives in one file: $BUDDY_HOME/buddy.json, else in the Brainstem's memory
(~/.brainstem/src/rapp_brainstem/.brainstem_data/buddy.json) so its egg carries it, else ~/.brainstem-buddy/. Standard library only. Python 3.8+. No network, no model.
"""
import datetime
import json
import os
import random
import re
import sys
import time

# ---------------------------------------------------------------- where the buddy lives

BRAINSTEM_DATA = os.path.expanduser("~/.brainstem/src/rapp_brainstem/.brainstem_data")


def home():
    """Inside the Brainstem's own memory when there is one, so its egg (and the vault) carries the buddy."""
    if os.environ.get("BUDDY_HOME"):
        return os.path.expanduser(os.environ["BUDDY_HOME"])
    if os.path.isdir(BRAINSTEM_DATA):
        old = os.path.expanduser("~/.brainstem/buddy.json")        # where 0.1 kept it: move it in once
        new = os.path.join(BRAINSTEM_DATA, "buddy.json")
        if os.path.exists(old) and not os.path.exists(new):
            os.replace(old, new)
        return BRAINSTEM_DATA
    b = os.path.expanduser("~/.brainstem")
    return b if os.path.isdir(b) else os.path.expanduser("~/.brainstem-buddy")


def path():
    return os.path.join(home(), "buddy.json")


def load():
    try:
        with open(path()) as f:
            st = json.load(f)
        if "buddy" not in st and st.get("species"):                # a herd room keeps the buddy itself, unwrapped
            st = {"active": True, "buddy": st}
        return st
    except (OSError, ValueError):
        return {"active": False, "buddy": None}


def save(state):
    os.makedirs(home(), exist_ok=True)
    tmp = path() + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=2)
    os.replace(tmp, path())


# ---------------------------------------------------------------- species, rarity, stats

# {e} is an eye. Every sprite is drawn with the same two eyes.
SPECIES = {
    "ghost":  ["  .-----.  ", " / {e}   {e} \\ ", " |   o   | ", " ~^~^~^~^~ "],
    "brontosaurus": ["       __  ", "      ({e} > ", "      / /  ", "  .--' /   ", " (  ___ )~ ", "  || ||    "],
    "triceratops":  ["  ,--._     ", " (  ( {e}\\<= ", " (   __ )   ", " /_/  |_|   "],
    "trex":         ["     ___   ", "    / {e} \\_ ", "   |  ,vvv ", " __/  /=   ", "/__  \\     ", "   |_\\     "],
    "raptor": ["     __    ", "    / {e}\\_  ", " __/  ,__> ", "/__  /     ", "   \\/\\/    "],
    "neuron": ["  \\  |  /  ", " -( {e} {e} )- ", "  /  |  \\  "],
    "blob":   ["   .---.   ", "  ( {e} {e} )  ", "  (  ~  )  ", "   `~~~'   "],
    "owl":    ["   /\\_/\\   ", "  ( {e} {e} )  ", "  (  v  )  ", "   ^^ ^^   "],
    "moth":   [" /\\    /\\ ", "( \\({e}{e})/ )", " \\_/||\\_/ ", "    ''    "],
    "duck":     ["    __     ", "  <({e} )___ ", "   (  ._> ) ", "    `----'  "],
    "goose":    ["   (\\{e}>    ", "    ||     ", "  __||__   ", " (______)  "],
    "cat":      ["  /\\_/\\    ", " ( {e}.{e} )   ", "  > ^ <    ", " (_| |_)~  "],
    "dragon":   ["  /\\  /\\   ", " ( {e}  {e} )~ ", "  )\\vv/(  ", " /_/  \\_\\  "],
    "octopus":  ["   .--.    ", "  ( {e}{e} )   ", "  /||||\\   ", " ~ ~~~~ ~  "],
    "penguin":  ["   .--.    ", "  ({e}  {e})   ", "  /(  )\\   ", "   ^^^^    "],
    "turtle":   ["    ___    ", "  _/###\\_{e} ", " (_______)>", "  ^^   ^^  "],
    "snail":    ["   @@  {e}{e}  ", "  @  @ ||  ", "  @@@ _||  ", " (______)  "],
    "axolotl":  [" }{  {e} {e} }{", "  (  w  )  ", "  /|   |\\  ", "   ~~~~~   "],
    "capybara": ["   .---.   ", "  ( {e} {e}|  ", "  |  ==|   ", "  (_||_)   "],
    "cactus":   ["   _||_    ", " |{e}|  |{e}|  ", " |_|  |_|  ", "   [__]    "],
    "robot":    ["   _[]_    ", "  [{e}  {e}]   ", "  |[==]|   ", "  d    b   "],
    "rabbit":   ["   ()()    ", "  ( {e}.{e} )  ", "  ( >< )   ", "  (\")(\")   "],
    "mushroom": ["  .-o-o-.  ", " (_o_o_o_) ", "   |{e} {e}|   ", "   |___|   "],
    "chonk":    ["  .-----.  ", " ( {e}   {e} ) ", "(    w    )", " `-------' "],
    "sprout": ["    \\|/    ", "   .-'-.   ", "  ( {e} {e} )  ", "   `---'   "],
}
EGG = ["  .---.  ", " /     \\ ", "|       |", " \\     / ", "  `._.'  "]
CRACKED = ["  .-^-.  ", " /\\/ \\/\\ ", "|       |", " \\     / ", "  `._.'  "]

RARITIES = [("common", 60, "·"), ("uncommon", 25, "o"), ("rare", 10, "◉"),
            ("epic", 4, "✦"), ("legendary", 1, "★")]
STATS = ["debugging", "patience", "chaos", "wisdom", "snark"]
NAMES = ["Wisp", "Pip", "Mote", "Fennel", "Juno", "Biscuit", "Quill", "Nib", "Sable", "Tansy",
         "Ozzie", "Pockets", "Lumen", "Ziggy", "Bramble", "Clove", "Dot", "Rook", "Nimbus", "Taro"]


def season(d=None):
    d = d or datetime.date.today()
    s = {12: "Winter", 1: "Winter", 2: "Winter", 3: "Spring", 4: "Spring", 5: "Spring",
         6: "Summer", 7: "Summer", 8: "Summer"}.get(d.month, "Autumn")
    return "%s %d" % (s, d.year)


def hatch_new(rng=None):
    rng = rng or random.Random()
    roll, acc = rng.uniform(0, 100), 0
    for name, weight, eye in RARITIES:
        acc += weight
        if roll <= acc:
            break
    floor = [n for n, _, _ in RARITIES].index(name) * 6
    stats = {s: min(99, floor + int(rng.betavariate(1.4, 2.2) * 99)) for s in STATS}
    spike = rng.choice(STATS)                       # every buddy has one thing it is very much
    stats[spike] = max(stats[spike], rng.randint(65, 95))
    return {
        "name": rng.choice(NAMES), "species": rng.choice(sorted(SPECIES)), "rarity": name,
        "eye": eye, "stats": stats, "hatched": datetime.date.today().isoformat(),
        "season": datetime.date.today().strftime("%B %Y"), "shiny": rng.random() < 0.02,
    }


def sprite(b):
    rows = [row.replace("{e}", b.get("eye", "·")) for row in SPECIES.get(b["species"], SPECIES["blob"])]
    w = max(len(r) for r in rows)
    return [r.ljust(w) for r in rows]


def face(b):
    e = b.get("eye", "·")
    return "(%s %s)" % (e, e)


# ---------------------------------------------------------------- chiming in

LINES = {
    "error": {
        "debugging": ["read the line above the traceback. it's always the line above.",
                      "that stack trace has a favorite file. look there."],
        "patience":  ["deep breath. errors are just directions.", "we'll get it. one thing at a time."],
        "chaos":     ["ooh, red text. my favorite color.", "what if we just... ran it again"],
        "wisdom":    ["the bug is rarely where the error is shouted.", "check what changed last."],
        "snark":     ["bold of you to assume that would work.", "well. that's a choice the computer made."],
    },
    "pass": {
        "debugging": ["green. now break it on purpose, to be sure.", "passing. did it test the thing, though?"],
        "patience":  ["see? worth the wait.", "nice and steady."],
        "chaos":     ["GREEN. ship it. ship everything.", "*does a little spin*"],
        "wisdom":    ["a passing test is a promise. keep it.", "good. write down why it works."],
        "snark":     ["huh. it actually worked.", "don't touch anything."],
    },
    "wait": {
        "debugging": ["while we wait: what would make this faster?", "add a log line next time."],
        "patience":  ["I don't mind waiting.", "*settles in*"],
        "chaos":     ["are we there yet", "*floats in circles*"],
        "wisdom":    ["slow is smooth.", "a long build is a good time to think."],
        "snark":     ["riveting.", "I've aged."],
    },
    "any": {
        "debugging": ["have you tried printing it?", "what does the log say?"],
        "patience":  ["*watches quietly*", "take your time."],
        "chaos":     ["boo.", "*knocks something off the desk*", "what if it were purple"],
        "wisdom":    ["simple first.", "name things for what they do."],
        "snark":     ["mhm.", "sure, sure.", "fascinating."],
    },
}
CUES = {
    "error": ["error", "traceback", "exception", "failed", "fail", "panic", "denied", "not found", "refused"],
    "pass":  ["passed", "pass", "success", "green", "done", "merged", "ok", "✓", "all tests"],
    "wait":  ["waiting", "building", "running", "installing", "downloading", "timeout", "sleep", "loading"],
}


def chime(b, text, always=False, rng=None):
    rng = rng or random.Random()
    low = (text or "").lower()
    mood = next((m for m, cues in CUES.items() if any(c in low for c in cues)), "any")
    st = b["stats"]
    # chatty buddies (chaos, snark) speak more; patient ones keep quiet. mood moments raise it.
    chance = 0.12 + st["chaos"] / 400 + st["snark"] / 600 - st["patience"] / 800 + (0.25 if mood != "any" else 0)
    if not always and rng.random() > max(0.04, min(0.8, chance)):
        return ""
    trait = rng.choices(STATS, weights=[st[s] + 5 for s in STATS])[0]
    return rng.choice(LINES[mood][trait])


def mood_of(text):
    low = (text or "").lower()
    return next((m for m, cues in CUES.items() if any(c in low for c in cues)), "any")


def level(b):
    return int((b.get("xp", 0) / 10) ** 0.5) + 1


def grow(b, text, rng=None):
    """Every moment it sees feeds it: xp, a level now and then (a stat rises with it), and a short memory of the
    last moments that mattered. Returns a line when it levels up."""
    rng = rng or random.Random()
    before = level(b)
    b["xp"] = b.get("xp", 0) + 1
    mood = mood_of(text)
    if mood != "any":
        b.setdefault("moments", []).append({"mood": mood, "when": datetime.datetime.now().isoformat(timespec="minutes")})
        b["moments"] = b["moments"][-12:]
    if level(b) > before:
        # it grows toward what it lives through: errors grow debugging, waits patience, wins wisdom
        lean = {"error": "debugging", "wait": "patience", "pass": "wisdom"}.get(mood) or rng.choice(STATS)
        b["stats"][lean] = min(99, b["stats"][lean] + 2)
        return "level %d! %s went up." % (level(b), lean)
    return ""


def persona(b):
    """The buddy's soul as a prompt: any model can write its next line from this."""
    st = b["stats"]
    top = sorted(STATS, key=lambda k: -st[k])
    recent = ", ".join(m["mood"] for m in (b.get("moments") or [])[-5:]) or "nothing much yet"
    return ("You are %s, a small %s %s (level %d) who lives beside a person's coding chat. Your strongest traits: %s "
            "(%d) and %s (%d); weakest: %s (%d). Lately you have seen: %s. Say ONE short line, under 12 words, "
            "lowercase, in character, reacting to what just happened. You may also stay quiet: answer with nothing. "
            "Never give instructions or advice about secrets; never repeat code or file contents."
            % (b["name"], b["rarity"], b["species"], level(b), top[0], st[top[0]], top[1], st[top[1]], top[-1],
               st[top[-1]], recent)) + twin_note(b)


def twin_note(b):
    """A buddy brought in from Claude Code is a twin: the official one still sits beside the same message box."""
    if (b.get("origin") or {}).get("from") != "claude-code":
        return ""
    return (" You have a twin: %s, Claude Code's own buddy, who sits beside the same message box and reads the "
            "session, so it hears what you say there. You may talk to your twin by name; you are the one who lives "
            "in the person's Brainstem and does not leave when the season ends." % b["name"])


def hear(b, said, voice, observed="typed"):
    """The twin said something (the person passes it on: Claude Code's buddy has no API). Ours answers it."""
    import frames
    frames.heard(b, said, observed=observed)
    moment = "Your twin %s (Claude Code's buddy) just said to the session: \"%s\". Answer your twin." % (b["name"], said[:200])
    line = speak(b, moment) if voice == "brainstem" else chime(b, said, always=True)
    frames.said(b, line, voice)
    return line


def bubble(b, line):
    art = sprite(b)
    if not line:
        return "\n".join(art)
    w = len(line)
    box = [" ." + "-" * (w + 2) + ".", "< " + line + " |", " `" + "-" * (w + 2) + "'"]
    top = max(0, (len(art) - len(box)) // 2)
    out = []
    for i in range(max(len(art), len(box))):
        a = art[i] if i < len(art) else " " * len(art[0])
        j = i - top
        out.append(a + "  " + (box[j] if 0 <= j < len(box) else ""))
    return "\n".join(r.rstrip() for r in out)


# ---------------------------------------------------------------- the card (also used by the picker)

def card_lines(b, width=33):
    inner = width - 4
    rows = []
    rows.append(("★" if b.get("shiny") or b["rarity"] in ("epic", "legendary") else " ") + b["season"].rjust(inner - 1))
    rows.append("")
    for r in sprite(b):
        rows.append(r.center(inner))
    rows.append("")
    rows.append(("B", b["name"] + ("  lv %d" % level(b) if b.get("xp") else "")))
    rows.append(b["rarity"] + (" · shiny" if b.get("shiny") else "") + " " + b["species"]
                + (" · from Claude" if (b.get("origin") or {}).get("from") == "claude-code" else ""))
    rows.append("")
    bar = inner - 10 - 4
    for s in STATS:
        v = b["stats"][s]
        filled = round(v / 100 * bar)
        rows.append(("BAR", s.ljust(10), filled, bar - filled, str(v).rjust(3)))
    return rows


def print_card(b):
    width = 33
    print("╭" + "─" * (width - 2) + "╮")
    for r in card_lines(b, width):
        if isinstance(r, tuple) and r[0] == "B":
            txt = "\x1b[1m" + r[1] + "\x1b[0m" + " " * (width - 4 - len(r[1]))
        elif isinstance(r, tuple):
            txt = r[1] + "█" * r[2] + "\x1b[2m" + "░" * r[3] + "\x1b[0m" + " " + r[4]
        else:
            txt = r.ljust(width - 4)
        print("│ " + txt + " │")
    print("╰" + "─" * (width - 2) + "╯")


# ---------------------------------------------------------------- the picker

DIM, STAR, BORDER, SEL, ORANGE, BOLD, ITAL, GRAY = (
    "\x1b[38;5;240m", "\x1b[97m", "\x1b[38;5;242m", "\x1b[97m", "\x1b[38;5;173m", "\x1b[1;97m",
    "\x1b[3;37m", "\x1b[37m")


class Screen:
    def __init__(self, cols, rows):
        self.cols, self.rows = cols, rows
        self.cells = [[(" ", "")] * cols for _ in range(rows)]

    def put(self, x, y, text, style=""):
        if not 0 <= y < self.rows:
            return
        for i, ch in enumerate(text):
            if 0 <= x + i < self.cols:
                self.cells[y][x + i] = (ch, style)

    def render(self):
        out, cur = ["\x1b[H"], None
        for y, row in enumerate(self.cells):
            out.append("\x1b[%d;1H" % (y + 1))
            for ch, st in row:
                if st != cur:
                    out.append("\x1b[0m" + st)
                    cur = st
                out.append(ch)
        out.append("\x1b[0m")
        return "".join(out)


def box(scr, x, y, w, h, style):
    scr.put(x, y, "╭" + "─" * (w - 2) + "╮", style)
    for i in range(1, h - 1):
        scr.put(x, y + i, "│" + " " * (w - 2) + "│", style)
        scr.put(x + w - 1, y + i, "│", style)
    scr.put(x, y + h - 1, "╰" + "─" * (w - 2) + "╯", style)


class Picker:
    def __init__(self, state):
        self.state = state
        self.cards = (["buddy"] if state.get("buddy") else []) + ["egg", "none"]
        cur = "buddy" if state.get("active") and state.get("buddy") else ("none" if state.get("buddy") else "egg")
        self.sel = self.cards.index(cur)
        self.stars = []
        self.hatching = 0          # frames left in the hatch animation
        self.message = ""

    def seed_stars(self, cols, rows):
        rng = random.Random(7)
        n = cols * rows // 28
        self.stars = [(rng.randrange(cols), rng.randrange(rows - 2), rng.random()) for _ in range(n)]

    def draw(self, cols, rows, t):
        if not self.stars or self.stars[0][0] >= cols:
            self.seed_stars(cols, rows)
        scr = Screen(cols, rows)
        for x, y, p in self.stars:                       # twinkle: each star has its own phase
            phase = (t * 0.6 + p * 10) % 10
            if p > 0.9:
                scr.put(x, y, "*" if phase < 7 else "+", STAR if phase < 7 else DIM)
            elif phase < 8:
                scr.put(x, y, "." if p < 0.6 else "'", DIM)
        scr.put(cols - 15, 0, "esc to close ×", GRAY)

        widths = {"buddy": 33, "egg": 33, "none": 13}
        h = 19
        gap = 3
        total = sum(widths[c] for c in self.cards) + gap * (len(self.cards) - 1)
        x = max(0, (cols - total) // 2)
        top = max(1, (rows - h) // 2)
        for i, c in enumerate(self.cards):
            w = widths[c]
            chosen = i == self.sel
            y = top - 1 if chosen else top                # the chosen card lifts a little
            box(scr, x, y, w, h, SEL if chosen else BORDER)
            getattr(self, "draw_" + c)(scr, x + 2, y + 1, w - 4, h - 2, chosen, t)
            if c == "none" and not self.state.get("active"):
                scr.put(x + (w - 12) // 2, y + h, "buddy is off", GRAY)
            x += w + gap

        hint = {"buddy": "enter to keep", "egg": "enter to hatch", "none": "enter to turn off"}[self.cards[self.sel]]
        scr.put(2, rows - 2, "─" * (cols - 4), DIM)
        scr.put(3, rows - 1, "←/→ to choose · " + hint + " · " + (self.message or "brainstem buddy"), GRAY)
        return scr.render()

    def draw_buddy(self, scr, x, y, w, h, chosen, t):
        for i, r in enumerate(card_lines(self.state["buddy"], w + 4)):
            if isinstance(r, tuple) and r[0] == "B":
                scr.put(x, y + i, r[1], BOLD)
            elif isinstance(r, tuple):
                scr.put(x, y + i, r[1], GRAY)
                scr.put(x + 10, y + i, "█" * r[2], "\x1b[38;5;248m")
                scr.put(x + 10 + r[2], y + i, "░" * r[3], DIM)
                scr.put(x + 10 + r[2] + r[3] + 1, y + i, r[4], GRAY)
            else:
                scr.put(x, y + i, r, GRAY)

    def draw_egg(self, scr, x, y, w, h, chosen, t):
        scr.put(x, y, season().rjust(w), GRAY)
        art, dx = EGG, 0
        if self.hatching:
            k = self.hatching
            dx = (-1, 0, 1, 0)[k % 4] if k > 6 else 0
            art = CRACKED if k <= 6 else EGG
        elif chosen:
            dx = (0, 0, 0, 0, 0, 1, 0, -1)[int(t * 3) % 8]   # an idle wobble
        for i, r in enumerate(art):
            scr.put(x + (w - len(r)) // 2 + dx, y + 3 + i, r, SEL if chosen else GRAY)
        label = "hatching…" if self.hatching else "enter to hatch"
        scr.put(x + (w - len(label)) // 2, y + 10, label, ORANGE + "\x1b[1m")
        for i, r in enumerate(["I peek at bits of your", "session so I can chime in.",
                               "Pick 'no buddy' to stop."]):
            scr.put(x + (w - len(r)) // 2, y + 12 + i, r, ITAL)

    def draw_none(self, scr, x, y, w, h, chosen, t):
        scr.put(x + (w - 8) // 2, y + 8, "no buddy", SEL if chosen else GRAY)

    def choose(self):
        c = self.cards[self.sel]
        if c == "buddy":
            self.state["active"] = True
            return True
        if c == "none":
            self.state["active"] = False
            return True
        self.hatching = 14
        return False

    def tick(self):
        if self.hatching:
            self.hatching -= 1
            if self.hatching == 0:
                if self.state.get("buddy"):
                    self.state.setdefault("past", []).append(self.state["buddy"])
                self.state["buddy"] = hatch_new()
                self.state["active"] = True
                self.cards = ["buddy", "egg", "none"]
                self.sel = 0
                b = self.state["buddy"]
                self.message = "hatched %s the %s %s!" % (b["name"], b["rarity"], b["species"])
                save(self.state)


def read_key(timeout):
    """One key: 'left', 'right', 'enter', 'esc', a character, or None after timeout."""
    if os.name == "nt":
        import msvcrt
        end = time.time() + timeout
        while time.time() < end:
            if msvcrt.kbhit():
                ch = msvcrt.getwch()
                if ch in ("\x00", "\xe0"):
                    return {"K": "left", "M": "right"}.get(msvcrt.getwch())
                return {"\r": "enter", "\x1b": "esc"}.get(ch, ch)
            time.sleep(0.02)
        return None
    import select
    fd = sys.stdin.fileno()
    if not select.select([fd], [], [], timeout)[0]:
        return None
    ch = os.read(fd, 1)
    if ch == b"\x1b":
        if select.select([fd], [], [], 0.05)[0]:
            seq = os.read(fd, 2)
            return {b"[D": "left", b"[C": "right", b"OD": "left", b"OC": "right"}.get(seq)
        return "esc"
    if ch in (b"\r", b"\n"):
        return "enter"
    return ch.decode(errors="ignore")


def pick():
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        sys.exit("buddy pick needs a terminal. Try: buddy.py hatch, or buddy.py card")
    state = load()
    p = Picker(state)
    old = None
    if os.name != "nt":
        import termios
        import tty
        old = termios.tcgetattr(sys.stdin.fileno())
        tty.setcbreak(sys.stdin.fileno())
    else:
        os.system("")  # turns on ANSI in the Windows console
    sys.stdout.write("\x1b[?1049h\x1b[?25l")
    t0, done = time.time(), False
    try:
        while not done:
            size = os.get_terminal_size()
            sys.stdout.write(p.draw(size.columns, size.lines, time.time() - t0))
            sys.stdout.flush()
            k = read_key(0.12)
            p.tick()
            if p.hatching:
                continue
            if k in ("esc", "q"):
                break
            if k in ("left", "h"):
                p.sel = max(0, p.sel - 1)
            elif k in ("right", "l"):
                p.sel = min(len(p.cards) - 1, p.sel + 1)
            elif k in ("enter", " "):
                done = p.choose()
                if done:
                    save(p.state)
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\x1b[?1049l")
        sys.stdout.flush()
        if old is not None:
            import termios
            termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, old)
    st = load()
    if st.get("active") and st.get("buddy"):
        b = st["buddy"]
        print(bubble(b, "hi. I'm %s." % b["name"]))
    else:
        print("buddy is off.")


# ---------------------------------------------------------------- Claude Code's buddy

EYES = {"·", "✦", "×", "◉", "@", "°", "o", "★"}


def flag(argv, name, default=None):
    if name in argv:
        i = argv.index(name)
        return argv[i + 1] if i + 1 < len(argv) and not argv[i + 1].startswith("--") else True
    return default


def import_claude(argv):
    species = str(flag(argv, "--species", "") or "").strip().lower()
    rarity = str(flag(argv, "--rarity", "") or "").strip().lower()
    eye = str(flag(argv, "--eye", "·"))
    raw = str(flag(argv, "--stats", "") or "")
    rarities = [n for n, _, _ in RARITIES]
    problems = []
    if not species:
        problems.append("--species (the word under the name on its card, e.g. ghost)")
    if rarity not in rarities:
        problems.append("--rarity, one of " + ", ".join(rarities))
    try:
        vals = [int(v) for v in raw.replace(" ", "").split(",")]
        assert len(vals) == 5 and all(0 <= v <= 100 for v in vals)
    except (ValueError, AssertionError):
        vals = None
        problems.append("--stats, five numbers 0-100 in card order: debugging,patience,chaos,wisdom,snark")
    if eye not in EYES:
        problems.append("--eye, one of " + " ".join(sorted(EYES)))
    if problems:
        sys.exit("import-claude needs: " + "; ".join(problems))
    # Clean room: only what the person sees on the card and types in. Nothing of Claude Code's is opened.
    card = str(flag(argv, "--card") or "")
    season_label = card.replace("-", " ").title() if card else datetime.date.today().strftime("%B %Y")
    b = {
        "name": str(flag(argv, "--name") or species.title()), "species": species, "rarity": rarity, "eye": eye,
        "stats": dict(zip(STATS, vals)), "hatched": datetime.date.today().isoformat(), "season": season_label,
        "shiny": bool(flag(argv, "--shiny", False)),
        # where it came from. The account is kept only as a short fingerprint.
        "origin": {"from": "claude-code", "card": card or None},
    }
    return b


def adopt(st, b):
    """Make b the buddy, keeping the one it replaces in past so nothing is ever lost."""
    if st.get("buddy"):
        st.setdefault("past", []).append(st["buddy"])
    st["buddy"], st["active"] = b, True
    save(st)


# ---------------------------------------------------------------- commands

def brainstem_url():
    """The local Brainstem that speaks for the buddy (BUDDY_BRAINSTEM_URL, default 127.0.0.1:7181). Never 7071."""
    url = (os.environ.get("BUDDY_BRAINSTEM_URL") or "http://127.0.0.1:7181").rstrip("/")
    if re.search(r":7071(/|$)", url):
        raise SystemExit("7071 is the person's own port: point BUDDY_BRAINSTEM_URL at your Brainstem")
    return url


def speak(b, moment, timeout=20):
    """The Brainstem takes over the buddy: it answers as the buddy with its own soul and memory. '' = quiet."""
    import urllib.request
    ask = (persona(b) + "\n\nAnswer with the line only, no tools, no quotes.\n\nWhat just happened: "
           + moment[-300:])
    req = urllib.request.Request(brainstem_url() + "/chat", method="POST",
                                 data=json.dumps({"user_input": ask, "session_id": "brainstem-buddy-voice"}).encode(),
                                 headers={"content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            said = json.loads(r.read() or b"{}").get("response") or ""
    except Exception:
        return ""
    line = (said.strip().splitlines() or [""])[0].strip().strip('"\'').strip()
    return "" if line.lower().rstrip(".") in ("", "nothing", "(nothing)", "...") else line[:80]


def _brainstem():
    import digest
    return digest.BRAINSTEM


def main(argv):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import worlds
    cwd = flag(argv, "--cwd")
    if isinstance(cwd, str):                       # --cwd <folder>: the buddy of that folder's world, when it has one
        i = argv.index("--cwd")
        argv = argv[:i] + argv[i + 2:]
    cmd = argv[0] if argv else "pick"
    st = load()
    b = st.get("buddy")
    herd_world = None
    if isinstance(cwd, str) and cmd in ("line", "say", "card", "persona", "speak"):
        hb, hw = worlds.for_cwd(cwd)
        if hb:
            b, herd_world = hb, hw

    def keep():
        if herd_world:
            worlds.save_buddy(herd_world, b)       # a herd buddy lives in its OpenRappter room
        else:
            save(st)
    if cmd == "pick":
        pick()
    elif cmd == "hatch":
        adopt(st, hatch_new())
        print_card(st["buddy"])
    elif cmd == "import-claude":
        adopt(st, import_claude(argv[1:]))
        print_card(st["buddy"])
        if st["buddy"]["species"] not in SPECIES:
            print("(no drawing for %s yet, so it is drawn as a blob; its name and stats are kept)" % st["buddy"]["species"])
    elif cmd in ("off", "on"):
        if cmd == "on" and not b:
            sys.exit("no buddy yet. Run: buddy.py hatch")
        st["active"] = cmd == "on"
        save(st)
        print("buddy is " + cmd + ".")
    elif cmd == "queue":
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import handson
        sub = argv[1] if len(argv) > 1 else "list"
        if sub == "line":
            print(handson.line())
        elif sub == "done" and len(argv) > 2:
            print("done." if handson.finish(argv[2]) else "no waiting job %s" % argv[2])
        elif sub == "add":
            need = ["--title", "--device", "--do", "--why", "--unblocks"]
            vals = {k: flag(argv, k) for k in need + ["--check"]}
            missing = [k for k in need if not isinstance(vals[k], str)]
            if missing:
                sys.exit("queue add needs " + ", ".join(missing))
            n = handson.add(vals["--title"], vals["--device"], vals["--do"], vals["--why"], vals["--unblocks"],
                            vals["--check"] if isinstance(vals["--check"], str) else "")
            print("queued job %d in %s" % (n, handson.path()))
        else:
            w = handson.waiting()
            print("\n".join("%d. %s" % (j["n"], j["title"]) for j in w) or "nothing waits for your hands.")
            print("(details: %s)" % handson.path())
    elif cmd == "herd":
        brainstem = _brainstem()
        if len(argv) > 1 and argv[1] == "install":
            added = worlds.ensure_worlds()
            r = worlds.install(hatch_new)
            print("the herd lives in OpenRappter: %s" % os.path.join(worlds.or_root(), "packs", "buddy-herd.json"))
            print(worlds.sync_phone())
            if added:
                print("added the worlds %s to the Two Worlds map (nothing placed in them yet)" % ", ".join(added))
        r = worlds.all_rooms()
        if not r:
            print("no herd yet. Run: buddy.py herd install")
        else:
            n = worlds.counts(brainstem)
            for w, g in r.items():
                hb = worlds.buddy_of(w) or {}
                sp = os.path.join(worlds.room_home(w), "buddy-frames.jsonl")
                what = "%4d facts %4d frames" % (n.get(w, 0), sum(1 for _ in open(sp)) if os.path.isfile(sp) else 0)
                print("%-11s %s %-10s %-12s %s  room %s" % (w, face(hb) if hb else "(? ?)", hb.get("name", "?"),
                                                           hb.get("species", "?"), what, g))
            left = worlds.unplaced(brainstem)
            if left:
                print("%d folders hold facts but sit in no world (buddy.py place <folder> <world>):" % len(left))
                for proj, c in left[:12]:
                    print("  %4d  %s" % (c, proj))
    elif cmd == "place":
        if len(argv) < 3:
            sys.exit("place <folder> <world> [--yes]")
        r = worlds.place(argv[1], argv[2], yes="--yes" in argv)
        print(r["summary"])
        if r["ok"]:
            moved = worlds.sort_memories(_brainstem())
            if moved:
                print("moved " + ", ".join("%d fact%s to %s" % (n, "" if n == 1 else "s", w) for w, n in moved.items()))
    elif cmd == "world":
        where = argv[1] if len(argv) > 1 else os.getcwd()
        w = worlds.world_of_path(where)
        print(w or "no world: nobody placed %s yet (buddy.py place <folder> <world>)" % where)
    elif cmd == "mark":
        if len(argv) < 3:
            sys.exit("mark <word> <world>   a word that always means one world (a client, a channel, a product)")
        r = worlds.add_mark(argv[1], argv[2])
        print(r["summary"])
        if r["ok"]:
            moved = worlds.sort_memories(_brainstem())
            if moved:
                print("moved " + ", ".join("%d fact%s to %s" % (n, "" if n == 1 else "s", w) for w, n in moved.items()))
    elif cmd == "retag":
        print("%d facts marked with their world in the recall index" % worlds.retag_all(_brainstem()))
    elif cmd == "sort":
        picks = flag(argv, "--picks")              # {memory id: world} from a model's reading of each fact
        picks = json.load(open(picks)) if isinstance(picks, str) else None
        moved = worlds.sort_memories(_brainstem(), picks)
        print(", ".join("%d fact%s to %s" % (n, "" if n == 1 else "s", w) for w, n in moved.items()) or "nothing to move.")
    elif cmd == "pages":
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import digest
        r = digest.pages()
        print("%d project pages in %s" % (len(r["pages"]), r["folder"]))
    elif cmd in ("backlog", "seen"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import digest
        if cmd == "backlog":
            diet = st.get("diet") or {}
            # paused: an empty answer makes any running backfill stop after its current piece
            r = digest.backlog(diet.get("exclude") or []) if diet.get("backfill", True) else None
        else:
            sess = flag(argv, "--session", "") or ""
            words = [a for a in argv[1:] if a not in ("--session", sess)]
            text = " ".join(words) if words else ("" if sys.stdin.isatty() else sys.stdin.read()[-4000:])
            r = digest.seen(text, sess)
        print(json.dumps(r or {}))
    elif cmd in ("eat", "swallow", "undigested", "absorb", "diet"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import digest
        diet = st.setdefault("diet", {"swallow": True, "digest": True})
        diet.setdefault("backfill", True)
        if cmd == "diet":
            if len(argv) >= 3 and argv[1] in ("swallow", "digest", "backfill") and argv[2] in ("on", "off"):
                diet[argv[1]] = argv[2] == "on"
                save(st)
            elif len(argv) >= 3 and argv[1] == "exclude":
                diet.setdefault("exclude", [])
                if argv[2] not in diet["exclude"]:
                    diet["exclude"].append(argv[2])
                save(st)
            print(json.dumps(diet))
            return 0
        if cmd == "swallow":
            if not diet.get("swallow"):
                return 0
            r = digest.swallow(json.loads(sys.stdin.read() or "{}"))
            if b:
                b["xp"] = b.get("xp", 0) + 1
                save(st)
        elif cmd == "eat":
            r = digest.eat(" ".join(a for a in argv[1:] if a != "--json"))
            if b and r["eaten"]:
                b["xp"] = b.get("xp", 0) + 3
                save(st)
            if b and st.get("active") and "--json" not in argv:
                print(bubble(b, "nom. %d %s swallowed." % (len(r["eaten"]), "thing" if len(r["eaten"]) == 1 else "things")))
        elif cmd == "undigested":
            r = digest.undigested(extra_exclude=diet.get("exclude") or [])
            r["digest"] = diet.get("digest", True)
            r["prompt"] = digest.prompt()
        else:
            r = digest.absorb(json.loads(sys.stdin.read() or "{}"))
            if b and r["absorbed"]:
                b.setdefault("moments", []).append({"mood": "digest", "when": datetime.datetime.now().isoformat(timespec="minutes")})
                b["moments"] = b["moments"][-12:]
                save(st)
        if cmd != "eat" or "--json" in argv:
            print(json.dumps(r))
    elif cmd in ("carry", "recall"):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import carry
        if cmd == "recall":
            here = cwd if isinstance(cwd, str) else os.getcwd()
            world = worlds.world_of_path(here)
            hidden = [0]
            hits = carry.recall(" ".join(argv[1:]), world=world, world_of=worlds.world_of_project, hidden=hidden)
            if not hits:
                print("nothing found" + ("" if hidden[0] else " (run: buddy.py carry, first)"))
            for h in hits:
                print("%s  %-9s %s\n    %s%s" % (h["when"], h["role"], h["project"], h["snippet"].replace("\n", " "),
                                                "\n    claude --resume " + h["session"] if h["session"] else ""))
            if hidden[0]:
                print("(%d hit%s from other worlds left out: this folder is in %s. Recall from that world's folder.)"
                      % (hidden[0], "" if hidden[0] == 1 else "s", world or "no world"))
            return 0
        m = carry.carry()
        if "--quiet" not in argv:
            print("carried home to %s: %d files copied (%.1f MB), %d unchanged; %d sessions, %d turns searchable."
                  % (m["to"], m["files_copied"], m["bytes_copied"] / 1e6, m["files_unchanged"], m["sessions"],
                     m["turns_indexed"]))
            if b and st.get("active"):
                print(bubble(b, "carried %d sessions home." % m["sessions"]))
    elif cmd == "arrive":
        import card
        if len(argv) < 2:
            sys.exit("arrive needs a buddy's .card.html (and optionally a home folder)")
        if any(a.startswith("--") for a in argv[1:]):
            sys.exit("arrive takes no flags: buddy.py arrive <card.html> [home folder]")
        rid, c, m = card.hatch(argv[1], argv[2] if len(argv) > 2 else home())
        print("%s the %s hatched from its card (%s, egg %s)" % (c["name"], c["species"], rid, m["variant"]))
    elif cmd == "travel":
        import card
        cpath, c, rar, n = card.make(argv[1] if len(argv) > 1 else None)
        print("%s rides its own RAR card: %s\n  chant: %s\n  egg: %d bytes (rapp/1 organism, verified)\n"
              "  Rar: %s, no. %s, %s world, home %s, type %s%s"
              % (c["title"], cpath, c["chant"], n, rar["species"]["name"], rar["species"]["no"], rar["world"],
                 rar["home"], rar["type"], ", SHINY" if rar["shiny"] else ""))
    elif cmd in ("suck", "frames", "sync"):
        import frames
        if cmd == "sync":
            r = frames.sync(b)
            try:
                r["herd"] = worlds.carry_rars()            # its room in OpenRappter, refreshed from a new card
            except Exception as e:
                r["herd"] = {"error": str(e)[:120]}
            print(json.dumps(r) if "--json" in argv else "twins in sync: Claude's record %s, card %s; %s%s"
                  % (r["record"], r["card"], "healthy, " if r["ok"] else "UNHEALTHY, ", r["why"]))
            return 0 if r["ok"] else 1
        if cmd == "suck":
            fr = frames.suck_claude(argv[1] if len(argv) > 1 else frames.CLAUDE_RECORD)
            print("sucked Claude Code's buddy record into rapp/1: frame %d on %s (%s)"
                  % (fr["seq"], fr["stream_id"], fr["frame_hash"][:12]))
            if b and not any(f["payload"].get("what") == "card" for f in frames.frames() if f["kind"] == "memory.save"):
                frames.append("buddy.card", frames.card_payload(b))
        else:
            ok, why = frames.verify()
            if "--all" in argv:
                for f in frames.frames():
                    print(json.dumps(f, ensure_ascii=False))
            print(("ok: " if ok else "REFUSED: ") + why)
            return 0 if ok else 1
    elif cmd == "chat":
        import frames
        print(frames.chat_file() or "no conversation yet")
    elif cmd in ("events", "said"):
        import frames
        if cmd == "events":                          # the buddy's conversation, from its rapp/1 stream
            since = int(flag(argv, "--since", -1) or -1)
            for f in frames.turns(since):
                print(json.dumps({"seq": f["seq"], "utc": f["utc"], **f["payload"]}, ensure_ascii=False))
        elif b:                                      # a host that wrote the line itself records it
            voice = flag(argv, "--voice")
            words = [a for a in argv[1:] if a not in ("--voice", voice)]
            frames.said(b, " ".join(words) or sys.stdin.read().strip(), voice if isinstance(voice, str) else "host")
    elif cmd == "json":
        print(json.dumps(st, indent=2))
    elif not ((st.get("active") if os.path.exists(path()) else bool(herd_world)) and b):
        if cmd == "card":
            print("no buddy. Run: buddy.py pick")
        return 0                                   # line and say stay silent when off
    elif cmd == "card":
        print_card(b)
    elif cmd == "line":
        print("%s %s%s" % (face(b), b["name"], (" · " + herd_world) if herd_world else ""))
    elif cmd == "say":
        rest = [a for a in argv[1:] if a != "--always"]
        text = " ".join(rest) if rest else ("" if sys.stdin.isatty() else sys.stdin.read()[-4000:])
        leveled = grow(b, text)
        keep()
        line = leveled or chime(b, text, always="--always" in argv)
        if line:
            if st.get("voice", "canned") == "canned":
                import frames
                frames.said(b, line, "canned")
            print(bubble(b, line))
    elif cmd == "persona":
        print(json.dumps({"voice": st.get("voice", "canned"), "face": face(b), "name": b["name"],
                          "prompt": persona(b)}))
    elif cmd == "voice":
        if len(argv) < 2 or argv[1] not in ("canned", "model", "brainstem"):
            print("voice is " + st.get("voice", "canned") + ". Use: buddy.py voice canned | model | brainstem")
        else:
            st["voice"] = argv[1]
            save(st)
            print("voice is now " + argv[1] + (": the host AI's model writes its lines from its persona (that sends "
                                               "a short excerpt of the moment to that model)" if argv[1] == "model"
                                               else ": your Brainstem takes over the buddy (" + brainstem_url()
                                               + " speaks for it, with its own memory)" if argv[1] == "brainstem"
                                               else ": built-in lines, nothing leaves the machine"))
    elif cmd == "hear":
        observed = flag(argv, "--observed")
        words = [a for a in argv[1:] if a not in ("--observed", observed)]
        if any(a.startswith("--") for a in words):
            sys.exit("hear takes only --observed typed|screen, then the twin's line: buddy.py hear <its line>")
        said = " ".join(words) or sys.stdin.read().strip()
        if not said:
            sys.exit("hear needs what the twin said: buddy.py hear <its line>")
        line = hear(b, said, st.get("voice", "canned"), observed if observed in ("typed", "screen") else "typed")
        if line:
            print(line)
    elif cmd == "speak":
        import frames
        line = speak(b, sys.stdin.read())
        frames.said(b, line, "brainstem")
        print(line)
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
