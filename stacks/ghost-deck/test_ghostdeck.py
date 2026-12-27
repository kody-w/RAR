"""python3 test_ghostdeck.py: the whole way round on a copy of the starter deck. Needs node; pressing is checked inside a copy of RAR."""
import json, os, re, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
H = Path(__file__).resolve().parent; T = [sys.executable, "-B", str(H / "ghostdeck.py")]


sys.path.insert(0, str(H)); import ghostdeck as _K
AT = {p.name: p for p in _K.homes()}; D_ALL = sorted(AT)   # every deck, in whichever stack it lives

class Round(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.d = Path(self.t.name) / "deck"; self.d.mkdir()
        shutil.copy(H / "decks/lemonade-stand/deck.json", self.d); self.env = {k: v for k, v in os.environ.items() if k != "GHOST_CMD"}

    def tearDown(self): self.t.cleanup()
    def run_(self, do, *a, code=0, **env):
        r = subprocess.run([*T, do, str(self.d), *a], capture_output=True, text=True, env={**self.env, **env}); self.assertEqual(r.returncode, code, r.stdout + r.stderr); return r.stdout + r.stderr
    def deck(self, f): k = json.loads((self.d / "deck.json").read_text()); f(k); (self.d / "deck.json").write_text(json.dumps(k))

    def test_a_card_without_a_place_is_refused(self):
        self.deck(lambda k: k["improve"][0].pop("place")); self.assertIn("A fix without a place is a guess", self.run_("check", code=1))

    def test_private_things_are_found_before_sharing(self):
        self.deck(lambda k: k["improve"][0].update(place="/Users/" + "somebody/notes.txt")); self.run_("check"); self.assertIn("somebody's name", self.run_("check", "--public", code=1))

    def turn(self):   # a sensible player: on one open card until it is answered
        r = json.loads(subprocess.run(["node", str(H / "table.js"), str(self.d / "play")], capture_output=True, text=True, check=True).stdout)["now"]["asks"]; return "day", "one more", next((i for i, _, shut, *_ in r if not shut), "")

    def test_only_the_card_i_name_can_be_answered(self):
        self.assertIn("Not an open card: nope", self.run_("deal", "nope", code=1)); ids = [c["id"] for c in json.loads((self.d / "deck.json").read_text())["improve"]]; mine = ids[-1]
        self.assertIn(f"({mine})", self.run_("deal", mine).split("You play for:")[1].split(",")[0]); self.assertIn("Which card are you really working on?", self.run_("day", "hm", code=1)); self.assertIn("Which card", self.run_("day", "hm", "nope", code=1))
        self.assertEqual(json.loads((self.d / "play/state.json").read_text())["moves"], [], "a refused round costs nothing"); first = self.run_("day", "hm", mine); self.assertRegex(first, r"\d+ to go\..* Done when: ")
        for _ in range(40):
            out = self.run_("day", "still on it", *([] if _ % 2 else [mine]), code=0) if f" has an answer" not in first else first; first = out
            if " has an answer" in out or "Ghost wins" in out: break
        now = json.loads(subprocess.run(["node", str(H / "table.js"), str(self.d / "play")], capture_output=True, text=True, check=True).stdout)["now"]["asks"]; self.assertLessEqual({i for i, _, shut, *_ in now if shut}, {mine})

    def test_built_is_not_done_and_is_half_as_heavy(self):
        sys.path.insert(0, str(H)); import ghostdeck as G; k = json.loads((self.d / "deck.json").read_text()); i = k["improve"][0]["id"]; was = G.cards(k)["cards"][i]["weight"]
        self.assertIn("built DECK CARD", self.run_("built", i, "short", code=1)); self.assertIn("1 built and not looked at", self.run_("built", i, "the sign hangs on the gate")); self.assertIn("0 closed", self.run_("built", i, "the sign hangs on the gate"))
        k = json.loads((self.d / "deck.json").read_text()); self.assertLess(G.cards(k)["cards"][i]["weight"], .7 * was); self.assertNotIn(f"({i})", self.run_("next")); self.run_("check")
        for c in k["improve"][1:]: c["done"] = {"proof": "seen and tried twice", "ran": "", "on": "2026-12-25"}
        (self.d / "deck.json").write_text(json.dumps(k)); self.assertIn("Built already", self.run_("next")); self.run_("done", i, "stood at the gate and read it"); self.assertIn("Every card is closed", self.run_("next"))

    def test_a_look_closes_a_built_card_or_sends_it_back(self):
        sys.path.insert(0, str(H)); import ghostdeck as G; load = lambda: json.loads((self.d / "deck.json").read_text()); i, j = [c["id"] for c in load()["improve"]][:2]; was = G.cards(load())["cards"][i]["weight"]
        self.assertIn("Only a card that is built", self.run_("looked", i, "no", "nobody can read the sign", code=1)); self.run_("built", i, "the sign hangs on the gate"); self.run_("looked", i, "maybe", "nobody can read the sign", code=1); self.run_("looked", i, "no", "hm", code=1)
        self.assertLess(G.cards(load())["cards"][i]["weight"], was); self.assertIn("1 looked at and sent back", self.run_("looked", i, "no", "nobody can read the sign at dusk")); k = load(); c = k["improve"][0]
        self.assertEqual(was, G.cards(k)["cards"][i]["weight"], "its full weight again"); self.assertNotIn("built", c); self.assertNotIn("done", c); self.assertIn("nobody can read the sign at dusk", G.known(c), "Ghost is told")
        for x in k["improve"][1:]: x["done"] = {"proof": "seen and tried twice", "ran": "", "on": "2026-12-25"}
        (self.d / "deck.json").write_text(json.dumps(k)); self.assertIn("sent back on", self.run_("next")); self.run_("built", i, "a lamp hangs over the sign"); self.assertIn("Built already", self.run_("next")); self.assertIn("0 looked at and sent back", self.run_("looked", i, "yes", "read it from the road at dusk"))
        self.assertIn("Every card is closed", self.run_("next")); self.assertEqual([x["right"] for x in load()["improve"][0]["looks"]], [False, True]); self.run_("check")
        self.deck(lambda k: k["improve"][1].update(done=None, red={"run": "false", "in": "."})); self.run_("built", j, "something with a command"); self.assertIn("Close it with done", self.run_("looked", j, "yes", "it looks right to me", code=1))

    def test_a_mistake_is_never_twice_on_one_table(self):
        sys.path.insert(0, str(H)); import ghostdeck as G; k = json.loads((self.d / "deck.json").read_text())
        for g in G.GHOST: names = [m["name"] for m in G.table_for(G.read_({**k, "mistakes": [{**g, "id": "mine", "size": 3}]}))[2]]; self.assertEqual((16, 16), (len(names), len(set(names))), g["name"])

    def test_a_match_is_played_to_the_end_and_drawn(self):
        self.run_("deal"); self.run_("check")  # checking in the middle must not spoil the match
        for _ in range(60):
            if any(w in self.run_(*self.turn()) for w in ("You win", "Ghost wins", "is over")): break
        else: self.fail("the match never ended")
        self.run_("page"); m = json.loads((self.d / "match.json").read_text()); self.assertEqual(m["beats"][-1]["k"], "over"); self.assertTrue(all(b["s"] < len(m["states"]) for b in m["beats"]))

    def test_ghost_plays_only_what_he_holds_and_can_pay_for(self):
        g = Path(self.t.name) / "g.py"; g.write_text("import sys; sys.stdin.read(); print('is that so?\\nPLAY: The Street, The Easy Test, Three Wishes')")
        self.run_("deal"); self.assertIn("is that so?", self.run_("day", "hello", "sign", GHOST_CMD=f"{sys.executable} {g}")); talk = json.loads((self.d / "play/talk.json").read_text()); self.assertLessEqual(set(talk[1]["played"]), {"street"})

    def test_a_silent_ghost_costs_no_day(self):
        self.run_("deal"); before = (self.d / "play/state.json").read_text(); self.assertIn("nothing was kept", self.run_("day", "hello", "sign", code=1, GHOST_CMD="false")); self.assertEqual(before, (self.d / "play/state.json").read_text())

    def test_a_doubt_changes_the_fix(self):
        self.run_("doubt", "sign", "and at night?", "it is dark by six", "Hang a lamp over it."); c = json.loads((self.d / "deck.json").read_text())["improve"][0]; self.assertTrue(c["fix"].endswith("Hang a lamp over it.")); self.assertEqual(c["ghost"][0][0], "and at night?")
        self.run_("doubt", "sign", "who reads it?", "only I did", "", "A stranger reads it aloud."); c = json.loads((self.d / "deck.json").read_text())["improve"][0]; self.assertEqual(len(c["ghost"]), 2); self.assertEqual(c["test"], "A stranger reads it aloud."); self.assertTrue(c["fix"].endswith("lamp over it."))

    def test_a_card_closes_only_with_proof(self):
        self.assertIn("NEXT: A Sign You Can Read", self.run_("next")); self.run_("done", "sign", "ok", code=1); no = [sys.executable, "-c", "raise SystemExit(3)"]
        f = Path(self.t.name) / "made"; test = ["--", sys.executable, "-c", f"import os; raise SystemExit(0 if os.path.exists({str(f)!r}) else 3)"]; say = "read aloud from across the street"
        self.assertIn("never seen failing", self.run_("done", "sign", say, *test, code=1)); self.assertIn("Red, and kept", self.run_("red", "sign", *test)); self.assertIn("Work in: " + str(Path.cwd().resolve()), self.run_("next")); self.assertIn("Still open", self.run_("done", "sign", say, *test, code=1))
        f.write_text(""); self.assertIn("5 left", self.run_("done", "sign", say, *test)); self.assertNotIn("NEXT: A Sign", self.run_("next")); self.assertIn("passes already", self.run_("red", "ice", *test, code=1))

    def test_what_hurts_most_comes_first(self):
        self.deck(lambda k: k["improve"][4].update(harm=3)); self.assertIn("NEXT: The Same Taste", self.run_("next"))

    def test_ghost_attacks_every_open_card_and_hears_the_answers(self):
        g = Path(self.t.name) / "g.py"; g.write_text("import sys, os; t = sys.stdin.read(); print('[sign] files here:', len(os.listdir('.')), 'heard:', 'it is dark by six' in t)")
        self.run_("doubt", "sign", "and at night?", "it is dark by six"); self.run_("doubt", "missing", "and rain?", "we stay home"); o = self.run_("attack", GHOST_CMD=f"{sys.executable} {g}"); self.assertIn("files here: 0 heard: True", o); self.assertIn("said nothing about: ice", o); self.assertTrue((self.d / "play/attack-1.txt").exists()); self.run_("attack", code=1)

    def test_a_new_mistake_joins_the_deck(self):
        self.run_("slip", "wet-paint", "Wet Paint", "It was opened too soon.", "The price ran down the sign."); self.assertIn("The price ran down", self.run_("next")); self.run_("slip", "wet-paint", "Again", "x", "y", code=1)

    def test_a_cleared_suspect_is_out_of_the_way(self):
        self.run_("clear", "sign", "no", code=1); self.assertIn("5 left", self.run_("clear", "sign", "read aloud from across the street")); self.assertNotIn("NEXT: A Sign", self.run_("next"))

    def test_ghost_sees_what_was_changed(self):
        g = Path(self.t.name) / "g.py"; g.write_text("import sys; print(sys.stdin.read())"); self.run_("done", "sign", "read aloud from across the street"); self.run_("clear", "ice", "there was ice at closing")
        o = self.run_("attack", GHOST_CMD=f"{sys.executable} {g}"); self.assertIn("Proof: read aloud from across the street", o); self.assertIn("Not guilty: there was ice", o); self.assertNotIn("[sign]", o)

    def test_a_card_is_added_only_when_it_is_whole(self):
        c = {"id": "napkins", "name": "Napkins", "who": "now", "wrong": "There are none.", "better": "Clean hands.", "fix": "Bring some.", "test": "One is left at closing."}
        self.assertIn("say its place", self.run_("add", json.dumps(c), code=1)); self.run_("add", json.dumps({**c, "place": "the table"})); self.assertEqual(json.loads((self.d / "deck.json").read_text())["improve"][-1]["id"], "napkins")

    def test_the_game_fields_can_be_left_out(self):
        self.deck(lambda k: (k.pop("parts"), [c.pop("part") for c in k["improve"]], [m.pop("effect") for m in k["mistakes"]])); self.run_("check"); self.run_("deal")

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_ghost_can_play_a_rival_and_the_deck_stays_as_it_was(self):
        own = H / "decks/ai-raptr-product/deck.json"; was = own.read_bytes(); shutil.copytree(H / "decks/ai-raptr-product", self.d / "ai-raptr-product", ignore=shutil.ignore_patterns("play")); r = self.d / "rival"; r.mkdir(); shutil.copy(H / "decks/tolan-rival/rival.json", r)
        go = lambda *a: subprocess.run([sys.executable, str(H / "ghostdeck.py"), a[0], str(r), *a[1:]], capture_output=True, text=True, env={**os.environ, "GHOST_CMD": ""})
        copy = self.d / "ai-raptr-product/deck.json"; before = copy.read_bytes(); self.assertEqual(0, go("check", "--public").returncode); self.assertIn("Dealt", go("deal").stdout)
        for do in (("add", "{}"), ("next",), ("slip", "x", "X", "y", "z"), ("clear", "egg", "a long enough reason")): self.assertEqual(1, go(*do).returncode, do)
        self.assertEqual(before, copy.read_bytes()); self.assertEqual(was, own.read_bytes()); k = json.loads((r / "rival.json").read_text(encoding="utf-8")); dealt = json.loads((r / "play/cards.json").read_text(encoding="utf-8"))["cards"]
        self.assertEqual([], [c["id"] for c in k["strengths"] if c["source"] not in dealt[c["id"]]["seen"]], "every strength is dealt with its source")
        k["strengths"][0]["source"] = "somebody said so"; (r / "rival.json").write_text(json.dumps(k), encoding="utf-8"); self.assertNotEqual(0, go("check").returncode)

    def test_a_deck_can_say_what_its_cards_are_called(self):
        k, m = (json.loads((H / "decks/ai-raptr-product" / f).read_text(encoding="utf-8")) for f in ("deck.json", "match.json")); self.assertEqual(m["cap"], k["cap"])

    def test_every_example_is_standard_play(self):
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(4) as pool:
            for name, r in zip(D_ALL, pool.map(lambda n: subprocess.run([sys.executable, "-B", str(H / "ghostdeck.py"), "fair", str(AT[n])], capture_output=True, text=True), D_ALL)): self.assertIn("Standard play, version 2.", r.stdout, name + r.stdout + r.stderr)

    def test_every_offered_deck_fits_on_its_card(self):
        import ghostdeck as K
        self.assertEqual("One. Two?", K.line("One. Two? " + "x" * 300)); self.assertEqual(300, len(K.line("y" * 500))); self.assertEqual("Short.", K.line("Short."))
        for f in sorted(d / "deck.json" for d in AT.values() if (d / "deck.json").is_file()): self.assertLessEqual(len(K.line(json.loads(f.read_text(encoding="utf-8")).get("about") or "x")), 300, f)
        for f in sorted(m for d in AT.values() for m in [d / "match.json"] if m.is_file()):
            card = json.loads(f.read_text(encoding="utf-8")).get("card")
            if card: self.assertEqual(K.card_file(f.parent), card, f"{f.parent.name}: the page offers another version than the deck. Run page again.")

    def test_a_deck_may_live_in_a_stack_of_its_own(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t) / "stacks"; kit = t / "ghost-deck"; shutil.copytree(H, kit, ignore=shutil.ignore_patterns("decks", "play", "__pycache__", "cards")); (kit / "decks").mkdir()
            for home, name in ((kit, "lemonade-stand"), (t / "corner-shop", "lemonade-two")): shutil.copytree(H / "decks/lemonade-stand", home / "decks" / name)
            go = lambda: subprocess.run([sys.executable, "-B", str(kit / "ghostdeck.py"), "list"], capture_output=True, text=True); self.assertEqual(0, go().returncode)
            L = {d["id"]: d.get("stack") for d in json.loads((kit / "decks/index.json").read_text(encoding="utf-8"))["decks"]}; self.assertEqual({"lemonade-stand": None, "lemonade-two": "corner-shop"}, L)
            shutil.copytree(H / "decks/lemonade-stand", t / "corner-shop/decks/lemonade-stand"); r = go(); self.assertNotEqual(0, r.returncode); self.assertIn("two decks are called lemonade-stand", r.stderr)

    def test_a_number_comes_from_a_count(self):
        import ghostdeck as K
        self.assertEqual([3, 4, 5, 6, 8, 1], [K.size({"real": {"n": n}}) for n in (1, 2, 4, 8, 393, .1)]); self.assertEqual(3, K.size({})); self.assertIn("guess", K.fact({}))
        self.deck(lambda k: k["mistakes"][0].update(real={"n": 4, "unit": "cups"})); self.assertIn("where the count comes from", self.run_("check", code=1))
        self.deck(lambda k: k["mistakes"][0].update(real={"n": 4, "unit": "cups", "from": "the stand"})); self.assertIn("numbers were counted", self.run_("check"))

    def test_strength_follows_the_record(self):
        c = {"in": "s-look", "id": "rosa", "name": "Rosa", "what": "Reads it like a stranger."}
        def power(rec): self.deck(lambda k: k.update(hand=[{**c, **({"record": rec} if rec else {})}])); self.run_("deal"); return json.loads((self.d / "play/cards.json").read_text())["cards"]["rosa"]["power"]
        p = power(None); self.assertEqual([p, p + 1, p - 1], [power({"used": 9, "helped": 9}), power({"used": 10, "helped": 9}), power({"used": 10, "helped": 5})])
        self.assertIn("helped 6 of 11", self.run_("used", "rosa", "yes")); self.run_("used", "rosa", "maybe", code=1)

    def test_two_decks_play_each_other_and_a_style_must_be_known(self):
        o = Path(self.t.name) / "other"; shutil.copytree(self.d, o); self.deck(lambda k: k.update(style="learn")); r = self.run_("versus", str(o)); self.assertIn("Learning Together", r); self.assertIn("two legs", r)
        self.deck(lambda k: k.update(style="rush")); self.assertIn("the style is one of", self.run_("check", code=1))

    def test_every_table_on_the_page_is_todays_and_has_forty_each(self):
        import ghostdeck as K
        L = json.loads((H / "decks/index.json").read_text(encoding="utf-8")); now, ids = K.shelf(), lambda x: {d["id"] for d in x["decks"]}; self.assertEqual([], sorted(ids(now) ^ ids(L)), "these decks came or went: run ghostdeck.py list again"); self.assertEqual(now, L, "run ghostdeck.py list again"); self.assertEqual(D_ALL, sorted(d["id"] for d in L["decks"] if d.get("play")))
        for f in ("play.html", "product.html"): t = (H / f).read_text(encoding="utf-8"); self.assertIn("'decks/index.json'", t); self.assertFalse([n for n in D_ALL if f"'{n}'" in t and n not in ("brainstem", "full-stack")], f + " keeps a list of its own")
        for n in D_ALL:
            t = json.loads((AT[n] / "table.json").read_text(encoding="utf-8")); now = K.cards(K.read(AT[n])); self.assertEqual((40, 40, 6), (sum(t["me"].values()), sum(t["ghost"].values()), len(t["things"])), n)
            same = lambda D: {i: [D["cards"][i].get(q) for q in ("name", "what", "seen", "fact", "record", *([] if t["cards"][i]["kind"] == "part" else ["cost"]))] for i in now["cards"] if i in t["cards"]}
            self.assertEqual(same(now), same(t), n + ": run ghostdeck.py table again"); self.assertEqual(now["style"], t["style"], n)

    def test_a_hand_takes_a_real_place_once(self):
        c = {"in": "s-look", "id": "rosa", "name": "Rosa", "what": "Reads it like a stranger."}; self.deck(lambda k: k.update(hand=[c])); self.run_("check"); self.run_("deal")
        self.deck(lambda k: k.update(hand=[{**c, "in": "s-nowhere"}])); self.run_("check", code=1); self.deck(lambda k: k.update(hand=[c, {**c, "id": "ben"}])); self.run_("check", code=1)

    def test_the_builder_writes_a_deck_that_goes_on(self):
        d = Path(self.t.name) / "mine"; say = lambda *w: subprocess.run([sys.executable, "-B", str(H / "ghostdeck.py"), "build", str(d), *w], capture_output=True, text=True, env={k: v for k, v in os.environ.items() if k != "GHOST_CMD"}).stdout
        self.assertIn("What Is It For?", say()); say("Our garden"); self.assertIn("What Is It For?", say("back")); say("Our garden"); say("We grow food for four people")
        for i in range(3): [say(w) for w in ("Bed %d gets no water" % i, "Bed %d" % i, "Run the hose there first", "The leaves stand up after a dry week", "2", "I can start now")]
        [say(w) for w in ("done", "In July every bean died", "done", "Nothing")]; self.assertIn("Your deck is built", say("done")); self.assertFalse((d / "building.json").exists()); self.assertTrue((d / "deck.json").exists())

    def test_the_finished_decks_prove_what_they_say(self):
        import shlex; from concurrent.futures import ThreadPoolExecutor; jobs = []
        for name in ("flatmates-ledger", "missing-order"):
            src = H / "decks" / name; k = json.loads((src / "deck.json").read_text())
            old, new = Path(self.t.name) / (name + "-old"), Path(self.t.name) / (name + "-new"); shutil.copytree(src / "after", old); shutil.copytree(src / "after", new); [shutil.copy(p, old) for p in (src / "before").glob("*.py")]
            jobs += [(c["name"], f, w, good) for c in k["improve"] if c.get("done") for f in [shlex.split(c["done"]["ran"])] for w, good in ((old, False), (new, True))]
        run = lambda j: (j[0], j[3], subprocess.run([sys.executable, *j[1][1:]], cwd=j[2], capture_output=True).returncode == 0)
        with ThreadPoolExecutor(4) as pool: seen = list(pool.map(run, jobs))
        self.assertEqual(len(seen), 30); self.assertEqual([s for s in seen if s[1] != s[2]], [])

    @unittest.skipUnless((H.parents[1] / "cards/rar_card.py").is_file(), "not inside RAR")
    def test_every_card_on_the_page_has_its_name(self):
        for f in sorted(m for d in AT.values() for m in [d / "match.json"] if m.is_file()):
            m = json.loads(f.read_text(encoding="utf-8")); self.assertEqual([], [n["id"] for n in m["needs"] if not n.get("name") and n["id"] not in m["cards"]], f.parent.name)

    def test_the_whole_deck_is_one_card_that_knows_it(self):
        o = H / "decks/openrappter"; d = json.loads((o / "deck.json").read_text(encoding="utf-8")); m = json.loads((o / "match.json").read_text(encoding="utf-8"))
        self.assertEqual([c["name"] for c in m["hand"]["cards"]], [c["name"] for c in d["hand"]]); self.assertEqual([c["name"] for c in m["needs"]], [c["name"] for c in d["improve"]])
        sys.path[:0] = [str(H.parents[1] / "cards")]; import rar_card as R
        self.assertEqual([], list(o.glob("*.card.html")), "a deck file is a download, not a file of the repository")
        new = self.d / "new" / "openrappter"; new.mkdir(parents=True); [shutil.copy(o / f, new) for f in ("deck.json", "picture.jpg")]
        self.assertEqual(0, subprocess.run([sys.executable, str(H / "ghostdeck.py"), "whole", str(new)], capture_output=True).returncode)
        for card in [new / "cards" / m["card"]]:   # the page links to the file of the deck as it is today
            files = R.read_cartridge(card.read_bytes())["files"]; space = {}; exec(files["openrappter_deck_agent.py"].decode(), space)
            got = json.loads(space["OpenRappterDeck"]().perform(idea="subtitles for films")); self.assertEqual([c["name"] for c in got["hand"]], [c["name"] for c in d["hand"]]); self.assertEqual(got["left_out"], d["left_out"])
            self.assertEqual([c["done_when"] for c in got["to_improve"]], [c["test"] for c in d["improve"]]); self.assertIn("the idea waits", got["ask"])

    def test_a_rival_deck_tells_what_is_new_and_moves_its_mark(self):
        import contextlib, io, json, shutil
        import ghostdeck as K
        d = self.d / "rival"; shutil.copytree(K.H / "decks" / "openrappter-rival", d, ignore=shutil.ignore_patterns("play", "cards")); k = K.read(d); k["rival"]["seen"] = "v2"
        out = [{"tag_name": "v5", "draft": True}, {"tag_name": "v4", "published_at": "2026-12-26T00:00:00Z", "body": "## New\n\n\x1b[31mIt reads maps"}, {"tag_name": "v3", "body": None}, {"tag_name": "v2", "body": "old"}]
        def said(a, get=lambda repo: out):
            with contextlib.redirect_stdout(io.StringIO()) as o: code = K.rival(d, k, a, get)
            return code, o.getvalue()
        code, words = said([])
        self.assertTrue(code == 0 and "It reads maps" in words and "2 new since v2" in words and "seen v4" in words and "v5" not in words and "\x1b" not in words and "old" not in words, words)
        self.assertEqual(0, said(["seen", "v4"])[0]); self.assertEqual("v4", K.read(d)["rival"]["seen"]); self.assertIn("Nothing new", said([])[1])
        def gone(repo): raise OSError("no line")
        self.assertEqual(1, said([], gone)[0]); k["rival"]["repo"] = "../x y"; self.assertEqual(1, said([])[0])
    def test_a_product_decks_card_asks_for_a_promise(self):
        sys.path[:0] = [str(H.parents[1] / "cards")]; import rar_card as R
        for name, cls in (("brainstem", "TheBrainstemDeck"), ("rapp-trinity", "TheRAPPTrinityDeck"), ("agent-py", "AgentPyDeck")):
            d = json.loads((H / "decks" / name / "deck.json").read_text(encoding="utf-8")); new = self.d / name; new.mkdir(); shutil.copy(H / "decks" / name / "deck.json", new)
            self.assertEqual(0, subprocess.run([sys.executable, str(H / "ghostdeck.py"), "whole", str(new)], capture_output=True).returncode)
            card = json.loads((H / "decks" / name / "match.json").read_text(encoding="utf-8"))["card"]; files = R.read_cartridge((new / "cards" / card).read_bytes())["files"]; space = {}
            exec(next(b for f, b in files.items() if f.endswith("_agent.py")).decode(), space); got = json.loads(space[cls]().perform(idea="a dashboard"))
            self.assertIn("promise in to_improve", got["ask"]); self.assertEqual([c["promise"] for c in got["to_improve"]], [c["better"] for c in d["improve"]])

    def test_cards_are_pressed_and_their_agent_runs(self):
        self.assertIn("6 cards", self.run_("press")); sys.path[:0] = [str(H.parents[1] / "cards"), str(H.parents[1])]; import rar_card as R
        f = R.read_cartridge((self.d / "cards/sign.card.html").read_bytes())["files"]; ns = {}; exec(f["sign_agent.py"], ns); self.assertIn("across the street", ns["ASignYouCanRead"]().perform())


if __name__ == "__main__": unittest.main()
