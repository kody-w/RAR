"""Game-used cards: a frozen brainstem. Mint a game-used card for each hidden scenario that caught a real bug:
the commit it failed on, the commit that fixed it, the review finding behind it, and how many climber
candidates it stopped. One format: .card.html, readable as static text. Only retired scenarios may be
published: a live hidden scenario must never be shown where a climber could read it.

Inject this one file into a Brainstem and ask for its brief: it holds the whole starting prompt, the evidence the idea stands on, the stages with a done-check each, and the guardrails. 'advance' marks a stage done only when its check passes.

Made by qqdrill brainstem/moonshots_build.py from the 2026-12-13 vault climb.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/game_used_scenario_cards_agent",
    "version": "1.0.0",
    "display_name": "GameUsedScenarioCards",
    "description": "Frozen brainstem for minting RAR .card.html cards from retired hidden scenarios that caught real bugs, each provable by its fail and pass commits.",
    "author": "kody-w",
    "tags": [
        "qqdrill",
        "rar-cards",
        "game-used",
        "provenance",
        "collectibles"
    ],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}

SPEC = {
 "slug": "game_used_scenario_cards",
 "display": "GameUsedScenarioCards",
 "title": "Game-used cards",
 "description": "Frozen brainstem for minting RAR .card.html cards from retired hidden scenarios that caught real bugs, each provable by its fail and pass commits.",
 "tags": [
  "qqdrill",
  "rar-cards",
  "game-used",
  "provenance",
  "collectibles"
 ],
 "mission": "Mint a game-used card for each hidden scenario that caught a real bug: the commit it failed on, the commit that fixed it, the review finding behind it, and how many climber candidates it stopped. One format: .card.html, readable as static text. Only retired scenarios may be published: a live hidden scenario must never be shown where a climber could read it.",
 "evidence": [
  "~/src/climb-bench-vault/records/vault-mirror-2026-12-13/commits.bundle: both sides of every scenario (round4a ... round6b; ref3 ... ref5)",
  "~/src/climb-bench-vault/records/vault-mirror-2026-12-13/c*-REVIEW-*.md: the findings behind the scenarios",
  "~/.claude/projects/-Users-kw/memory/rar-cards-brand.md and card-html-one-format.md: the card rules"
 ],
 "stages": [
  {
   "name": "retire",
   "do": "With the owner, choose scenarios to retire from the live bench (or a bench version no climber will see again) and list them.",
   "check": "test -s ~/.climb-fleet/moonshots/retired.json"
  },
  {
   "name": "mint",
   "do": "One .card.html per retired scenario with its provenance (commits, finding, candidates stopped), each fact checkable.",
   "check": "[ $(ls ~/.climb-fleet/moonshots/cards/*.card.html 2>/dev/null | wc -l) -ge 3 ]"
  }
 ],
 "done": "At least three cards whose every fact re-checks against the bundle and journals.",
 "needs": [
  [
   "qqdrill branch climb/one-product checked out",
   "git -C ~/src/qqdrill rev-parse --abbrev-ref HEAD | grep -qx climb/one-product"
  ],
  [
   "ClimbLoop controller answers",
   "python3 -I ~/src/qqdrill/brainstem/climb_loop_agent.py ledger | grep -q encoded"
  ],
  [
   "accountability (acct) installed",
   "command -v acct"
  ]
 ],
 "guards": [
  "Never merge, never tag, never push to any main branch; draft PRs only, and the owner decides every merge.",
  "Climbers run sandboxed (qqdrill-sandbox) with no GitHub token; hidden benches and references stay unreadable to them.",
  "Only the owner-approved models (claude-opus-5.5 or gemini-4-neon) climb, review or draft.",
  "Never use ports 7071, 18790 or 7181.",
  "Every claim in a report names its evidence (a commit, path, count or command output); record an acct contract first.",
  "Never ask for, read or store a vault chant or card QR link."
 ]
}

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # run on its own
    BasicAgent = object

import datetime
import json
import os
import subprocess
import sys
from pathlib import Path

PROGRESS = Path(os.path.expanduser("~/.climb-fleet/moonshots")) / (SPEC["slug"] + ".json")


def _run(cmd, timeout=600):
    """A done-check: a shell command whose exit 0 means done. Returns (ok, last lines of its output)."""
    try:
        r = subprocess.run(["/bin/bash", "-c", cmd], capture_output=True, text=True, timeout=timeout)
        out = (r.stdout + r.stderr).strip().splitlines()
        return r.returncode == 0, "\n".join(out[-4:])
    except subprocess.TimeoutExpired:
        return False, f"timed out after {timeout} s"
    except OSError as e:
        return False, str(e)


def _progress():
    try:
        return json.loads(PROGRESS.read_text())
    except (OSError, ValueError):
        return {"done": {}}


class GameUsedScenarioCardsAgent(BasicAgent):
    def __init__(self):
        self.name = SPEC["display"]
        self.metadata = {
            "name": self.name,
            "description": ("Frozen brainstem for: " + SPEC["title"] + ". 'brief' gives the full starting prompt; "
                            "'preflight' checks the tools and records it needs; 'stages' lists the plan with each "
                            "done-check; 'check' runs every done-check; 'advance' marks a stage done only if its check "
                            "passes; 'contract' prints the accountability contract to record first; 'status' shows progress."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["brief", "preflight", "stages", "check", "advance", "contract", "status"]},
                    "stage": {"type": "string", "description": "stage name, for advance"},
                },
                "required": ["action"],
            },
        }
        if BasicAgent is not object:
            super().__init__(self.name, self.metadata)

    def perform(self, **kw) -> str:
        action = kw.get("action") or "brief"
        try:
            return getattr(self, "_" + action)(**kw) if action in self.metadata["parameters"]["properties"]["action"]["enum"] \
                else f"unknown action {action!r}; use one of {self.metadata['parameters']['properties']['action']['enum']}"
        except Exception as e:  # a frozen brainstem never crashes its host
            return f"{SPEC['display']}: {action} failed: {type(e).__name__}: {e}"

    def _next(self):
        done = _progress()["done"]
        return next((s for s in SPEC["stages"] if s["name"] not in done), None)

    def _brief(self, **_):
        nxt = self._next()
        lines = [f"# {SPEC['title']}", "", SPEC["mission"], "", "## Why this is possible now (check each before relying on it)"]
        lines += [f"- {e}" for e in SPEC["evidence"]]
        lines += ["", "## Stages (a stage is done only when its check exits 0)"]
        for i, s in enumerate(SPEC["stages"], 1):
            lines += [f"{i}. **{s['name']}**: {s['do']}", f"   done-check: `{s['check']}`"]
        lines += ["", f"## Done when", SPEC["done"], "", "## Guardrails"] + [f"- {g}" for g in SPEC["guards"]]
        lines += ["", "## Start here", "1. Run this agent with action=preflight and fix anything missing.",
                  "2. Record the contract (action=contract) before any work.",
                  f"3. Work on the next stage: {nxt['name'] + ' - ' + nxt['do'] if nxt else 'none: every stage is done'}",
                  "4. When you believe it is done, call action=advance with that stage; it is refused unless the check passes."]
        return "\n".join(lines)

    def _preflight(self, **_):
        rows = [(what, *_run(cmd, timeout=120)) for what, cmd in SPEC["needs"]]
        return "\n".join(f"{'ok ' if ok else 'MISSING'} {what}" + ("" if ok else f"  ({out or 'no output'})")
                         for what, ok, out in rows)

    def _stages(self, **_):
        done = _progress()["done"]
        return "\n".join(f"{'[x]' if s['name'] in done else '[ ]'} {s['name']}: {s['do']}\n    check: {s['check']}"
                         for s in SPEC["stages"])

    def _check(self, **_):
        out = []
        for s in SPEC["stages"]:
            ok, text = _run(s["check"])
            out.append(f"{'PASS' if ok else 'FAIL'} {s['name']}" + (f"\n    {text}" if text else ""))
        return "\n".join(out)

    def _advance(self, stage=None, **_):
        s = next((x for x in SPEC["stages"] if x["name"] == stage), None)
        if s is None:
            return f"refused: no stage {stage!r}; stages are {[x['name'] for x in SPEC['stages']]}"
        ok, text = _run(s["check"])
        if not ok:
            return f"refused: stage {stage} is not done; its check failed:\n    {s['check']}\n    {text or 'no output'}"
        p = _progress()
        p["done"][stage] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "evidence": text}
        PROGRESS.parent.mkdir(parents=True, exist_ok=True)
        PROGRESS.write_text(json.dumps(p, indent=1))
        nxt = self._next()
        return f"stage {stage} done (evidence: {text or 'check exited 0'}). Next: {nxt['name'] if nxt else 'nothing: all stages done'}"

    def _contract(self, **_):
        checks = " ".join("--check " + json.dumps(s["check"]) for s in SPEC["stages"])
        return (f"acct contract --ask {json.dumps(SPEC['title'])} --done {json.dumps(SPEC['done'])} {checks}")

    def _status(self, **_):
        done = _progress()["done"]
        return "\n".join(f"{s['name']}: " + (f"done {done[s['name']]['at']}" if s["name"] in done else "not done")
                         for s in SPEC["stages"])


if __name__ == "__main__":
    a = GameUsedScenarioCardsAgent()
    print(a.perform(action=sys.argv[1] if len(sys.argv) > 1 else "brief", stage=sys.argv[2] if len(sys.argv) > 2 else None))
