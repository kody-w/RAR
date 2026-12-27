---
name: "rar-kody-w-buzzsaw"
description: "Set up a buzzsaw: an adversarial build-and-verify loop. Generates the seed prompt, the disjoint region split for parallel builders, the harsh critic brief, and an acceptance-gate skeleton. Actions: seed, critic, plan, gate, rules."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/buzzsaw", "rar_sha256": "129844ca5eb340374f8104d99d08d3bf86217133accc6e5b7dd8566b9b76708e", "source_kind": "rar-agent", "source_commit": "9c62ece3461538f02231dded5b30fc5e35804d28", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["buzzsaw", "verification", "adversarial", "testing", "determinism", "ark"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/buzzsaw`. The original RAPP
agent is preserved byte-for-byte in `buzzsaw_agent.py` and in the RCI capsule.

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
