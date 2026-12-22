#!/usr/bin/env python3
"""ear.py: our buddy hears its twin, Claude Code's buddy, by reading the screen. Claude Code keeps the twin's lines
nowhere but on screen (no file, no hook, no API), so the screen is the honest source.

How: every few seconds a screenshot (macOS screencapture), read by macOS Vision (ocr, built from ocr.swift; on this
Mac only). It finds Claude Code's prompt line and watches the right side of the terminal around it, where the
twin's bubble sits beside the message box. Claude's own replies start at the left margin and are not taken; neither
are your typing, Claude Code's status lines, or our own buddy's row. A line counts once it reads the same on two
captures in a row and is new. Each heard line goes to `buddy.py hear --observed screen`, so our twin answers and both
land in its rapp/1 stream (and its chat file).

Petting: when the person clicks Claude Code's buddy, a pair of marks flashes above its head for about a second.
The ear finds the buddy's name label under its sprite, then every 0.4 s looks at the band above its head (pixels
only, no text reading). A flash (dark, then bright, then dark again within 2.5 s) is a pet: it goes into the
conversation as the twin's turn, and our buddy answers. Lingering text in that band never flashes, so it never counts.

Screenshots are held only in a temporary file, overwritten each time and removed on exit; only the twin's words are
kept. It runs while a Claude Code process runs, one copy at a time (pidfile), and stops by itself after that.

  python3 ear.py            listen (the mod starts it at session start)
  python3 ear.py --once     one look: print what it would hear, hear nothing
  python3 ear.py --stop     stop the running ear
"""
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
STACK = os.path.dirname(HERE)
EVERY = float(os.environ.get("BUDDY_EAR_EVERY") or 3)
# Claude Code's own words in the same corner (status, tips, notices), never the twin's.
NOISE = re.compile(r"(auto mode|shift\+tab|esc to|to interrupt|tokens\)|Tip:|ctrl\W?\w|accept edits|plan mode|"
                   r"bypass permissions|\? for shortcuts|Baked for|Twisting|Thinking|Running|Ran \d|"
                   r"clipboard|copied \d|\bhooks?\b|to see|to expand|to view|to copy|press |new version|"
                   r"update(d| available)|context left|auto-compact|\bmcp\b|reconnect|interrupted)", re.I)


def home():
    sys.path.insert(0, STACK)
    import buddy
    return buddy.home()


def pidfile():
    return os.path.join(home(), "ear.pid")


def ocr_bin():
    """The Vision reader, built once from ocr.swift into the buddy's home."""
    out = os.path.join(home(), "bin", "ocr")
    src = os.path.join(HERE, "ocr.swift")
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        subprocess.run(["swiftc", "-O", src, "-o", out], check=True, capture_output=True)
    return out


def claude_running():
    r = subprocess.run(["pgrep", "-f", "(^|/)claude( |$)"], capture_output=True, text=True)
    return bool(r.stdout.strip())


_DISPLAYS = []


def displays():
    """How many screens this Mac shows (counted once)."""
    if not _DISPLAYS:
        r = subprocess.run(["system_profiler", "SPDisplaysDataType"], capture_output=True, text=True, timeout=30)
        _DISPLAYS.append(max(1, r.stdout.count("Resolution:")))
    return _DISPLAYS[0]


def read_screens(shot):
    """Every screen, read: one capture per display (shot, shot.2.png, ...). -> [rows of display 1, rows of 2, ...].
    The first file stays at shot (locate reads it); the others are removed once read."""
    paths = [shot] + ["%s.%d.png" % (shot, i) for i in range(2, displays() + 1)]
    if subprocess.run(["screencapture", "-x", "-t", "png"] + paths, capture_output=True).returncode != 0:
        return []
    out = []
    for p in paths:
        if os.path.exists(p):
            out.append([json.loads(line) for line in subprocess.run([ocr_bin(), p], capture_output=True,
                                                                    text=True).stdout.splitlines() if line.strip()])
            if p != shot:
                os.remove(p)
    return out


def names():
    """The twin's name and species, as its label under the sprite reads (e.g. "ghost")."""
    sys.path.insert(0, STACK)
    import buddy
    b = buddy.load().get("buddy") or {}
    return {str(b.get(k) or "").lower() for k in ("name", "species")} - {""}


def twin_here(rows, who):
    """Pure: does this screen show the twin itself (its name label low on the right, beside the live prompt)?
    Other chat boxes (Copilot's, a browser's) also show a prompt, but never the twin."""
    prompts = [r for r in rows if re.match(r"^[›>❯]\s", r["text"])]
    if not prompts or not who:
        return False
    p = max(prompts, key=lambda r: r["y"])
    lh = max(p["h"], 1)
    return any(r["text"].strip().lower() in who and r["x"] > p["x"] and abs(r["y"] - p["y"]) < 8 * lh for r in rows)


def look(shot, screens=None, who=None):
    """The twin's candidate lines (top to bottom) from the first screen where the twin itself is, or []."""
    who = who if who is not None else names()
    for rows in (screens if screens is not None else read_screens(shot)):
        if twin_here(rows, who):
            return pick(rows)
    return []


# What Claude Code shows when something fails. The herd counts each one as it appears, on every screen.
INCIDENTS = {
    "a stop hook failed": re.compile(r"stop hook (problem|blocking error|error|feedback)", re.I),
    "an action was denied": re.compile(r"(permission for this action was denied|was denied by)", re.I),
    "a command failed": re.compile(r"(exit code [1-9]|command failed)", re.I),
    "a Python error": re.compile(r"traceback \(most recent call last\)", re.I),
}


class IncidentWatch:
    """Counts failures across screens. A failure is counted when more of it shows on a screen than on the last
    look (so text that only scrolls is not counted again). When one kind reaches 3, 6, 9... within WINDOW seconds,
    step() returns it for the herd to say aloud."""
    WINDOW, EVERY_N = 1800, 3

    def __init__(self):
        self.seen, self.events, self.told = {}, [], {}

    def step(self, screens, now):
        alerts = []
        for d, rows in enumerate(screens):
            for kind, rx in INCIDENTS.items():
                n = sum(1 for r in rows if rx.search(r["text"]))
                new = n - self.seen.get((d, kind), n)               # the first look at a screen is only a baseline
                self.seen[(d, kind)] = n
                self.events += [(now, kind, d)] * max(0, new)
        self.events = [e for e in self.events if now - e[0] <= self.WINDOW]
        for kind in INCIDENTS:
            hits = [e for e in self.events if e[1] == kind]
            if len(hits) >= self.EVERY_N and len(hits) // self.EVERY_N > self.told.get(kind, 0):
                self.told[kind] = len(hits) // self.EVERY_N
                mins = max(1, int((now - min(e[0] for e in hits)) / 60 + 0.5))
                alerts.append({"kind": kind, "times": len(hits), "screens": len({e[2] for e in hits}), "minutes": mins})
            elif not hits:
                self.told[kind] = 0
        return alerts


def herd_says(a):
    """The claude-code world's buddy says it aloud: Claude Code's failures are its world."""
    moment = ("Seen on the person's screens: %s %d times in the last %d minutes, on %d screen%s. "
              "Say so in one short line, and suggest a look." % (a["kind"], a["times"], a["minutes"], a["screens"],
                                                                  "" if a["screens"] == 1 else "s"))
    log("incident: %s x%d in %d min on %d screen(s)" % (a["kind"], a["times"], a["minutes"], a["screens"]))
    chime()
    r = subprocess.run([sys.executable, os.path.join(STACK, "buddy.py"), "speak"], input=moment,
                       capture_output=True, text=True, timeout=60)
    line = ((r.stdout or "").strip().splitlines() or [""])[-1]
    log("the herd said: %s" % line[:100])
    voice(line)


def pick(rows):
    """Pure: the screen's text (with positions) -> the twin's candidate lines, top to bottom."""
    prompts = [r for r in rows if re.match(r"^[›>❯]\s", r["text"])]
    if not prompts:
        return []
    p = max(prompts, key=lambda r: r["y"])                     # the live prompt is the lowest one
    lh = max(p["h"], 1)
    right = max(r["x"] + r["w"] for r in rows if abs(r["y"] - p["y"]) < 40 * lh)
    left = p["x"] + 0.55 * (right - p["x"])
    top, bottom = p["y"] - 8 * lh, p["y"] + 4 * lh
    out = []
    for r in sorted(rows, key=lambda r: (r["y"], r["x"])):
        t = r["text"].strip()
        if not (top <= r["y"] <= bottom and r["x"] >= left) or len(t) < 2:
            continue
        if NOISE.search(t) or abs(r["y"] - p["y"]) < lh / 2 or re.fullmatch(r"[\W_]+|ghost|\w{1,3}", t, re.I):
            continue                                            # status, the prompt row, sprite strokes, its label
        out.append(t)
    return out


_SCALE = []


def scale():
    """Screen pixels per point (2 on a Retina display): screencapture -R takes points. Measured once."""
    if _SCALE:
        return _SCALE[0]
    fd, p = tempfile.mkstemp(suffix=".png")
    os.close(fd)
    try:
        subprocess.run(["screencapture", "-x", "-R", "0,0,100,100", p], capture_output=True)
        from PIL import Image
        _SCALE.append(Image.open(p).width / 100.0)
        return _SCALE[0]
    finally:
        os.remove(p)


def locate(shot, names):
    """Where the twin sits: its name label under the sprite, near the live prompt's right end. -> label rect in screen
    points {x, y, w, h}, or None. Reads a crop of the last full screenshot (small text reads well only cropped)."""
    from PIL import Image
    rows = [json.loads(line) for line in subprocess.run([ocr_bin(), shot], capture_output=True, text=True).stdout.splitlines()
            if line.strip()]
    prompts = [r for r in rows if re.match(r"^[›>❯]\s", r["text"])]
    if not prompts:
        return None
    p = max(prompts, key=lambda r: r["y"])
    im = Image.open(shot)
    x0, y0 = int(im.width * 0.6), max(0, p["y"] - 12 * p["h"])
    crop = im.crop((x0, y0, im.width, min(im.height, p["y"] + 6 * p["h"])))
    fd, cp = tempfile.mkstemp(suffix=".png")
    os.close(fd)
    try:
        crop.save(cp)
        hits = [json.loads(line) for line in subprocess.run([ocr_bin(), cp], capture_output=True, text=True).stdout.splitlines()
                if line.strip()]
    finally:
        os.remove(cp)
    lab = [r for r in hits if r["text"].strip().lower() in names]
    if not lab:
        return None
    r = max(lab, key=lambda r: r["y"])
    k = scale()
    return {"x": (x0 + r["x"]) / k, "y": (y0 + r["y"]) / k, "w": r["w"] / k, "h": r["h"] / k}


def above_head(label, shot):
    """Bright pixels in the band just above the twin's head: 0 when idle, a small cluster while a pet flashes."""
    from PIL import Image
    x0, x1 = label["x"] - 1.5 * label["w"], label["x"] + 2.5 * label["w"]
    y0, y1 = label["y"] - 5.6 * label["h"], label["y"] - 4.0 * label["h"]
    rect = "%d,%d,%d,%d" % (x0, y0, max(1, x1 - x0), max(1, y1 - y0))
    if subprocess.run(["screencapture", "-x", "-R", rect, shot], capture_output=True).returncode != 0:
        return 0
    im = Image.open(shot).convert("L")
    return sum(1 for v in im.getdata() if v > 120)


class PetWatch:
    """A pet is a flash: dark, then bright, then dark again within 2.5 s. Brightness that lasts longer (text that
    scrolled into the band) is never a pet. Clicks within 3 s of a pet are the same pet."""

    def __init__(self):
        self.state, self.since, self.last_pet = "dark", 0.0, -1e9

    def step(self, bright, now):
        lit = 0 < bright < 2000
        if self.state == "dark":
            if lit:
                self.state, self.since = "lit", now
            return False
        if self.state == "lit":
            if not lit:
                self.state = "dark"
                if now - self.since <= 2.5 and now - self.last_pet > 3:
                    self.last_pet = now
                    return True
            elif now - self.since > 2.5:
                self.state = "stuck"
            return False
        if not lit:                                             # stuck: wait for the band to go dark again
            self.state = "dark"
        return False


def utterance(lines):
    return re.sub(r"\s+", " ", " ".join(lines)).strip(" |()<>`'\"-")


SOUND = "/System/Library/Sounds/Hero.aiff"


def log(msg):
    """ear.log next to buddy.json: what it heard, what ours answered, and how the sound went (the last 200 lines)."""
    p = os.path.join(home(), "ear.log")
    try:
        lines = open(p).read().splitlines()[-199:] if os.path.exists(p) else []
        lines.append(time.strftime("%H:%M:%S ") + msg)
        with open(p, "w") as f:
            f.write("\n".join(lines) + "\n")
    except OSError:
        pass


def sounding():
    return os.environ.get("BUDDY_EAR_SOUND", "1") != "0"


def chime():
    """A chime the moment the ear hears something (BUDDY_EAR_SOUND=0 silences it)."""
    if sounding():
        r = subprocess.run(["/usr/bin/afplay", "-v", "1", SOUND], capture_output=True, text=True, timeout=10)
        log("chime: exit %d %s" % (r.returncode, (r.stderr or "").strip()[:120]))


def voice(line):
    """Our buddy's answer, read aloud, so the twins' conversation can be heard as well as read."""
    if sounding() and line:
        r = subprocess.run(["/usr/bin/say", "-r", "200", line], capture_output=True, text=True, timeout=30)
        log("said aloud: exit %d %s" % (r.returncode, (r.stderr or "").strip()[:120]))


def hear(text, what="line"):
    """Hand the twin's line (or its petting) to buddy.py hear, which writes both turns; then speak our answer."""
    log("heard %s: %s" % (what, text[:80]))
    chime()
    r = subprocess.run([sys.executable, os.path.join(STACK, "buddy.py"), "hear", "--observed", "screen", text],
                       capture_output=True, text=True, timeout=60)
    answer = ((r.stdout or "").strip().splitlines() or [""])[-1]
    log("ours answered: %s" % answer[:80])
    voice(answer)


def heard_before(text):
    sys.path.insert(0, STACK)
    import frames
    return any(f["payload"].get("role") == "user" and f["payload"].get("content") == text for f in frames.turns())


def listen():
    try:
        with open(pidfile()) as f:
            os.kill(int(f.read().strip()), 0)
        return 0                                                # one ear is enough
    except (OSError, ValueError):
        pass
    with open(pidfile(), "w") as f:
        f.write(str(os.getpid()))
    fd, shot = tempfile.mkstemp(suffix=".png")
    os.close(fd)
    fd, corner = tempfile.mkstemp(suffix=".png")
    os.close(fd)

    def done(*_):
        for p in (shot, corner, pidfile()):
            try:
                os.remove(p)
            except OSError:
                pass
        sys.exit(0)

    signal.signal(signal.SIGTERM, done)
    sys.path.insert(0, STACK)
    import buddy
    b = buddy.load().get("buddy") or {}
    who = names()
    last, idle, label, pets, next_look, trouble = "", 0, None, PetWatch(), 0.0, IncidentWatch()
    try:
        while True:
            if not claude_running():
                idle += 1
                if idle > 20:
                    done()
                time.sleep(EVERY * 5)
                continue
            idle = 0
            now = time.time()
            if now >= next_look:                                # every EVERY s: read the screen, find the twin again
                screens = read_screens(shot)
                for a in trouble.step(screens, now):
                    herd_says(a)
                said = utterance(look(shot, screens, who))
                if said and said == last and not heard_before(said):
                    hear(said)
                last = said
                try:
                    label = locate(shot, who) or label
                except Exception:
                    pass
                next_look = now + EVERY
            if label and pets.step(above_head(label, corner), now):
                hear("*wiggles, %s marks above its head* (you pet me)" % "~ ~", "pet")
            time.sleep(0.4)
    finally:
        done()


def main(argv):
    if "--stop" in argv:
        try:
            with open(pidfile()) as f:
                os.kill(int(f.read().strip()), signal.SIGTERM)
            print("the ear is stopped")
        except (OSError, ValueError):
            print("no ear is running")
        return 0
    if "--once" in argv:
        fd, shot = tempfile.mkstemp(suffix=".png")
        os.close(fd)
        try:
            lines = look(shot)
        finally:
            os.remove(shot)
        print(json.dumps({"lines": lines, "would_hear": utterance(lines)}, ensure_ascii=False))
        return 0
    return listen()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
