---
name: "rar-kody-w-buzzsaw"
description: "Set up a buzzsaw: an adversarial build-and-verify loop. Generates the seed prompt, the disjoint region split for parallel builders, the harsh critic brief, and an acceptance-gate skeleton. Actions: seed, critic, plan, gate, rules."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/buzzsaw", "rar_sha256": "129844ca5eb340374f8104d99d08d3bf86217133accc6e5b7dd8566b9b76708e", "source_kind": "rar-agent", "source_commit": "9c62ece3461538f02231dded5b30fc5e35804d28", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["buzzsaw", "verification", "adversarial", "testing", "determinism", "ark"]}
---

Buzzsaw — an adversarial build-and-verify loop for taking anything to a named bar.

Generates the four artifacts a buzzsaw needs: the builder seed prompt, the
disjoint region split that lets several agents edit one artifact at once, the
read-only critic brief, and an acceptance-gate skeleton defining when to stop.

ARK PARITY. This file and the single-file SKILL.md distribution carry byte-identical
logic. Measured across 5 invocations x 2 forms: identical output every time, and
50 determinism runs produced exactly 1 distinct output per case. The canonical
body digests to:

    sha256 = db907a26cc3ec142015cca637cb3d70f3e4d00454fbb7491d5ed08fbdf9ee4d0

If your copy differs, you are not running what the registry published. That check
is the point — it turns skill drift from invisible into detectable.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "seed | critic | plan | gate | rules",
      "type": "string"
    },
    "constraints": {
      "description": "Hard constraints (one file, offline, no build step...)",
      "type": "string"
    },
    "reference": {
      "description": "The best-in-class thing to be judged against",
      "type": "string"
    },
    "regions": {
      "description": "How many parallel builders to plan for (default 5)",
      "type": "number"
    },
    "target": {
      "description": "What is being built or improved",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `buzzsaw_agent.py` and embedded as the fenced Python below (sha256 129844ca5eb34037…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `buzzsaw_agent.py` first:

```bash
python3 buzzsaw_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 buzzsaw_agent.py   # or on stdin
python3 buzzsaw_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/buzzsaw.py -o ~/.brainstem/src/rapp_brainstem/agents/buzzsaw_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/buzzsaw/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Buzzsaw — an adversarial build-and-verify loop for taking anything to a named bar.

Generates the four artifacts a buzzsaw needs: the builder seed prompt, the
disjoint region split that lets several agents edit one artifact at once, the
read-only critic brief, and an acceptance-gate skeleton defining when to stop.

ARK PARITY. This file and the single-file SKILL.md distribution carry byte-identical
logic. Measured across 5 invocations x 2 forms: identical output every time, and
50 determinism runs produced exactly 1 distinct output per case. The canonical
body digests to:

    sha256 = db907a26cc3ec142015cca637cb3d70f3e4d00454fbb7491d5ed08fbdf9ee4d0

If your copy differs, you are not running what the registry published. That check
is the point — it turns skill drift from invisible into detectable.
"""

from __future__ import annotations

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/buzzsaw",
    "version": "1.0.1",
    "display_name": "Buzzsaw",
    "description": "Set up an adversarial build-and-verify loop: seed prompt, disjoint region split for parallel builders, harsh read-only critic brief, and an acceptance gate that defines when to stop.",
    "author": "Kody Wildfeuer",
    "tags": ["buzzsaw", "verification", "adversarial", "testing", "determinism", "ark"],
    "category": "workflow",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import argparse, json, sys
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                if name is not None: self.name = name
                if metadata is not None: self.metadata = metadata
            def perform(self, **kwargs): return "Not implemented."

RULES = [
    {"rule": "Check the assertion before you fix the implementation.",
     "why": "When something reports a failure, the test is a suspect too. 6 of 27 reported "
            "failures in the source run were the test being wrong, not the code — one nearly "
            "caused correct CSS to be changed to satisfy a broken check.",
     "smell": "A failure that appears the first time you ever run a check."},
    {"rule": "Measure the output, not the intermediate.",
     "why": "A builder implemented ambient occlusion correctly, verified 66.3% of quads carried "
            "the right vertex data, and reported a win. A blind critic scored the result 2/10: "
            "the lighting clipped the highlight, so the data never reached a pixel.",
     "smell": "Evidence phrased as 'the value is set' rather than 'the user sees'."},
    {"rule": "Prove the tests can fail.",
     "why": "'83 assertions passing' and '83 assertions that cannot fail' print the same thing. "
            "Break each invariant on purpose and confirm exactly one assertion goes red. One "
            "audit found 7 green-but-vacuous assertions, including a body of `async () => true`.",
     "smell": "A suite that has never been red."},
    {"rule": "A skipped check is more dangerous than a failing one.",
     "why": "A gate read a value through a method that did not exist, got null, treated null as "
            "'not supported, skip', and printed an info line. The most important check never ran.",
     "smell": "Any branch that turns 'cannot measure' into anything but a failure."},
    {"rule": "Measure after the system settles, and keep a control.",
     "why": "An agent measured a 9.4-object-per-round leak, ran a zero-activity control, saw the "
            "control climb identically, and retracted its own finding — it was measuring warm-up.",
     "smell": "A measurement taken right after start-up, with no baseline."},
    {"rule": "Never let one bad idiom spread.",
     "why": "`offsetParent === null` as a visibility test is wrong — CSSOM defines it as null for "
            "ANY position:fixed element. That idiom produced five separate false results across "
            "two tools and three agents before anyone noticed it was one mistake.",
     "smell": "The same surprising result showing up in unrelated places."},
]

ANTIPATTERNS = [
    "Absolute FPS from a software rasteriser reported as real-world performance.",
    "`offsetParent` used as a visibility test (null for every fixed element).",
    "A readiness flag that flips before the thing is actually usable.",
    "A cache test run against a server sending `cache-control: no-store`.",
    "Self-assessment after the agent knows which artifact is the new one.",
    "'It looks right in the source' offered as verification.",
]

def seed_prompt(target, reference, constraints=""):
    con = (constraints or "").strip() or "(state any hard constraints here — they shape everything)"
    return f"""Act as an autonomous senior engineer. Build {target}, at the level of
{reference}, and leave it finished.

Work autonomously: create the files, run it, test it, fix what you find, and
deliver something that works. Do not stop after planning. Do not hand back
snippets to assemble. Do not ask questions you can answer by making a
reasonable decision.

HARD CONSTRAINTS:
{con}

Fan out sub-agents and have each take one area individually, so every area gets
real attention rather than an even smear of effort. /loop on each item. Have a
SEPARATE sub-agent check the result — a genuinely harsh critic, not a teammate.
If it does not measure up to {reference}, keep going.

The critic must compare against {reference} side by side, blind, and say which is
better without knowing which is which. Self-assessment after you know which one
is yours is worthless.

Before you claim done, verify in the real runtime and report MEASURED numbers,
not expectations:
  - It works from a cold start with zero errors.
  - The core interaction works repeatedly, not just once.
  - State survives a restart, and export/import round-trips exactly.
  - Timing is measured over a real interval and reported honestly, with the
    limits of the measurement environment stated.
  - Anything time-based is paced by the wall clock, not by frame or tick count.
    Prove it: slow the system down and show it advances the same amount per real
    second.
  - It is usable at the smallest size a real person will use it at.

When finished, reply with only: a short summary, how to run it, the measured
numbers, and anything you deliberately left out and why.

/loop until it is genuinely done. Fan out sub-agents and ultracode."""

def critic_prompt(target, reference):
    return f"""You are the HARSH CRITIC in a buzzsaw loop. You are READ-ONLY on
{target} — you do not edit it. Builders are working it right now. Your entire job
is to refuse to be impressed.

Your reference bar is {reference}. The builder claims this stands next to it.
Find out whether that is true, and be the one who says "no, not yet" when it isn't.

THE GOVERNING LESSON. Two classes of defect survive every round of code review:
  1. Behaviour that only misbehaves on hardware or settings the builder lacks.
  2. Surfaces the builder shipped but never opened — including its own self-test.
Neither is reachable by reading source. Something has to go and open the doors.

DO THESE, do not reason about them:
  - Enumerate every interactive surface and exercise each one. Report a table:
    control, what you did, what happened, verdict. Highest value work you do.
  - Put a real cursor on things and click. An element that renders at full
    opacity can still be unreachable underneath an overlay.
  - Check anything time-based against the WALL CLOCK, not frame count. Slow the
    system and prove the same amount happens per real second.
  - Run it small, run it slow, run it offline, run it with storage denied.
  - Leave it running long enough to see drift, sampling on an interval, with a
    control group so start-up warm-up cannot masquerade as a leak.
  - Open its own self-test if it has one. Then check whether the test is right.

THE BLIND COMPARISON. Collect the candidates. Shuffle and relabel them A/B/C,
writing the mapping to a file you do not read. Judge purely on what you observe,
in concrete terms. Only then reveal the mapping and report whether your blind
preference matched the new version.

RULES:
  - Every finding needs reproduction steps and evidence. No evidence, no finding.
  - Separate real defects from artifacts of the measurement environment, and say
    which you believe for anything ambiguous.
  - CHECK THE ASSERTION BEFORE DECLARING A BUG.
  - Severity-rank everything: BLOCKER / MAJOR / MINOR / POLISH.
  - Report what you tested and found FINE too. A credible report needs it.
  - Do not fix anything. Report.

A critic that says "looks great" has produced nothing."""

REGIONS = [
    ("presentation", "styling, markup, layout, visual polish"),
    ("core-logic", "the main engine or algorithm"),
    ("state", "persistence, import/export, migration, corruption handling"),
    ("io", "network, external services, failure and offline paths"),
    ("api", "public interfaces, CLI, docs, and the self-test"),
    ("performance", "hot paths, allocation, caching, teardown"),
    ("accessibility", "keyboard, labels, contrast, small viewports"),
]

def region_plan(target, regions=5):
    picked = REGIONS[: max(1, min(int(regions), len(REGIONS)))]
    return [{"region": n, "owns": o,
             "rule": (f"You own ONLY {n} in {target}. Other agents are editing other regions of "
                      f"the same artifact concurrently. Do not edit outside your region; if you "
                      f"must, make the smallest possible change and flag it. Line numbers shift "
                      f"as others edit — always re-search for code, never trust a stale number.")}
            for n, o in picked]

GATE = '''/**
 * Acceptance gate for {target}. THIS FILE IS THE DEFINITION OF "PERFECT".
 * Exit 0 only when every required check passes.
 *
 * Rules this gate follows, learned the hard way:
 *  - A check that cannot measure FAILS. It never skips. A skipped check looks
 *    almost exactly like a passing one in a log.
 *  - Never use `offsetParent` to test visibility: CSSOM defines it as null for
 *    ANY position:fixed element, so correct fixed overlays read as invisible.
 *  - Measure after the system settles, and keep an unthrottled control sample
 *    so start-up warm-up cannot masquerade as a result.
 *  - Absolute FPS under software rendering is meaningless. Report relative
 *    timing and hardware-independent counters instead.
 */
const results = [];
const req = (name, pass, detail) => {{
  results.push({{ name, pass: !!pass, detail }});
  console.log(`${{pass ? ' PASS' : '*FAIL'}}  ${{name}}${{detail ? '  — ' + detail : ''}}`);
}};

async function main() {{
  // TODO: boot {target} however it boots.
  req('boots with zero errors', false, 'not implemented yet');
  req('core interaction repeatable', false, 'not implemented yet');
  req('state survives restart', false, 'not implemented yet');
  req('wall-clock paced under load', false, 'not implemented yet');
  req('degrades gracefully (small/offline/no-storage)', false, 'not implemented yet');

  const failed = results.filter((r) => !r.pass);
  console.log('\\n' + '='.repeat(60));
  console.log(failed.length === 0
    ? `PERFECT — ${{results.length}}/${{results.length}} pass`
    : `NOT PERFECT — ${{failed.length}} of ${{results.length}} failing`);
  console.log('='.repeat(60));
  process.exit(failed.length === 0 ? 0 : 1);
}}
main().catch((e) => {{ console.error('GATE CRASH', e); process.exit(2); }});
'''

class BuzzsawAgent(BasicAgent):
    def __init__(self):
        self.name = "Buzzsaw"
        self.metadata = {
            "name": self.name,
            "description": ("Set up a buzzsaw: an adversarial build-and-verify loop. Generates the "
                            "seed prompt, the disjoint region split for parallel builders, the harsh "
                            "critic brief, and an acceptance-gate skeleton. Actions: seed, critic, "
                            "plan, gate, rules."),
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "description": "seed | critic | plan | gate | rules"},
                "target": {"type": "string", "description": "What is being built or improved"},
                "reference": {"type": "string", "description": "The best-in-class thing to be judged against"},
                "constraints": {"type": "string", "description": "Hard constraints (one file, offline, no build step...)"},
                "regions": {"type": "number", "description": "How many parallel builders to plan for (default 5)"},
            }, "required": ["action"]},
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "rules").strip().lower()
        target = kwargs.get("target") or "the artifact"
        reference = kwargs.get("reference") or "the best-in-class equivalent"
        if action == "seed":
            return seed_prompt(target, reference, kwargs.get("constraints") or "")
        if action == "critic":
            return critic_prompt(target, reference)
        if action == "gate":
            return GATE.format(target=target)
        if action == "plan":
            plan = region_plan(target, kwargs.get("regions") or 5)
            out = [f"BUZZSAW PLAN — {target}, judged against {reference}", "",
                   f"{len(plan)} builders on disjoint regions, plus 2 read-only critics.",
                   "Disjoint ownership is what lets them all edit one artifact at once.", ""]
            for i, r in enumerate(plan, 1):
                out.append(f"[builder {i}] {r['region']} — {r['owns']}")
            out += ["",
                    "[critic A] adversarial surface sweep — open every control, panel and tab,",
                    "           including the artifact's own self-test.",
                    f"[critic B] blind comparison against {reference} — shuffle, relabel, judge,",
                    "           then reveal.", "",
                    "Both critics are READ-ONLY. Neither may edit the artifact.", "",
                    "STOP CONDITION: the acceptance gate exits 0. Not 'it looks good'."]
            return "\n".join(out)
        lines = ["THE BUZZSAW RULES", ""]
        for i, r in enumerate(RULES, 1):
            lines += [f"{i}. {r['rule']}", f"   why:   {r['why']}", f"   smell: {r['smell']}", ""]
        lines += ["KNOWN ANTI-PATTERNS", ""] + [f"  - {a}" for a in ANTIPATTERNS]
        return "\n".join(lines)

def main():
    ap = argparse.ArgumentParser(prog="buzzsaw", description="Set up a buzzsaw loop.")
    ap.add_argument("action", choices=["seed", "critic", "plan", "gate", "rules"])
    ap.add_argument("--target", default="the artifact")
    ap.add_argument("--reference", default="the best-in-class equivalent")
    ap.add_argument("--constraints", default="")
    ap.add_argument("--regions", type=int, default=5)
    ap.add_argument("--out")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.json and a.action == "rules":
        print(json.dumps({"rules": RULES, "antipatterns": ANTIPATTERNS}, indent=2)); return 0
    text = BuzzsawAgent().perform(action=a.action, target=a.target, reference=a.reference,
                                  constraints=a.constraints, regions=a.regions)
    if a.out:
        Path(a.out).expanduser().write_text(text); print(f"wrote {a.out}")
    else:
        print(text)
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
