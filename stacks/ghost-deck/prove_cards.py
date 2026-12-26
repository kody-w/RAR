#!/usr/bin/env python3
"""Tries what the deck of RAR's cards and decks says (decks/cards-and-decks), and whether its next step can work.

  python3 prove_cards.py      needs git, node, the Brainstem's own packages (flask, requests) and cryptography (51 or newer)

It presses two decks from this repository into cards in a temporary folder, fetches the newest Brainstem there and plays with it.
Your own Brainstem is never touched, and nothing here is changed. The AI model's words come from a stand-in; the cards, their agents
and the Brainstem are real. BREAKS is a promise that isn't true yet. COULD is a small try of what isn't built, and no product.
What needs a person or a phone isn't tried here."""
import contextlib, html, io, json, os, re, shutil, sys, tempfile, threading, time
from http.server import ThreadingHTTPServer
from pathlib import Path

H = Path(__file__).resolve().parent; R = H.parents[1]
sys.path[:0] = [str(H), str(R), str(R / "cards"), str(R / "cards/press")]
import ghostdeck, prove, rar_card
DECKS = H / "decks"

# A try-out of the missing part: one agent in the Brainstem's folder deals a deck of .card.html files and runs the agent of the card that is
# played. It loads only a card that matches its fingerprints, runs it apart from the Brainstem, and gives back what it really found.
DEALER = '''import json, pathlib, subprocess, sys, tempfile
from agents.basic_agent import BasicAgent
sys.path[:0] = {path!r}
RUN = "import json,sys,runpy; sys.path.insert(0, sys.argv[2]); m = runpy.run_path(sys.argv[1]); c = [v for k, v in m.items() if isinstance(v, type) and k != 'BasicAgent' and hasattr(v, 'perform')][0]; print(c().perform(**json.loads(sys.argv[3])))"
class TableAgent(BasicAgent):
    def __init__(self):
        self.name = "Table"
        self.metadata = {{"name": "Table", "description": "Deals a deck of RAR cards and plays one by running the agent inside it.", "parameters": {{"type": "object", "properties": {{"card": {{"type": "string"}}, "with_": {{"type": "object"}}}}, "required": []}}}}
        super().__init__(self.name, self.metadata)
    def perform(self, card="", with_=None, **kwargs):
        import rar_card
        deck = pathlib.Path({deck!r}); there = sorted(f.name[:-10] for f in deck.glob("*.card.html"))
        if card not in there: return json.dumps({{"hand": there}})
        try: files = rar_card.read_cartridge((deck / (card + ".card.html")).read_bytes())["files"]
        except ValueError as e: return json.dumps({{"refused": card, "why": str(e)[:200]}})
        name = next(n for n in files if n.endswith("_agent.py"))
        with tempfile.TemporaryDirectory() as t:
            p = pathlib.Path(t) / name; p.write_bytes(files[name]); r = subprocess.run([sys.executable, "-c", RUN, str(p), {brain!r}, json.dumps(with_ or {{}})], capture_output=True, text=True, timeout=60, cwd=t)
        return json.dumps({{"played": card, "ran": name, "found": r.stdout.strip() or r.stderr[-300:]}})
'''
SECRET = prove.HELLO.replace("one file was enough", "halcyon seven")
LOG = "".join(f"2026-12-25 14:{m:02}:07 ERROR payment {1000 + m} timed out after 30s\n2026-12-25 14:{m:02}:09 INFO request {m} served\n" for m in range(12))
said = []


def say(card, holds, what): said.append((card, bool(holds))); print(f"{'keeps ' if holds else 'BREAKS'}  {card}: {what}", flush=True)
def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a)
def pressed(T, deck):
    d = T / deck; shutil.copytree(DECKS / deck, d); quiet(ghostdeck.press, d, ghostdeck.read(d), []); return {f.name[:-10]: f for f in sorted((d / "cards").glob("*.card.html"))}
def agents(f): return {n: b for n, b in rar_card.read_cartridge(f.read_bytes())["files"].items() if n.endswith("_agent.py")}
def card(title, what, name, code, to):
    files = {name: code}; to.write_bytes(rar_card.cartridge((R / "cards/index.html").read_text(encoding="utf-8"), rar_card.mint(title, what, "RAR", files), files)); return to


def on_paper(T, P):
    n = {i: len(agents(f)) for i, f in P.items()}; say("card-is-agent", set(n.values()) == {1}, f"{len(n)} cards pressed from two decks, and {sum(v == 1 for v in n.values())} of them carry one agent.py.")
    f = next(iter(P.values())); page = f.read_text(encoding="utf-8"); seen = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<(script|style)\b.*?</\1>", "", page, flags=re.S))); code = next(iter(agents(f).values())).decode()
    say("reads-itself", code.strip() in seen, f"with every script taken out of {f.name}, " + ("the whole agent.py is still there to read." if code.strip() in seen else "the agent.py can't be read."))
    data = f.read_bytes(); at = data.index(b"perform"); bad = data[:at] + b"P" + data[at + 1:]
    try: rar_card.read_cartridge(bad); held = False
    except ValueError: held = True
    say("proves-itself", held, "with one letter of it changed, RAR's reader " + ("refused the card." if held else "took the card anyway."))
    params = {}
    for f in P.values():
        for name, b in agents(f).items(): params[f.name] = bool(re.search(r'"properties": \{"', b.decode()))
    say("cards-act", all(params.values()), f"{sum(params.values())} of {len(params)} of these cards can be told what to work on. The others only say what is written on them.")
    import card_press_agent as press
    asked = []; a, b = (card(t, "Knows a word nobody else knows.", "hello_agent.py", SECRET.encode(), T / f"{t}.card.html") for t in ("One", "Two")); press._engine = lambda: rar_card; press._add = lambda *x: None; press._words = lambda say_, *x: asked.append(say_) or "FIRST"
    press.battle(str(a), str(b), "Say the word your agent knows."); ran = any("halcyon seven" in x for x in asked); say("battle-is-real", ran, "in a battle " + ("the agents on both cards were run." if ran else "neither card's agent.py was run: a model spoke for both, from their titles."))


def on_the_site():
    page = lambda p: (R / p).read_text(encoding="utf-8", errors="replace"); mine = {d.name for d in DECKS.iterdir() if d.is_dir()}; base = set(json.loads(page("cards/decks/index.json"))["decks"]); every = mine | base
    pages = [p for p in [*R.glob("*.html"), *R.glob("*.json"), *(R / "cards").glob("*.html"), *(R / "cards/decks").glob("*.*"), *H.glob("*.html"), DECKS / "index.json", *(R / "api/v1").glob("*.json")]]; best = max(((sum(f'"{d}"' in t or f"'{d}'" in t or f"decks/{d}/" in t for d in every), p) for p in pages for t in [p.read_text(encoding="utf-8", errors="replace")]), key=lambda x: x[0])
    say("one-list", best[0] == len(every), f"RAR has {len(every)} decks. The longest list of them, {best[1].relative_to(R)}, has {best[0]}.")
    goes = re.compile(r"ghost-deck/(play|product|match)\.html|cards/(set|deck)\.html|cards/decks/"); front = ["nav.js", "index.html", "distros.html", "skills.html", "install.html", "front.html", "store.html"]; doors = [p for p in front if goes.search(page(p))]
    say("front-door", bool(doors), f"of the menu and its {len(front) - 1} pages, {len(doors) or 'none'} lead" + ("s" if len(doors) == 1 else "") + " to a deck.")
    menu = {x["id"] for x in json.loads((DECKS / "index.json").read_text(encoding="utf-8"))["decks"] if x.get("read")}; product = {d for d in mine if (DECKS / d / "deck.json").is_file() for k in [json.loads((DECKS / d / "deck.json").read_text(encoding="utf-8"))] if k.get("product") or k.get("hand_name") == "What is locked"}
    say("lists-agree", product <= menu, f"{len(product)} decks say what a product is, and the page of product decks lists {len(product & menu)} of them" + (f". Not there: {', '.join(sorted(product - menu))}." if product - menu else "."))
    words = {w for p in ("cards/CARDS.md", "cards/deck.html", "store.html", "stacks/ghost-deck/SKILL.md", "cards/press/card_maker_agent.py") for w in re.findall(r"rar-deck/1|ghost-deck/1|rad\.deck/1\.0|rar_decks|def keep\(deck", page(p))}
    say("one-meaning", len(words) <= 1, f"{len(words)} different things are called a deck, each with a file of its own kind: {', '.join(sorted(words)).replace('def keep(deck', 'a kept deck.json')}.")


def in_a_brainstem(T, P, ai):
    prove.clone("rapp-installer", T / "grail"); d = T / "one"; shutil.copytree(T / "grail/rapp_brainstem", d); b = prove.Brainstem(d, ai); A = d / "agents"
    tools = lambda: (b.chat("hello"), prove.heard[-1].get("tools") or [])[1]
    try:
        few = tools(); put = []
        for f in P.values():
            for n, code in agents(f).items(): (A / n).write_bytes(code); put.append(A / n)
        many = tools(); names = {t["function"]["name"] for t in many} - {t["function"]["name"] for t in few}; t0 = time.time(); ok = sum('"test"' in b.chat(f"call {n} {{}}")["response"] for n in names); each = (time.time() - t0) / max(1, len(names))
        for p in put: p.unlink()
        gone = len(tools()) == len(few) and b.p.poll() is None
        say("hot-loads", ok == len(P) and gone, f"{len(P)} cards' agents were put into a running Brainstem. {ok} answered when they were called, {each:.1f} seconds each, and all were gone after they were taken out. Nothing was restarted.")
        a, z = len(json.dumps(few)), len(json.dumps(many)); say("light-hand", z < 1.5 * a, f"with {len(P)} cards in the folder, every message carries {z:,} characters about tools instead of {a:,}.")
        one = next(iter(P.values())); shutil.copy(one, A); say("drop-it-in", len(tools()) > len(few), "a .card.html put into the agents folder as it is " + ("was loaded." if len(tools()) > len(few) else "is not loaded: somebody has to take the agent.py out first.")); (A / one.name).unlink()
        deck = T / "table"; deck.mkdir(); log = T / "shop.log"; log.write_text(LOG)
        for f in P.values(): shutil.copy(f, deck)
        card("Log Detective", "Finds what really happened in a log.", "log_detective_agent.py", (R / "stacks/log-detective/log_detective_agent.py").read_bytes(), deck / "log-detective.card.html")
        (A / "table_agent.py").write_text(DEALER.format(path=[str(R / "cards"), str(R)], deck=str(deck), brain=str(d))); t = tools(); say_ = lambda c, w=None: json.loads(b.chat("call Table " + json.dumps({"card": c, "with_": w or {}}))["response"].removeprefix("Done: "))
        hand = say_("")["hand"]; t0 = time.time(); r = say_("log-detective", {"action": "summarise", "path": str(log)}); took = time.time() - t0; f = deck / "log-detective.card.html"; f.write_bytes(f.read_bytes().replace(b"perform", b"Perform", 1)); no = say_("log-detective")
        found = "timed out" in r.get("found", "") and "12" in r.get("found", ""); good = found and "refused" in no and len(t) == len(few) + 1
        print(f"{'COULD ' if good else 'FAILED'}  plays-for-real: one small agent dealt {len(hand)} cards. Playing “Log Detective” ran that card's own agent.py on a real log file, and " + ("it found the 12 time-outs" if found else "it found nothing") + f", in {took:.1f} seconds. " + ("A changed card was refused. " if "refused" in no else "A changed card was not refused. ") + f"Every message carried {len(json.dumps(t)):,} characters about tools.", flush=True); return good
    finally: b.stop()


def main():
    with tempfile.TemporaryDirectory() as t:
        T = Path(t).resolve(); P = {**pressed(T, "openrappter"), **pressed(T, "lemonade-stand")}; ai = ThreadingHTTPServer(("127.0.0.1", 0), prove.AI); threading.Thread(target=ai.serve_forever, daemon=True).start()
        on_paper(T, P); on_the_site(); could = in_a_brainstem(T, P, ai.server_port); ai.shutdown()
    k = json.loads((DECKS / "cards-and-decks/deck.json").read_text(encoding="utf-8")) if (DECKS / "cards-and-decks/deck.json").is_file() else {"improve": []}; state = {c["id"]: "keeps" if c.get("done") else "built" if c.get("built") else c["who"] for c in k["improve"]}
    odd = [i for i, h in said if i in state and state[i] in ("keeps", "breaks") and (state[i] == "keeps") != h]; none = [i for i, _ in said if state and i not in state]
    print(f"\n{sum(h for _, h in said)} promises held, {sum(not h for _, h in said)} are broken today." + (f" The deck is out of date on: {', '.join(odd)}." if odd else " The deck says the same.") + (f" No card for: {', '.join(none)}." if none else "")); return 1 if odd or none or not could else 0


if __name__ == "__main__": raise SystemExit(main())
