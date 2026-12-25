"""Deck Builder: helps somebody build a deck of cards for whatever they want to get better, one question at a time.

It asks what is wrong, where, what would change, and how anybody would know. It asks what really went wrong before, and
who or what helps. Then it writes the deck: a Ghost Deck (stacks/ghost-deck in RAR), which any AI can work through one
proven card at a time. It also hands out the next card and closes one when there is proof.

One file, standard library only, no internet, no keys. Everything stays in the folder of whoever holds this agent, so every
raptr or Brainstem has its own decks. Take the file away and nothing else changes.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/deck_builder_agent",
    "version": "1.0.0",
    "display_name": "Deck Builder",
    "description": "Builds a deck of cards for your own purpose, one question at a time: what is wrong, where, the one change, and how anybody would know. Then it hands out the next card and closes it with proof.",
    "author": "Wildhaven Homes LLC (Airaptr)",
    "license": "MIT",
    "tags": ["deck", "cards", "planning", "ghost-deck", "raptr"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"do": "start", "words": "my garden"}},
}

import json, os, re, unicodedata
from datetime import date
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        class BasicAgent:
            def __init__(self, name=None, metadata=None): self.name, self.metadata = name, metadata

MIN, MOST, MOST_OOPS = 3, 20, 6
# the starter cards of standard play that a person's own ones take over, best first (stacks/ghost-deck/PLAY.md)
SLOTS = ["s-look", "s-parallel", "s-learn", "s-threads", "s-gate", "m-one-slice", "s-judge", "s-swarm", "m-same-questions", "m-red", "m-show", "m-used"]
VAGUE = re.compile(r"^((i guess|i think|maybe|probably|hopefully|um|well)[, ]+)*(it |this |that |it'?s |they |(the|my|our) \w+ (\w+ )?)?(just )?((works?|is|are|looks?|feels?|gets?|runs?|tastes?|will be) ?)?((much|a lot|really|very|all) )?(better|good|right|well|nicer|fine|fixed|improved?|great|ok|no (bugs|problems))?( now| again)?([, ]+(i guess|i think|maybe|probably|hopefully))*[.!]?$", re.I)
DONE = re.compile(r"^((ok|okay|no|nope|yes|yeah|well|um)[, ]+)*((i'?m|i am|we'?re|it'?s) )?(all )?(done|finished?|no more|nothing( else| more)?|none|skip|no|nope|that'?s (all|it|everything|enough))( for now| i have| i'?ve got)?([, ]+(i'?m )?(all )?(done|finished|thanks|thank you|for now))*[.!]*$", re.I)
UNSURE = re.compile(r"^((um|well|er|hm+|no|honestly)[, ]+)*((i'?m )?not (really )?sure|(i )?(don'?t|do not) (really )?know|dunno|no idea)\b", re.I)
# who must say yes: nobody has to; somebody has to; it is theirs to start
FREE, ASKS, SELF = (re.compile(x, re.I) for x in (r"\b(nobody|no one|no-one|none)\b.*\b(yes|ask|say)\b", r"\b(ask(ing)?|check with|permission|allowed)\b|\b(some(body|one)|they|he|she|must|has to|have to|needs? to)\b.*\b(say|says|agree|yes|ok)\b", r"\b(i can|i could|i'?ll|now|myself|me|my own|just (do|get|start)|go ahead|start)\b"))
NOT_YET = re.compile(r"^no([,.!]|$)|\b(didn'?t|did not|doesn'?t|does not|isn'?t|is not|hasn'?t|has not|not) (really )?(work|fixed|done|help|better|yet|finished|change)|\bstill (have|has|had|got|gets?|wrong|broken|there|not|no|bad|miss|the same|fail)|\b(worse|failed)\b|\bno (change|difference|better)\b", re.I)
WHEN = re.compile(r"[0-9]|yesterday|today|tonight|last|week|month|year|monday|tuesday|wednesday|thursday|friday|saturday|sunday|spring|summer|autumn|fall|winter|january|february|march|april|may|june|july|august|september|october|november|december|christmas|when|once|ago", re.I)
# picture, name, the question, answers to start from, the shortest answer, why it is asked
NAMELESS = re.compile(r"^(to |i want to )*((get|be|do|make|become|improve)( \w+){0,2} better( at)?( \w+)?|improve|something|anything|(a |my )?(deck|improvement))[.!]?$", re.I)
NEW = re.compile(r"\b(build|make|start|new|help)\b.*\b(deck|cards?)\b|^((a|my|the|new) )*(deck|cards?)[.!]?$", re.I)
ABOUT = re.compile(r"\b(my|the|this|next) (\w+ )?(deck|decks|card|cards)\b", re.I)
Q = {
    "title": ("🎯", "What Is It For?", "What do you want to get better? Give it a short name.", ["Our school newsletter", "The booking page", "My morning routine"], 3, "One thing. A deck about everything is about nothing."),
    "about": ("💬", "In One Line", "What is it, and who is it for?", ["Parents read it on Fridays", "Guests book a table with it", "We grow food for four people"], 12, ""),
    "wrong": ("👀", "What Did You See?", "Name one thing that is wrong. Say what you saw, not what you think causes it.", ["The date is at the bottom and people miss it", "It says “error 12” when the table is taken", "Somebody always looks for a shoe"], 15, "Go and look now if you can. A card from memory is often about something already fixed."),
    "place": ("📍", "Where Is It?", "Where exactly? Somewhere another person could find.", ["Page 1, the last line", "The bed by the fence", "src/booking.py:41"], 3, "A fix without a place is a guess."),
    "fix": ("🔧", "What Would You Change?", "What is the one change?", ["Put the date under the title", "Say “that table is taken” and offer the next one", "Shoes go in one box, the night before"], 10, "One change. A second idea is a second card."),
    "test": ("🔴", "How Would Anybody Know?", "How would somebody else see that it worked? It must be able to fail.", ["Three people find the date in five seconds", "Book a taken table: the next free one is offered", "Five mornings in a row, nobody looks for a shoe"], 12, "“It works better” can't fail, so it proves nothing."),
    "harm": ("⚖️", "What If You Leave It?", "How bad is it to leave this one? Say 3, 2 or 1.", ["3: it costs data, money or trust", "2: it gets in the way", "1: it is only untidy"], 1, ""),
    "who": ("🤝", "Who Must Say Yes?", "Can you start on it now, or does somebody have to say yes first?", ["I can start now", "Somebody has to say yes"], 3, "Money, publishing, deleting and other people's things always need a yes."),
    "oops": ("💥", "What Went Wrong Before?", "Name one thing that really went wrong once. What happened, and when?", ["On 3 May the newsletter went out with last month's date", "Last summer two families got the same table"], 15, "Ghost plays this card. It must be true. If you know of nothing, ask somebody who was there."),
    "keep": ("🔒", "What Must Stay?", "What must nobody touch, even to improve it? Or say: nothing.", ["The drawing on the front page", "Nothing"], 3, ""),
    "help": ("🧰", "Who Or What Helps You?", "Name one tool, person or habit that really helps with this, and what it does. Or say: done.", ["Spell check: finds the small mistakes", "Rosa: reads it like a stranger", "Done"], 3, "Each one becomes a card in your hand."),
}


def _slug(t, used):
    s = "-".join(re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", t.lower())).strip("-").split("-")[:4]) or "card"
    n, i = s, 2
    while n in used: n = "%s-%d" % (s, i); i += 1
    used.add(n); return n


def _short(t, n):
    t = re.sub(r"[.!]+$", "", t.strip())
    if len(t) <= n: return t
    t = re.sub(r"\s+\S*$", "", t[:n])
    return re.sub(r"\s+(a|an|the|and|or|of|to|in|on|at|is|with|for|by|from|says?|when)$", "", t, flags=re.I) + "…"


def _score(a):
    """3, 2 or 1 out of "ok, 3 then" or "it's a three"; 0 when it is none of them, or more than one."""
    got = {{"one": "1", "two": "2", "three": "3"}.get(x.lower(), x) for x in re.findall(r"\b(?:[0-9]+|one|two|three)\b", a.split(":")[0], re.I)}
    return int(got.pop()) if len(got) == 1 and got <= {"1", "2", "3"} else 0


def _who(a): return "now" if FREE.search(a) else "ask" if ASKS.search(a) else "now" if SELF.search(a) else ""


def _no(step, a, cards, oops):
    """Why this answer does not count yet, or nothing."""
    if step == "harm": return "" if _score(a) else "say 3, 2 or 1."
    if step == "who": return "" if _who(a) else "can you start now, or must somebody say yes?"
    if UNSURE.match(a): return "that's fine. Go and look, or ask somebody, and tell me then."
    if step == "title" and NAMELESS.match(a): return "what is it that should get better?"
    if step == "title" and len(a) > 60: return "that is more than a name. A few words will do."
    if DONE.match(a):
        if step in ("keep", "help") or step == "oops" and oops or step == "wrong" and cards >= MIN: return ""
        if step == "wrong": return "a deck needs at least %d things. You have %d." % (MIN, cards)
        if step == "oops": return "Ghost needs one true card. What went wrong once?"
    if step in ("wrong", "fix", "test", "oops", "help") and a in Q[step][3]: return "that one is my example. What is yours?"
    if len(a) < Q[step][4]: return "say a little more."
    if step in ("wrong", "fix", "test") and VAGUE.match(a): return "that can't fail. What would a person do, and what would they see?" if step == "test" else "that is a wish. What exactly?"
    if step == "oops" and not WHEN.search(a): return "when was that? A day, a month or a season will do."
    return ""


def _next(s):
    if not s["title"]: return "title"
    if not s["about"]: return "about"
    if s["open"] is not None: return next(q for q in ("wrong", "place", "fix", "test", "harm", "who") if q not in s["open"])
    if not s["enough"]: return "wrong"
    if not s["sure"]: return "oops"
    if s["keep"] is None: return "keep"
    return None if s["ready"] else "help"


def _take(s, q, a):
    end = bool(DONE.match(a))
    if q in ("title", "about"): s[q] = a
    elif q == "wrong" and end: s["enough"] = True
    elif q == "oops":
        if end: s["sure"] = True
        else: s["oops"].append(a); s["sure"] = len(s["oops"]) >= MOST_OOPS
    elif q == "keep": s["keep"] = "" if end else a
    elif q == "help":
        if end: s["ready"] = True
        else: s["help"].append(a); s["ready"] = len(s["help"]) >= len(SLOTS)
    else:
        if q == "wrong": s["open"] = {}
        s["open"][q] = _score(a) if q == "harm" else _who(a) if q == "who" else a
        if q == "who":
            s["cards"].append(s["open"]); s["open"] = None; s["enough"] = len(s["cards"]) >= MOST


def _deck(s):
    used = {"now", "ask", "all", "final", "build"}; fx = ["ask", "nap", "drop", "grow", "focus", "tired"]; hand = []
    for i, h in enumerate(s["help"]):
        m = re.match(r"([^:–—]{2,40})\s*[:–—]\s*(.+)$", h); name = _short(m[1] if m else h, 34)
        hand.append({"in": SLOTS[i], "id": _slug("my-" + name, used), "name": name, "what": m[2] if m else h, "mark": "🧰"})
    return {"deck": "ghost-deck/1", "title": s["title"], "by": "", "about": s["about"],
            "groups": [{"id": "now", "name": "Can start now", "line": "Nothing to ask first."}, {"id": "ask", "name": "Needs a yes", "line": "Ask before touching it."}],
            "left_out": [s["keep"]] if s["keep"] else [], "parts": [{"id": "all", "name": "The Whole Thing", "size": 4, "what": s["about"]}], "hand": hand,
            "improve": [{"id": _slug(c["wrong"], used), "name": _short(c["fix"], 40), "part": "all", "who": c["who"], "size": 2, "harm": c["harm"], "wrong": c["wrong"],
                         "better": "What was seen is gone.", "fix": c["fix"], "test": c["test"], "place": c["place"]} for c in s["cards"]],
            "mistakes": [{"id": _slug("was-" + o, used), "name": _short(o, 40), "mark": "💥", "size": 3 + i % 4, "effect": fx[i % len(fx)], "what": "It went wrong once, so it can again.", "seen": o} for i, o in enumerate(s["oops"])]}


def run(answers):
    """Every answer played again from the start: {had, no, ask, deck, open}. Going back is only leaving the last one out."""
    s = {"title": "", "about": "", "cards": [], "oops": [], "help": [], "open": None, "enough": False, "sure": False, "keep": None, "ready": False}; out = {"had": []}; q = "title"
    for a in answers:
        if not q: break
        a = re.sub(r"\s+", " ", str(a)).strip()[:600]; why = _no(q, a, len(s["cards"]), len(s["oops"]))
        if why: out["no"] = why; break
        out["had"].append(a); _take(s, q, a); out["last"] = q; q = _next(s)
    out["s"] = s
    if not q: out["deck"] = _deck(s); return out
    mark, name, say, like, _, why = Q[q]; n = len({"wrong": s["cards"], "oops": s["oops"], "help": s["help"]}.get(q, [])); like = list(like)
    if q == "wrong" and n >= MIN or q == "oops" and n: like.insert(0, "Done")
    if n: say = {"wrong": "What else is wrong?" + ("" if n < MIN else " Or say: done."), "oops": "What else really went wrong, and when? Or say: done.", "help": "Who or what else helps? Or say: done."}[q]
    at = "thing %d%s" % (len(s["cards"]) + 1, " of at least %d" % MIN if len(s["cards"]) < MIN else "") if s["open"] is not None or q == "wrong" else {"oops": "Ghost's side", "help": "your hand"}.get(q, "the start")
    of = s["open"]["wrong"] if s["open"] and q != "wrong" else ""
    out["ask"] = {"of": of, "id": q, "mark": mark, "name": name, "ask": say, "like": like, "why": why, "at": at}
    return out


def question(r):
    q = r["ask"]; return "%s %s (%s)\n%s%s\n%s%s" % (q["mark"], q["name"], q["at"], "About: %s\n" % q["of"] if q["of"] else "", q["ask"], "".join("· %s\n" % e for e in q["like"]), q["why"])


def _find(cards, words):
    """The one card these words mean: the most words in common, and nothing when two are as close."""
    w = {x for x in re.findall(r"\w{3,}", words.lower())} - {"the", "and", "card", "one", "for", "with"}
    far = sorted(((len(w & set(re.findall(r"\w{3,}", (c["name"] + " " + c["wrong"] + " " + c["place"]).lower()))), i) for i, c in enumerate(cards)), key=lambda x: (-x[0], x[1]))
    return cards[far[0][1]] if far and far[0][0] and (len(far) == 1 or far[0][0] > far[1][0]) else None


def _home():
    """The holder's own place: a raptr's own documents on a phone, a Brainstem's own data on a computer."""
    if os.environ.get("RAPPLEOS_DOCS"): p = Path(os.environ["RAPPLEOS_DOCS"]) / "decks"
    else:
        try: import local_storage; p = Path(local_storage._DATA_DIR) / "decks"
        except Exception: p = Path.home() / ".ghost-decks"
    p.mkdir(parents=True, exist_ok=True); return p


def _put(p, x):
    t = p.with_suffix(".part"); t.write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, p)


class DeckBuilderAgent(BasicAgent):
    def __init__(self):
        self.name = "DeckBuilder"
        self.metadata = {"name": self.name,
            "description": "Builds a deck of cards with the person for anything they want to get better: a project, a garden, a team, a habit. Use it when they say build a deck, help me get something better, or what is my next card. While a deck is being built, use it again for every answer they give: put their answer in `words` exactly as they said it. It gives back the next question; say that question to them and never make one up or answer for them. Not for small talk or other questions.",
            "parameters": {"type": "object", "properties": {
                "words": {"type": "string", "description": "What the person just said, copied exactly, such as 'The date is at the bottom and people miss it'. If they answered two questions in one message, call once for each, in order, with the part that answers it. To begin a new deck, only its short name, such as 'My garden'."},
                "do": {"type": "string", "enum": ["answer", "start", "back", "show", "next", "done", "reopen", "decks"], "description": "Leave it out while a deck is being built: every message is an answer, also 'done' and 'that's all'. start: begin a new deck. back: they want their last answer taken back. show: what the deck has so far. Only when the deck is built: next: they ask for a card to work on. done: they finished a card, and words say what they saw. reopen: the card just closed was the wrong one, or isn't fixed after all. decks: they ask which decks they have."},
                "card": {"type": "string", "description": "Only when they name one card of a finished deck: a few words from it, such as 'lettuce'."}}, "required": ["words"]}}
        super().__init__(self.name, self.metadata)

    def _ask(self, r, first=""):
        """The question as the AI must hand it on, said once: a small model makes one up when it isn't told the words, and says it over and over when it reads them twice."""
        q = r["ask"]; return "%s%s %s (%s)\nNow say this to the person, and nothing else: \"%s%s\"\nExamples to offer: %s" % (first, q["mark"], q["name"], q["at"], "About “%s”: " % q["of"].rstrip(".!?") if q["of"] else "", q["ask"], "; ".join(q["like"]))

    def _decks(self):
        out = []
        for p in sorted(_home().glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True):
            try: k = json.loads(p.read_text(encoding="utf-8"))
            except (OSError, ValueError): continue
            if isinstance(k, dict) and k.get("deck") == "ghost-deck/1": out.append((p, k))
        return out

    def perform(self, **kwargs):
        do = str(kwargs.get("do") or "answer").strip().lower(); words = re.sub(r"\s+", " ", str(kwargs.get("words") or "")).strip(); want = str(kwargs.get("deck") or "").strip().lower(); card = str(kwargs.get("card") or "").strip()
        f = _home() / "building.part.txt"
        try: had = json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
        except ValueError: had = None
        decks = self._decks()
        if had is not None and words and do in ("next", "start", "show") and not NEW.search(words) and not ABOUT.search(words): do = "answer"   # a small model says "next" when it means the next answer
        if had is not None and (do in ("next", "decks", "done") and not decks or do == "done" and (not words or DONE.match(words))):
            if do == "done": do, words = "answer", words or "done"
            else: return "A deck is still being built. This is the question on the table:\n" + self._ask(run(had))
        if do == "decks": return "Your decks: " + "; ".join("%s (%d of %d closed)" % (k["title"], sum(1 for c in k["improve"] if c.get("done")), len(k["improve"])) for _, k in decks) + "." if decks else "No deck yet. Say: build a deck."
        if do in ("next", "done", "show", "reopen") and not (do == "show" and had):
            hit = [d for d in decks if want in d[1]["title"].lower()] if want else decks
            if not hit: return "No deck yet. Say: build a deck." if not decks else "No deck called that. You have: " + ", ".join(k["title"] for _, k in decks) + "."
            p, k = hit[0]; rank = {"now": 0, "ask": 1}; todo = sorted((c for c in k["improve"] if not c.get("done")), key=lambda c: (rank.get(c.get("who"), 2), -c.get("harm", 2)))
            if do == "show": return "%s: %s\n" % (k["title"], k.get("about", "")) + "\n".join("%s %s" % ("✓" if c.get("done") else "·", c["name"]) for c in k["improve"])
            if do == "reopen":
                shut = [c for c in k["improve"] if c.get("done")]; c = _find(shut, card) or (max(shut, key=lambda c: c["done"].get("n", 0)) if shut else None)
                if not c: return "No card is closed."
                del c["done"]; k["at"] = c["id"]; _put(p, k); return "Open again: %s. It is done when: %s" % (c["name"], c["test"])
            if not todo: return "Every card in %s is closed." % k["title"]
            c = _find(todo, card) if card else None
            if card and not c: return "No open card like that. Open: " + "; ".join(c["name"] for c in todo) + "."
            if do == "done":
                c = c or next((x for x in todo if x["id"] == k.get("at")), todo[0])
                if NOT_YET.search(words): return "That sounds as if it isn't fixed, so the card stays open: %s. If it is fixed, say what you see now." % c["name"]
                if len(words) < 12 or VAGUE.match(words): return "%s: what did you see? It closes when: %s" % (c["name"], c["test"])
                c["done"] = {"proof": words, "ran": "", "on": date.today().isoformat(), "n": 1 + sum(1 for x in k["improve"] if x.get("done"))}; k.pop("at", None); _put(p, k); todo.remove(c)
                if not todo: return "Closed: %s. That was the last one. Every card in %s is closed." % (c["name"], k["title"])
                return "Closed: %s. Wrong card? Say so and I open it again. %d left. Next: %s" % (c["name"], len(todo), todo[0]["name"])
            c = c or todo[0]; k["at"] = c["id"]; _put(p, k)
            return "%s\nWhat is wrong: %s\nWhere: %s\nThe one change: %s\nIt is done when: %s%s%s" % (c["name"], c["wrong"], c["place"], c["fix"], c["test"], "\nSomebody has to say yes first." if c.get("who") == "ask" else "", "\nLeave alone: " + " ".join(k["left_out"]) if k.get("left_out") else "")
        if do == "start" or had is None:
            if had and do == "start": return "There is a deck on the table already. Go on with it, or say back until it is empty.\n" + self._ask(run(had))
            asks = not words or NEW.search(words); r = run([] if asks else [words]); f.write_text(json.dumps(r["had"], ensure_ascii=False), encoding="utf-8"); return self._ask(r)
        if do == "show": s = run(had)["s"]; return "%s so far: %d things to make better, %d true mistakes, %d helpers.\n" % (s["title"] or "Your deck", len(s["cards"]), len(s["oops"]), len(s["help"])) + self._ask(run(had))
        if do == "back":
            if not had: f.unlink(); return "The table is empty. Say: build a deck, to begin again."
            r = run(had[:-1])
        elif not words: return self._ask(run(had))
        elif had and words == had[-1] and len(words) > 3 and not DONE.match(words): return self._ask(run(had))   # the same words twice is a model calling twice
        else: r = run(had + [words])
        if r.get("deck"):
            used = {p.stem for p, _ in decks} | {"building"}; k = r["deck"]; _put(_home() / (_slug(k["title"], used) + ".json"), k); f.unlink()
            return "Your deck is built: %s. %d things to make better, and %d true mistake%s to watch for. Ask me for the next card." % (k["title"], len(k["improve"]), len(k["mistakes"]), "" if len(k["mistakes"]) == 1 else "s")
        f.write_text(json.dumps(r["had"], ensure_ascii=False), encoding="utf-8")
        return self._ask(r, "Not yet: %s " % r["no"] if r.get("no") else "Kept. ")


if __name__ == "__main__":
    import sys
    print(DeckBuilderAgent().perform(do=sys.argv[1] if len(sys.argv) > 1 else "answer", words=" ".join(sys.argv[2:])))
