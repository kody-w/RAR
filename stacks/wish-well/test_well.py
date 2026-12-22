"""The Wish Well's own steps, with no network and no model: GitHub's answers are played back."""
import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import well  # noqa: E402

GOOD = '''"""Counts down to a day."""
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/days_until",
}
import datetime
try:
    from agents.basic_agent import BasicAgent
except ImportError:
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name, self.metadata = name, metadata or {}


class DaysUntil(BasicAgent):
    def perform(self, ask="", **kw):
        return "3 days"
'''


class FakeGH:
    """Answers well.gh() from a script of (first args -> reply), and keeps every call."""
    def __init__(self, replies):
        self.replies, self.calls = replies, []

    def __call__(self, *args, check=True):
        self.calls.append(args)
        for key, reply in self.replies:
            if args[:len(key)] == key:
                return reply(args) if callable(reply) else reply
        return ""


class WellTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        well.HOME = Path(self.tmp.name) / "home"
        well.WISHES = Path(self.tmp.name) / "Wishes"
        well.WISHES.mkdir()
        self._gh = well.gh

    def tearDown(self):
        well.gh = self._gh
        self.tmp.cleanup()

    def test_words_are_cleaned_as_the_phone_cleans_them(self):
        self.assertEqual(well.clean("Car ENGINE code-reader, call 555 1234!"), "car engine code reader call")
        self.assertEqual(well.clean("a b c d e f g h i j"), "a b c d e f g h")
        # the same id the phone gives (App/PipsLibrary.swift wishID: sha256 of the cleaned words, 16 hex)
        self.assertEqual(well.wish_id("Fern watering schedule"), hashlib.sha256(b"fern watering schedule").hexdigest()[:16])
        self.assertEqual(well.names("fern watering schedule"), ("wish-fern-watering-schedule", "fern_watering_schedule", "FernWateringSchedule"))

    def test_the_static_gate_keeps_rars_rules(self):
        self.assertIsNone(well.static_gate(GOOD, "DaysUntil"))
        self.assertIn("refuses", well.static_gate(GOOD + "\nimport subprocess\n", "DaysUntil"))
        self.assertIn("refuses", well.static_gate(GOOD + "\nx = eval('1')\n", "DaysUntil"))
        self.assertIn("standard library", well.static_gate(GOOD.replace("import datetime", "import requests"), "DaysUntil"))
        self.assertIn("no class", well.static_gate(GOOD, "Other"))
        self.assertIn("manifest", well.static_gate(GOOD.replace("rapp-agent/1.0", "x"), "DaysUntil"))
        self.assertIn("parse", well.static_gate("def (:", "X"))
        self.assertIsNone(well.static_gate(GOOD + "\nimport re\nWORD = re.compile(r'\\w+')\n", "DaysUntil"), "re.compile is not compile()")
        self.assertIn("refuses", well.static_gate(GOOD + "\ncode = compile('1', 'x', 'eval')\n", "DaysUntil"))

    def test_a_models_answer_is_read_even_in_a_fence(self):
        self.assertEqual(well.json_in('```json\n{"a": 1}\n```'), {"a": 1})
        self.assertEqual(well.json_in('Here: {"a": {"b": 2}} done'), {"a": {"b": 2}})

    def test_a_wish_from_the_phone_becomes_one_issue(self):
        (well.WISHES / "x.json").write_text(json.dumps({"schema": "rapp-wish/1", "id": "x", "want": "Fern watering schedule 42", "at": 1}))
        (well.WISHES / "bad.json").write_text(json.dumps({"schema": "other", "want": "nope"}))
        fake = FakeGH([(("issue", "list"), "[]"), (("issue", "create"), "https://github.com/kody-w/RAR/issues/77\n")])
        well.gh = fake
        state = {"wishes": {}}
        self.assertEqual(well.intake(state), ["fern watering schedule"])
        w = state["wishes"][well.wish_id("fern watering schedule")]
        self.assertEqual((w["issue"], w["status"], w["tries"]), (77, "filed", 0))
        self.assertTrue((well.WISHES / "filed/x.json").exists() and (well.WISHES / "refused/bad.json").exists())
        created = [c for c in fake.calls if c[:2] == ("issue", "create")]
        self.assertEqual(len(created), 1)
        self.assertIn("wish: fern watering schedule", created[0])
        # the same wish again is not filed twice
        (well.WISHES / "y.json").write_text(json.dumps({"schema": "rapp-wish/1", "want": "fern watering schedule"}))
        self.assertEqual(well.intake(state), [])

    def test_a_wish_is_not_lost_when_github_is_away(self):
        (well.WISHES / "x.json").write_text(json.dumps({"schema": "rapp-wish/1", "want": "fern watering schedule"}))
        def away(*a, check=True): raise RuntimeError("offline")
        well.gh = away
        state = {"wishes": {}}
        well.turn(state)   # says so, and does not stop the well
        self.assertTrue((well.WISHES / "x.json").exists()); self.assertEqual(state["wishes"], {})
        well.gh = FakeGH([(("issue", "list"), "[]"), (("issue", "create"), "https://github.com/kody-w/RAR/issues/78\n")])
        well.intake(state)
        self.assertEqual([w["issue"] for w in state["wishes"].values()], [78])
        self.assertTrue((well.WISHES / "filed/x.json").exists())

    def test_a_retry_mends_the_last_file_against_the_same_test(self):
        prompts, asks = [], [{"say": "s%d" % i, "must": "m"} for i in range(5)]
        def model(prompt, timeout=0):
            prompts.append(prompt)
            if "Write the test" in prompt: return json.dumps({"asks": asks})
            return json.dumps({"display_name": "D", "purpose": "P.", "agent_code": "import subprocess  # {braces}"})
        real, well.ask_model, well.gh = well.ask_model, model, FakeGH([])
        self.addCleanup(setattr, well, "ask_model", real)
        state = {"wishes": {"a": {"want": "days until", "issue": 1, "status": "filed", "tries": 0, "reasons": []}}}
        self.assertFalse(well.build(state, "a")); self.assertFalse(well.build(state, "a"))
        w = state["wishes"]["a"]
        self.assertEqual((w["asks"], w["tries"], w["status"]), (asks, 2, "retry"))
        self.assertEqual(sum("Write the test" in p for p in prompts), 1, "the test is written once")
        self.assertNotIn("s0", prompts[1], "the builder does not see the test")
        self.assertIn("import subprocess  # {braces}", prompts[2]); self.assertIn("RAR refuses", prompts[2])

    def test_a_moment_offline_does_not_cost_a_try(self):
        def away(prompt, timeout=0): raise RuntimeError("model: offline")
        real, well.ask_model, well.gh = well.ask_model, away, FakeGH([])
        self.addCleanup(setattr, well, "ask_model", real)
        state = {"wishes": {"a": {"want": "days until", "issue": 1, "status": "filed", "tries": 0, "reasons": []}}}
        for _ in range(9): well.build(state, "a")
        w = state["wishes"]["a"]
        self.assertEqual((w["tries"], w["status"], w["reasons"]), (0, "retry", []))
        well.build(state, "a"); self.assertEqual(w["status"], "stuck")

    def test_the_builder_hears_exactly_what_failed(self):
        d = well.HOME / "ghost/x"; d.mkdir(parents=True)
        (d / "talk-02.json").write_text(json.dumps({"case": {"say": "cups?", "must": "240"}, "answer": "about 9", "turns": [{}, {"calls": [{"result": "9"}]}]}))
        said = well.failing("x", ["1 ACCEPT - ok\n2 REJECT - wrong\nACCEPTED: 1 of 2", "2 REJECT - it is 240"])
        for part in ("cups?", "240", "about 9", "wrong / it is 240"): self.assertIn(part, said)
        self.assertNotIn("ok", said.split("The judges:")[1])

    def test_the_healer_carries_wishes_and_notices_a_stopped_well(self):
        import heal
        home = Path(self.tmp.name) / "h"; phone = home / "Library/Mobile Documents/iCloud~com~airaptr~raptr/Documents/Wishes"
        phone.mkdir(parents=True); (home / ".wish-well/inbox").mkdir(parents=True)
        (phone / "a.json").write_text('{"schema": "rapp-wish/1", "want": "x"}')
        out = heal.main({"home": str(home)})
        self.assertEqual(out["did"], ["carried a wish from the phone"]); self.assertIn("never turned", out["issues"][0])
        self.assertTrue((home / ".wish-well/inbox/a.json").exists() and (phone / "filed/a.json").exists() and not (phone / "a.json").exists())
        (home / ".wish-well/heartbeat").write_text("1")
        (home / ".wish-well/state.json").write_text(json.dumps({"wishes": {"a": {"want": "x", "issue": 5, "status": "stuck"}}}))
        self.assertEqual(heal.main({"home": str(home)}), {"issues": ["wish #5 waits for a person: x"], "did": []})
        self.assertIn("4 hours", heal.main({"home": str(home)}, now=os.stat(home / ".wish-well/heartbeat").st_mtime + 4 * 3600 + 5)["issues"][0])

    def test_hot_holds_when_the_same_program_ran_however_often(self):
        kept, hot = Path(self.tmp.name) / "k", Path(self.tmp.name) / "hh"; kept.mkdir(); hot.mkdir()
        for n, (a, b, err) in enumerate([(["X"], ["X", "X"], ""), (["X"], [], ""), (["X"], ["X"], "stopped")], 1):
            (kept / ("talk-%02d.json" % n)).write_text(json.dumps({"case": {"say": "ask %d" % n}, "steps": a}))
            (hot / ("talk-%02d.json" % n)).write_text(json.dumps({"steps": b, "error": err}))
        self.assertEqual(well.hot_breaks(kept, hot), ["ask 2", "ask 3"])

    def test_a_stack_is_written_with_its_fingerprints(self):
        work = Path(self.tmp.name) / "work"
        made = {"display_name": "Fern Care", "purpose": "Waters ferns on a schedule.", "agent_code": GOOD}
        stack, agent = well.write_stack(work, "fern watering schedule", made)
        pack = json.loads((stack / "pack.json").read_text())
        self.assertEqual(pack["name"], "wish-fern-watering-schedule")
        self.assertEqual(pack["install"], {"type": "agent_pack", "agents": ["fern_watering_schedule_agent.py"], "destination": "agents/"})
        self.assertEqual(pack["maturity"], "staging")
        self.assertEqual(pack["files"][agent.name]["sha256"], hashlib.sha256(agent.read_bytes()).hexdigest())

    def _land(self, pr):
        merged = []
        well.gh = FakeGH([(("pr", "view"), json.dumps(pr)), (("pr", "merge"), lambda a: merged.append(a) or "")])
        state = {"wishes": {"a": {"want": "fern", "issue": 1, "pr": 9, "head": "abc", "status": "proposed", "tries": 1, "reasons": []}}}
        well.land(state)
        return state["wishes"]["a"], merged

    def test_a_green_pr_merges_itself_and_nothing_else_does(self):
        ok = {"state": "OPEN", "headRefOid": "abc", "mergeable": "MERGEABLE",
              "statusCheckRollup": [{"name": "smoke", "status": "COMPLETED", "conclusion": "SUCCESS"}, {"name": "notary", "status": "COMPLETED", "conclusion": "SKIPPED"}]}
        w, merged = self._land(ok)
        self.assertEqual(w["status"], "landed", "done only once it works as RAR serves it")
        self.assertIn("--match-head-commit", merged[0]); self.assertIn("abc", merged[0])
        w, merged = self._land(dict(ok, statusCheckRollup=[{"name": "smoke", "status": "IN_PROGRESS"}]))
        self.assertEqual((w["status"], merged), ("proposed", []))
        w, merged = self._land(dict(ok, statusCheckRollup=[{"name": "smoke", "status": "COMPLETED", "conclusion": "FAILURE"}]))
        self.assertEqual((w["status"], merged), ("retry", [])); self.assertIn("smoke", w["reasons"][-1])
        w, merged = self._land(dict(ok, statusCheckRollup=[]))
        self.assertEqual((w["status"], merged), ("proposed", []))
        w, merged = self._land(dict(ok, headRefOid="someone-elses"))
        self.assertEqual((w["status"], merged), ("stuck", []), "only the proven commit merges")
        w, merged = self._land(dict(ok, state="CLOSED"))
        self.assertEqual((w["status"], merged), ("stuck", []))

    # ---- live
    def _live(self, server, agent=b"proven", listed=None, landed=0, now=10**6, w=None, there=True):
        """One look at a wish whose plugin on main is `server`. Returns the wish and what was asked of GitHub."""
        (well.HOME / "tries").mkdir(parents=True, exist_ok=True)
        (well.HOME / "tries/a.py").write_bytes(agent)
        sha = listed or hashlib.sha256(agent).hexdigest()
        files = {"server.py": server, "rar.json": json.dumps({"agents": {"x_agent.py": sha}})}
        def git(cwd, *args, check=True):
            if args[0] == "ls-tree":
                return "\n".join("tools/plugins/wish-x/" + f for f in files) if there else ""
            return files[args[1].rsplit("/", 1)[1]] if args[0] == "show" else ""
        w = w or {"want": "x", "status": "landed", "issue": 7, "pr": 8, "reasons": [], "tries": 1, "landed": landed,
                  "asks": [{"say": "hello", "must": ""}]}
        fake = FakeGH([(("pr", "revert"), "https://x/pull/9\n")])
        real, well.git, well.gh = well.git, git, fake
        try:
            well.live({"wishes": {"a": w}}, now=now)
        finally:
            well.git = real
        return w, [c[:2] for c in fake.calls]

    LIST = "import sys, json, os\nif sys.argv[1] == '--list':\n    print(json.dumps({'tools': [{'name': 'X'}]})); sys.exit()\n"

    def test_a_wish_is_done_only_when_its_plugin_answers(self):
        w, calls = self._live(self.LIST + "print('hi')")
        self.assertEqual((w["status"], calls), ("done", []))

    def test_right_after_a_merge_it_waits_for_rars_ci(self):
        w, calls = self._live("", there=False, landed=10**6 - 60)
        self.assertEqual((w["status"], calls, w.get("faults")), ("landed", [], None))
        w, _ = self._live("", there=False, landed=0)
        self.assertEqual((w["status"], w["faults"]), ("landed", 1))

    def test_an_agent_that_fails_twice_is_reopened_and_its_undo_is_only_written(self):
        bad = self.LIST + "sys.exit(1)"
        w, calls = self._live(bad)
        self.assertEqual((w["status"], w["faults"], calls), ("landed", 1, []), "one bad look says nothing yet")
        w, calls = self._live(bad, w=w)
        self.assertEqual((w["status"], calls), ("broken", [("issue", "reopen"), ("pr", "revert")]))
        w, calls = self._live(bad, w=w, now=10**6 + well.DAY)
        self.assertEqual((w["status"], calls), ("broken", []), "said once, never merged by itself")
        w, calls = self._live(self.LIST + "print('hi')", w=w, now=10**6 + 2 * well.DAY)
        self.assertEqual((w["status"], calls), ("done", [("issue", "close")]))

    def test_a_plugin_that_does_not_load_is_not_the_agents_fault(self):
        w, _ = self._live("import sys; sys.exit(1)")
        w, calls = self._live("import sys; sys.exit(1)", w=w)
        self.assertEqual((w["status"], calls), ("broken", [("issue", "reopen")]))

    def test_an_agent_that_hangs_is_a_fault_and_stops_nobody(self):
        real, well.ANSWER = well.ANSWER, 1
        try:
            w, _ = self._live(self.LIST + "import time; time.sleep(30)")
        finally:
            well.ANSWER = real
        self.assertEqual((w["status"], w["faults"]), ("landed", 1))

    def test_a_done_wish_is_looked_at_once_a_day(self):
        w, _ = self._live(self.LIST + "print('hi')")
        w, _ = self._live("import sys; sys.exit(1)", w=w, now=10**6 + 60)
        self.assertFalse(w["faults"])
        w, _ = self._live("import sys; sys.exit(1)", w=w, now=10**6 + well.DAY)
        self.assertEqual(w["faults"], 1)

    def test_a_file_a_person_changed_is_never_run(self):
        w, calls = self._live("raise SystemExit(1)", listed="0" * 64)
        self.assertEqual((w["status"], calls), ("done", []))


if __name__ == "__main__":
    unittest.main()
