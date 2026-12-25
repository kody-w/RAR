"""python3 test_deck_builder.py: the agent alone, the agent against the page (needs node), and the decks it builds against the Ghost Deck."""
import json, os, random, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); sys.dont_write_bytecode = True; import deck_builder_agent as B
GOOD = {"title": ["Our garden", "Le café – été", "庭", "The booking page"], "about": ["We grow food for four people", "Guests book a table with it"], "wrong": ["The beans at the back get no water", "It says “error 12” when a table is taken", "Somebody always looks for a shoe!"], "place": ["Bed three", "src/booking.py:41"],
        "fix": ["Run the hose to the back bed first, before the front one gets any at all", "Say that table is taken"], "test": ["After a dry week the leaves still stand up", "Book a taken table: the next one is offered"], "harm": ["ok, 3 then", "a three", "it's a 2", "3", "2: it gets in the way", "1"], "who": ["nah it's my garden, I can just get on with it", "nobody has to say yes", "I need to ask Rosa", "I can start now", "Somebody has to say yes", "yes, I can", "ask Rosa"],
        "oops": ["In July every bean died in one hot week", "On 3 May two families got one table"], "keep": ["The old rose", "Nothing"], "help": ["Rain gauge: says how much fell", "Rosa — knows roses", "the neighbour"]}
BAD = ["get better", "get better at something", "my improvement", "not 3, 2", "no, that's everything", "that's it, I'm done", "um, not sure really, it's just a garden", "the lettuce looks better I guess", "who knows", "", "no", "better", "it works now", "4", "done", "x", "skip", "hm"]


def walk(r, most=400):
    """Somebody answering, sometimes badly."""
    said = []
    while most:
        most -= 1; now = B.run(said)
        if now.get("deck"): return said
        q = now["ask"]["id"]; n = {"wrong": len(now["s"]["cards"]), "oops": len(now["s"]["oops"]), "help": len(now["s"]["help"])}.get(q, 0)
        a = r.choice(BAD) if r.random() < .15 else "done" if n >= {"wrong": 3, "oops": 1, "help": 0}.get(q, 99) and r.random() < .3 else r.choice(GOOD.get(q))
        if not B.run(said + [a]).get("no"): said.append(a)
    raise AssertionError("it never ended")


class Builder(unittest.TestCase):
    def setUp(self): self.t = tempfile.TemporaryDirectory(); os.environ["RAPPLEOS_DOCS"] = self.t.name; self.a = B.DeckBuilderAgent()
    def tearDown(self): self.t.cleanup(); os.environ.pop("RAPPLEOS_DOCS", None)
    def say(self, w, do="answer", **k): return self.a.perform(do=do, words=w, **k)

    def test_from_nothing_to_a_closed_card(self):
        self.assertIn("What Is It For?", self.say("build me a deck", "start")); self.say("Our garden"); self.say("We grow food for four people")
        self.assertIn("Not yet", self.say("better"))
        for i, w in enumerate(("The beans at the back get no water", "Slugs eat the young lettuce", "Nobody knows what is ripe")):
            self.say(w); self.say("Bed %d" % i); self.say("Change one thing in bed %d" % i); self.assertIn("that can't fail", self.say("it works better") if i == 0 else "that can't fail"); self.say("After a dry week the leaves still stand up"); self.say(str(i + 1)); o = self.say("I can start now")
            if i < 2: self.assertIn("at least 3 things", self.say("done"))
        self.assertIn("Or say: done", o); self.say("done"); self.assertIn("when was that", self.say("every single bean died")); self.say("In July every bean died"); self.say("done"); self.say("The old rose"); o = self.say("done"); self.assertIn("Your deck is built: Our garden. 3 things", o)
        o = self.say("", "next"); self.assertIn("Nobody knows what is ripe", o); self.assertIn("Leave alone: The old rose", o)   # the most harm first
        self.assertIn("what did you see?", self.say("done", "done")); self.assertIn("2 left", self.say("Four people named the ripe ones", "done")); self.assertIn("1 of 3 closed", self.say("", "decks"))

    def built(self):
        self.say("", "start"); [self.say(w) for w in ("My garden", "We grow food for four people")]
        for a, b, n, w in (("The tomatoes have black patches", "Bed one", "ok, 3 then", "nah it's my garden, I can just get on with it"), ("Holes in the lettuce", "Bed two", "a two", "I'd have to ask Rosa"), ("Nobody waters on Sundays", "The tap", "it's a 1", "me")):
            [self.say(x) for x in (a, b, "Do one new thing about it", "Count the bad ones after two weeks: none", n, w)]
        self.say("no, that's everything"); self.say("In July every bean died"); self.say("that's it, I'm done"); self.say("Nothing"); return self.say("", "done")

    def test_what_a_stranger_ran_into(self):
        self.say("", "start"); self.assertIn("still being built", self.say("", "next")); self.assertIn("still being built", self.say("", "decks")); self.assertIn("more than a name", self.say("I've got a small vegetable garden at the back and I want it to go better this year"))
        self.say("My garden"); self.assertIn("Go and look", self.say("um, not sure really, it's just a garden")); self.say("", "back"); self.say("", "back")
        self.assertIn("Your deck is built: My garden. 3 things", self.built()); k = json.loads((Path(self.t.name) / "decks/my-garden.json").read_text()); self.assertEqual([(c["harm"], c["who"]) for c in k["improve"]], [(3, "now"), (2, "ask"), (1, "now")])
        self.assertIn("tomatoes", self.say("", "next")); self.assertIn("stays open", self.say("no, it didn't work, they still have black patches", "done"))
        o = self.say("no holes in any of them all week, I counted", "done", card="lettuce"); self.assertIn("2 left", o)
        self.assertIn("Open again", self.say("", "reopen")); self.assertIn("tomatoes", self.say("", "next")); self.assertIn("No open card", self.say("", "next", card="zebra")); self.assertIn("0 of 3", self.say("", "decks"))

    def test_an_answer_can_be_taken_back(self):
        self.say("", "start"); self.say("Our garden"); self.assertIn("What Is It For?", self.say("", "back")); self.assertIn("In One Line", self.say("Our kitchen")); self.assertIn("Our kitchen so far", self.say("", "show"))

    def test_a_small_model_is_understood(self):
        """24 December 2026: a phone's own model said next for every answer, and called twice for one."""
        self.assertIn("What Is It For?", self.say("a deck", "start")); self.assertIn("what is it that", self.say("get better at something")); self.say("Garden", "start"); self.say("We grow food for four people", "next", card="food"); self.say("We grow food for four people"); o = self.say("The tomatoes have black patches", "next"); self.assertIn("Where Is It?", o); self.assertEqual(o.count("Where exactly?"), 1)
        self.assertEqual(json.loads((Path(self.t.name) / "decks/building.part.txt").read_text()), ["Garden", "We grow food for four people", "The tomatoes have black patches"]); self.assertEqual(self.a.metadata["parameters"]["required"], ["words"])

    def test_an_example_is_not_an_answer(self): self.say("", "start"); self.say("Our garden"); self.say("We grow food for four people"); self.assertIn("my example", self.say("Somebody always looks for a shoe"))

    def test_what_it_is_for_can_be_said_at_once(self): self.assertIn("In One Line", self.say("my morning routine", "start"))

    def test_nothing_is_written_outside_its_own_folder(self):
        self.say("../../etc/passwd now", "start"); [self.say(w) for w in walk(random.Random(1))[1:]]; self.assertEqual({p.parent.name for p in Path(self.t.name).rglob("*") if p.is_file()}, {"decks"})

    def test_two_holders_never_see_each_other(self):
        self.say("Our garden", "start")
        with tempfile.TemporaryDirectory() as o: os.environ["RAPPLEOS_DOCS"] = o; self.assertIn("No deck yet", self.say("", "decks")); self.assertIn("What Is It For?", self.say("", "start"))

    def test_it_never_breaks_on_strange_words(self):
        for w in (None, 7, "", "\n\n", "🥚" * 900, "'; drop", {"a": 1}): self.assertIsInstance(self.a.perform(do="answer", words=w), str)
        self.assertIsInstance(self.a.perform(), str); self.assertIsInstance(self.a.perform(do="fly"), str)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_the_page_asks_the_same_and_builds_the_same(self):
        R = [random.Random(i) for i in range(60)]; talks = [walk(r) for r in R]; every = [t[:n] for t in talks for n in range(len(t) + 1)] + [t[:n] + [b] for t in talks[:12] for n in range(len(t)) for b in BAD + ["Somebody always looks for a shoe", "Rosa: reads it like a stranger"]]
        js = "const B=require(%s),q=JSON.parse(require('fs').readFileSync(0));process.stdout.write(JSON.stringify(q.map(a=>{const r=B.run(a);return[r.had,r.no||null,r.ask||null,r.deck||null]})))" % json.dumps(str(H / "builder.js"))
        got = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(every), capture_output=True, text=True, check=True).stdout)
        for a, g in zip(every, got): r = B.run(a); self.assertEqual([r["had"], r.get("no"), r.get("ask"), r.get("deck")], g, a)

    @unittest.skipUnless((H.parent / "ghost-deck/ghostdeck.py").is_file(), "not beside the Ghost Deck")
    def test_every_deck_it_builds_is_a_whole_ghost_deck(self):
        sys.path.insert(0, str(H.parent / "ghost-deck")); import ghostdeck as G
        self.assertLessEqual(set(B.SLOTS), {c["id"] for c in G.HELP})
        for i in range(60): k = G.read_(B.run(walk(random.Random(i)))["deck"]); self.assertEqual(G.wrong(k), []); G.cards(k)


if __name__ == "__main__": unittest.main()
