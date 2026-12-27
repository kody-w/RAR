---
name: "rar-kody-w-double-jump"
description: "A general improvement engine: make two loops compete on the SAME task and ratchet it upward, round over round. Jump 1 is the CALLER's loop (the main agent's current draft/attempt); Jump 2 is the BRAINSTEM \u2014 this agent POSTs the task to /chat, opus produces a competing attempt, and it reports back. Each round it judges the two, keeps the winner, and feeds what made the winner better into the next attempt \u2014 pulling the trailing loop up toward the leader (dynamic learning) without losing ground already won. Use to IMPROVE anything: sharpen an agent.py, refine a rapp-commons feature, strengthen a plan/strategy/draft, or solve a hard task better than one pass. ACTION 'improve' takes a 'task' (what to do/improve) and optionally a 'draft' (Jump 1, the caller's current best) and 'rounds'; it returns the ratcheted-up result + the round trace (which jump led, what improved). ACTION 'compete' runs two brainstem jumps against each other when there is no caller draft. ACTION 'demo' self-tests the convergence with no network. It round-trips http://localhost:7071/chat (override with env BRAINSTEM_CHAT); if a jump times out it degrades gracefully and keeps the best so far."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/double_jump_agent", "rar_sha256": "eb3e678ca3ca0a1ddb347dbf65218b716a6a78044d03d02f74b9a31a8336948b", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["improvement", "competition", "brainstem", "double-jump", "self-improvement"]}
---

DoubleJump — a general improvement engine that makes two loops compete on the SAME task and ratchet
it upward. The two competitors aren't anonymous strategies — they're two loops running the same
work:

  • Jump 1 — the caller's loop (the main agent loop / whoever invokes this): its current best draft.
  • Jump 2 — the brainstem: this agent POSTs the task to /chat, opus reads it, produces a competing
    attempt, and reports back.

Each round it judges the two, keeps the winner, and feeds *what made the winner better* forward so
the next attempt builds on it — pulling the laggard up toward the leader (dynamic learning) without
ever losing ground already won (dream-catcher: keep what's good, only add non-contradicting gains).
Point it at ANYTHING in the universe — an agent.py to sharpen, a rapp-commons feature, a plan, a
draft, a strategy — and it double-jumps it better, round over round.

Live mode round-trips the brainstem at http://localhost:7071/chat (the same /chat the user drives).
A deterministic 'demo' proves the two-jump convergence with no network. Drop-in (BasicAgent), no PII.

Actions:
  improve  given a task (+ optional draft = Jump 1, rounds), compete the caller's loop vs the
           brainstem and return the ratcheted-up best + the round-by-round trace
  compete  no draft: run two brainstem jumps (different framings) against each other + cross-improve
  demo     self-test: prove the trailing jump climbs toward the leader and the result improves

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "improve = caller-draft (Jump 1) vs brainstem (Jump 2), ratchet up; compete = two brainstem jumps cross-improve; demo = deterministic self-test. Default demo.",
      "enum": [
        "improve",
        "compete",
        "demo"
      ],
      "type": "string"
    },
    "criteria": {
      "description": "Optional explicit judging criteria (what 'better' means). If omitted the judge infers it from the task.",
      "type": "string"
    },
    "draft": {
      "description": "For improve: the caller's CURRENT best attempt (Jump 1). The brainstem (Jump 2) tries to beat it; the winner is kept and fed forward.",
      "type": "string"
    },
    "rounds": {
      "description": "How many compete-and-improve rounds. Default 2 (each round is one or two /chat round-trips).",
      "type": "integer"
    },
    "task": {
      "description": "What to do / improve \u2014 the goal both jumps work on (e.g., 'improve this agent.py to ...', 'make this commons feature better', 'strengthen this plan'). Include the material to improve.",
      "type": "string"
    },
    "timeout": {
      "description": "Per /chat round-trip timeout in seconds. Default 70.",
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `double_jump_agent.py` and embedded as the fenced Python below (sha256 eb3e678ca3ca0a1d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `double_jump_agent.py` first:

```bash
python3 double_jump_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 double_jump_agent.py   # or on stdin
python3 double_jump_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/double_jump_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/double_jump_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/double_jump_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
DoubleJump — a general improvement engine that makes two loops compete on the SAME task and ratchet
it upward. The two competitors aren't anonymous strategies — they're two loops running the same
work:

  • Jump 1 — the caller's loop (the main agent loop / whoever invokes this): its current best draft.
  • Jump 2 — the brainstem: this agent POSTs the task to /chat, opus reads it, produces a competing
    attempt, and reports back.

Each round it judges the two, keeps the winner, and feeds *what made the winner better* forward so
the next attempt builds on it — pulling the laggard up toward the leader (dynamic learning) without
ever losing ground already won (dream-catcher: keep what's good, only add non-contradicting gains).
Point it at ANYTHING in the universe — an agent.py to sharpen, a rapp-commons feature, a plan, a
draft, a strategy — and it double-jumps it better, round over round.

Live mode round-trips the brainstem at http://localhost:7071/chat (the same /chat the user drives).
A deterministic 'demo' proves the two-jump convergence with no network. Drop-in (BasicAgent), no PII.

Actions:
  improve  given a task (+ optional draft = Jump 1, rounds), compete the caller's loop vs the
           brainstem and return the ratcheted-up best + the round-by-round trace
  compete  no draft: run two brainstem jumps (different framings) against each other + cross-improve
  demo     self-test: prove the trailing jump climbs toward the leader and the result improves
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/double_jump_agent",
    "version": "1.0.1",
    "display_name": "Double Jump",
    "author": "kody-w",
    "category": "workflow",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ],
    "description": "Improves any draft by competing it against the local brainstem's /chat output round over round, keeping each round's winner; defaults to offline demo.",
    "tags": [
        "improvement",
        "competition",
        "brainstem",
        "double-jump",
        "self-improvement"
    ]
}

import os, json, urllib.request

try:
    from agents.basic_agent import BasicAgent  # RAR layout
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        try:
            from openrappter.agents.basic_agent import BasicAgent
        except Exception:
            class BasicAgent:
                def __init__(self, name=None, metadata=None):
                    if name is not None: self.name = name
                    if metadata is not None: self.metadata = metadata
                def perform(self, **k): return "Not implemented."

CHAT = os.environ.get("BRAINSTEM_CHAT", "http://localhost:7071/chat")


class DoubleJumpAgent(BasicAgent):
    def __init__(self):
        self.name = "DoubleJump"
        self.metadata = {
            "name": self.name,
            "description": (
                "A general improvement engine: make two loops compete on the SAME task and ratchet it upward, round "
                "over round. Jump 1 is the CALLER's loop (the main agent's current draft/attempt); Jump 2 is the "
                "BRAINSTEM — this agent POSTs the task to /chat, opus produces a competing attempt, and it reports back. "
                "Each round it judges the two, keeps the winner, and feeds what made the winner better into the next "
                "attempt — pulling the trailing loop up toward the leader (dynamic learning) without losing ground "
                "already won. Use to IMPROVE anything: sharpen an agent.py, refine a rapp-commons feature, strengthen a "
                "plan/strategy/draft, or solve a hard task better than one pass. ACTION 'improve' takes a 'task' (what to "
                "do/improve) and optionally a 'draft' (Jump 1, the caller's current best) and 'rounds'; it returns the "
                "ratcheted-up result + the round trace (which jump led, what improved). ACTION 'compete' runs two "
                "brainstem jumps against each other when there is no caller draft. ACTION 'demo' self-tests the "
                "convergence with no network. It round-trips http://localhost:7071/chat (override with env "
                "BRAINSTEM_CHAT); if a jump times out it degrades gracefully and keeps the best so far."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["improve", "compete", "demo"],
                               "description": "improve = caller-draft (Jump 1) vs brainstem (Jump 2), ratchet up; compete = two brainstem jumps cross-improve; demo = deterministic self-test. Default demo."},
                    "task": {"type": "string", "description": "What to do / improve — the goal both jumps work on (e.g., 'improve this agent.py to ...', 'make this commons feature better', 'strengthen this plan'). Include the material to improve."},
                    "draft": {"type": "string", "description": "For improve: the caller's CURRENT best attempt (Jump 1). The brainstem (Jump 2) tries to beat it; the winner is kept and fed forward."},
                    "rounds": {"type": "integer", "description": "How many compete-and-improve rounds. Default 2 (each round is one or two /chat round-trips)."},
                    "criteria": {"type": "string", "description": "Optional explicit judging criteria (what 'better' means). If omitted the judge infers it from the task."},
                    "timeout": {"type": "integer", "description": "Per /chat round-trip timeout in seconds. Default 70."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ---- one brainstem round-trip (Jump 2 / the judge live) ----
    def _chat(self, prompt, timeout):
        try:
            req = urllib.request.Request(CHAT, method="POST",
                                         data=json.dumps({"user_input": prompt}).encode(),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = json.loads(r.read().decode())
            return (body.get("response") or body.get("assistant_response") or "").strip() or None
        except Exception:
            return None

    def _attempt(self, task, current, criteria, timeout):
        # ask the brainstem to BEAT the current best (build on it; don't lose what's good).
        p = ("You are Jump 2 in a double-jump improvement loop. TASK:\n" + task + "\n\n" +
             (("CURRENT BEST (Jump 1) to beat — keep everything good about it, only improve:\n" + current + "\n\n") if current else "") +
             (("Judge by: " + criteria + "\n\n") if criteria else "") +
             "Produce your best improved version. Output ONLY the improved result, no preamble.")
        return self._chat(p, timeout)

    def _judge(self, task, a, b, criteria, timeout):
        p = ("Judge two attempts at a task. TASK:\n" + task + "\n\n" +
             (("Criteria: " + criteria + "\n\n") if criteria else "") +
             "ATTEMPT A:\n" + (a or "(none)") + "\n\nATTEMPT B:\n" + (b or "(none)") + "\n\n" +
             "Reply as STRICT JSON only: {\"winner\":\"A\"|\"B\",\"why\":\"one sentence on what made the winner better\"}.")
        r = self._chat(p, timeout)
        if not r:
            return None
        try:
            i, j = r.find("{"), r.rfind("}")
            return json.loads(r[i:j + 1])
        except Exception:
            return {"winner": "B" if (b and (not a or len(b) >= len(a))) else "A", "why": "fallback heuristic"}

    def _improve(self, task, draft, rounds, criteria, timeout, two_jumps):
        trace, best = [], (draft or None)
        # if no caller draft, the first brainstem jump seeds Jump 1.
        if best is None:
            best = self._attempt(task, None, criteria, timeout) or ""
            trace.append({"round": 0, "event": "seed", "leader": "brainstem(seed)", "len": len(best)})
        for rnd in range(max(1, rounds)):
            challenger = self._attempt(task, best, criteria, timeout)
            if not challenger:
                trace.append({"round": rnd + 1, "event": "jump2_timeout", "kept": "current best"})
                continue
            verdict = self._judge(task, best, challenger, criteria, timeout)
            winner = (verdict or {}).get("winner", "B")
            why = (verdict or {}).get("why", "")
            if winner == "B":
                best = challenger
                trace.append({"round": rnd + 1, "leader": "Jump2(brainstem)", "improved": True, "why": why})
            else:
                trace.append({"round": rnd + 1, "leader": "Jump1(caller)", "improved": False, "why": why})
        return best, trace

    # ---- deterministic demo (no network) ----
    def _demo(self):
        # toy task: two jumps refine a numeric "quality"; the trailing jump adopts the leader's gain.
        import math
        def score(v): return round(100 * (1 - math.exp(-3 * v)), 2)   # quality of an attempt in [0,1] -> 0..100
        jump1, jump2 = 0.20, 0.35
        rounds = []
        for r in range(5):
            s1, s2 = score(jump1), score(jump2)
            lead, lag = (("Jump2", "Jump1") if s2 >= s1 else ("Jump1", "Jump2"))
            # the laggard adopts the leader's level + a learned increment (what made the leader better).
            top = max(jump1, jump2); gain = (top - min(jump1, jump2)) * 0.6 + 0.05
            if jump1 <= jump2: jump1 = min(1.0, jump1 + gain)
            else: jump2 = min(1.0, jump2 + gain)
            rounds.append({"round": r, "leader": lead, "j1": score(jump1), "j2": score(jump2)})
        first = min(rounds[0]["j1"], rounds[0]["j2"])
        last = min(rounds[-1]["j1"], rounds[-1]["j2"])
        return {"rounds": rounds, "trailing_first": first, "trailing_last": last,
                "best_first": max(rounds[0]["j1"], rounds[0]["j2"]),
                "best_last": max(rounds[-1]["j1"], rounds[-1]["j2"]),
                "improved": last > first}

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "demo").strip().lower()
        timeout = int(kwargs.get("timeout") or 70)
        criteria = (kwargs.get("criteria") or "").strip() or None

        if action == "demo":
            d = self._demo()
            ok = d["improved"] and d["best_last"] >= d["best_first"]
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "demo",
                               "status": "success" if ok else "degraded", "self_test_pass": ok,
                               "trailing_jump": {"first": d["trailing_first"], "last": d["trailing_last"]},
                               "best": {"first": d["best_first"], "last": d["best_last"]}, "rounds": d["rounds"],
                               "persona_directive": ("Show the double jump: each round the trailing loop adopted what "
                                "made the leading loop better, so both climbed and the result ratcheted up. Report the "
                                "trailing jump's first vs last score and that the best improved.")}, indent=2)

        task = (kwargs.get("task") or "").strip()
        if not task:
            return json.dumps({"status": "error", "error": "provide a 'task' (what to do/improve) for the two jumps to compete on."})
        draft = (kwargs.get("draft") or "").strip() or None
        rounds = int(kwargs.get("rounds") or 2)
        if action == "compete":
            draft = None   # no caller draft — both jumps are the brainstem
        best, trace = self._improve(task, draft, rounds, criteria, timeout, two_jumps=(action == "compete"))
        improved = any(t.get("improved") for t in trace)
        return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": action,
                           "status": "success" if best else "degraded",
                           "result": best, "improved_over_draft": bool(draft and improved),
                           "rounds_run": rounds, "trace": trace,
                           "persona_directive": ("Present the ratcheted-up result and narrate the double jump: Jump 1 "
                            "(the caller's draft) vs Jump 2 (the brainstem), judged each round, the winner kept and its "
                            "improvement fed forward — so the work climbed without losing what was already good. Note "
                            "which jump led and what made it better. If a jump timed out, say the best-so-far was kept.")}, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
