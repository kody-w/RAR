---
name: "rar-kody-w-neuron-swarm"
description: "Run a NEURON SWARM on a task: fan it out across many independent expert 'neuron' lenses (each a distinct perspective), then reconcile every take into one converged, higher-confidence answer. Reach for this whenever the user wants real rigor -- a thorough multi-perspective ANALYSIS, a DESIGN with compared options, an adversarial REVIEW, a weighed DECISION, organized RESEARCH, or a wide BRAINSTORM -- anything that deserves more than a single pass. The swarm uses this brainstem's own language model, so it needs no API keys. Phrases like 'run a neuron swarm', 'get many perspectives', 'really think hard about this', 'stress-test this', or 'have your agents debate this' should trigger it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/neuron_swarm", "rar_sha256": "005dd703acaeb6853bbf55e8e4f95beaff3dc5dd49b7c30df6e3bf2da3333d46", "source_kind": "rar-agent", "source_commit": "3b8fcf543441e86929535720af957a0f31439653", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["swarm", "orchestration", "reasoning", "multi-agent", "analysis", "ensemble", "brainstem"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/neuron_swarm`. The original RAPP
agent is preserved byte-for-byte in `neuron_swarm_agent.py` and in the RCI capsule.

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

NeuronSwarm -- summon a neuron swarm on demand, from inside your brainstem.

Drop this file into your agents/ folder. Then, any time you want more rigor than a
single pass, just ask: "run a neuron swarm on ..." (your brainstem will also reach
for it on its own for hard analysis, design, reviews, and decisions).

How it works: the agent fans your task out across many independent "neuron" lenses --
each a distinct expert perspective -- using your brainstem's OWN language model (the
same engine /chat uses). A reconciler neuron then converges every take into one
higher-confidence answer. No API keys, no new server routes, no edits to the engine:
it finds the brainstem's in-process LLM call and drives it directly with tools turned
OFF, so neurons can never recurse. If a host somehow has no such call, it gracefully
returns a directive so the host model still delivers a multi-lens answer.

Fully self-contained and drop-in -- works in any unmodified brainstem.
Companion to the ebook "RAPP and the Art of Brainstemming".

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "context": {
      "description": "Optional extra background, source material, constraints, or data the neurons should ground their analysis in.",
      "type": "string"
    },
    "lenses": {
      "description": "Optional explicit list of perspectives/expert personas to use as neurons, e.g. ['security engineer','first-time user','CFO']. If omitted, the swarm auto-generates diverse lenses tailored to the task. When provided, these override the mode defaults.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "max_parallel": {
      "description": "Max neurons queried concurrently. Default 4. Set to 1 for fully sequential (gentler on model rate limits).",
      "type": "integer"
    },
    "mode": {
      "description": "Swarm pattern, one of: analyze | design | review | decide | research | brainstorm. Picks the default set of neuron lenses and how they reason. Default: analyze.",
      "type": "string"
    },
    "neurons": {
      "description": "Swarm size = how many neuron lenses to spin up. More neurons = more rigor (and more model calls). Default 6. Sensible range 2-12. Ignored when 'lenses' is supplied.",
      "type": "integer"
    },
    "output_format": {
      "description": "Shape of the final synthesis: report (sectioned prose, default) | decision (recommendation + rationale + risks) | bullets (tight bullets) | directive (concrete action steps).",
      "type": "string"
    },
    "rounds": {
      "description": "Fan-out rounds. 1 = each neuron answers once, then reconcile. 2 = neurons also see each other's first-round takes and refine before reconciling (deeper convergence, ~2x cost). Default 1. Max 3.",
      "type": "integer"
    },
    "task": {
      "description": "The question, problem, decision, or task to swarm on. Be specific and self-contained -- include everything the swarm needs to reason about. Required.",
      "type": "string"
    }
  },
  "required": [
    "task"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `neuron_swarm_agent.py` and embedded as the fenced Python below (sha256 005dd703acaeb685…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `neuron_swarm_agent.py` first:

```bash
python3 neuron_swarm_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 neuron_swarm_agent.py   # or on stdin
python3 neuron_swarm_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/neuron_swarm_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/neuron_swarm_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/neuron_swarm/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
NeuronSwarm -- summon a neuron swarm on demand, from inside your brainstem.

Drop this file into your agents/ folder. Then, any time you want more rigor than a
single pass, just ask: "run a neuron swarm on ..." (your brainstem will also reach
for it on its own for hard analysis, design, reviews, and decisions).

How it works: the agent fans your task out across many independent "neuron" lenses --
each a distinct expert perspective -- using your brainstem's OWN language model (the
same engine /chat uses). A reconciler neuron then converges every take into one
higher-confidence answer. No API keys, no new server routes, no edits to the engine:
it finds the brainstem's in-process LLM call and drives it directly with tools turned
OFF, so neurons can never recurse. If a host somehow has no such call, it gracefully
returns a directive so the host model still delivers a multi-lens answer.

Fully self-contained and drop-in -- works in any unmodified brainstem.
Companion to the ebook "RAPP and the Art of Brainstemming".
"""

# RAPP Agent Registry manifest (ignored by the brainstem loader; used by RAR).
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/neuron_swarm",
    "version": "1.0.2",
    "display_name": "NeuronSwarm",
    "description": (
        "Fans a task out across parallel expert 'neuron' prompts using the host brainstem's own LLM call, then reconciles them into one converged answer."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["swarm", "orchestration", "reasoning", "multi-agent", "analysis", "ensemble", "brainstem"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import json
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

# -- Drop-in BasicAgent import (robust across brainstem variants) --------------
try:
    from basic_agent import BasicAgent
except Exception:
    try:
        from agents.basic_agent import BasicAgent
    except Exception:
        try:
            from openrappter.agents.basic_agent import BasicAgent
        except Exception:
            class BasicAgent:  # last-resort shim so the file always loads
                def __init__(self, name=None, metadata=None):
                    if name is not None:
                        self.name = name
                    if metadata is not None:
                        self.metadata = metadata

                def perform(self, **kwargs):
                    return "Not implemented."

                def system_context(self):
                    return None

                def to_tool(self):
                    return {"type": "function", "function": {
                        "name": getattr(self, "name", "BasicAgent"),
                        "description": self.metadata.get("description", ""),
                        "parameters": self.metadata.get("parameters", {"type": "object", "properties": {}}),
                    }}


# -- Locating the brainstem's own LLM call (no engine edits, no recursion) -----
def _find_call_copilot():
    """Return the host brainstem's module-level LLM function (brainstem.call_copilot,
    or the Azure-parity function_app.call_copilot), or None if it can't be found."""
    for name in ("brainstem", "function_app", "__main__"):
        mod = sys.modules.get(name)
        fn = getattr(mod, "call_copilot", None) if mod is not None else None
        if callable(fn):
            return fn
    # Last resort: scan every loaded module for a call_copilot(messages, tools=None)
    for mod in list(sys.modules.values()):
        fn = getattr(mod, "call_copilot", None) if mod is not None else None
        if callable(fn):
            return fn
    return None


_SWARM_LOCK = threading.Lock()
_SWARM_ACTIVE = 0  # reentrancy guard (defensive; in-process neurons never recurse)


DEFAULT_LENSES = {
    "analyze":    ["first-principles analyst", "skeptical critic", "systems thinker",
                   "practical implementer", "end-user advocate", "precedent & analogy"],
    "design":     ["minimal-MVP designer", "architecture & scale", "UX & ergonomics",
                   "risk & failure modes", "cost & effort realist", "contrarian alternative"],
    "review":     ["correctness auditor", "security & abuse", "performance & efficiency",
                   "maintainability", "edge cases & failure", "user impact"],
    "decide":     ["steelman option A", "steelman option B", "risk officer",
                   "cost/benefit analyst", "reversibility & optionality", "pragmatic gut-check"],
    "research":   ["established facts", "open contested questions", "unknowns & gaps",
                   "key sources & authorities", "counter-evidence", "implications & synthesis"],
    "brainstorm": ["wild / divergent", "adjacent-domain analogy", "constraint removal",
                   "user-need driven", "combinatorial recombination", "feasible right now"],
}

MODE_FRAMING = {
    "analyze": "Understand the task deeply from many angles.",
    "design": "Propose and compare concrete solutions.",
    "review": "Adversarially find problems, risks, and weaknesses.",
    "decide": "Weigh the options and drive toward a recommendation.",
    "research": "Gather and organize what is known, contested, and unknown.",
    "brainstorm": "Diverge widely, then surface the strongest ideas.",
}


class NeuronSwarmAgent(BasicAgent):
    def __init__(self):
        self.name = "NeuronSwarm"
        self.metadata = {
            "name": self.name,
            "description": (
                "Run a NEURON SWARM on a task: fan it out across many independent expert "
                "'neuron' lenses (each a distinct perspective), then reconcile every take into "
                "one converged, higher-confidence answer. Reach for this whenever the user wants "
                "real rigor -- a thorough multi-perspective ANALYSIS, a DESIGN with compared "
                "options, an adversarial REVIEW, a weighed DECISION, organized RESEARCH, or a wide "
                "BRAINSTORM -- anything that deserves more than a single pass. The swarm uses this "
                "brainstem's own language model, so it needs no API keys. Phrases like 'run a neuron "
                "swarm', 'get many perspectives', 'really think hard about this', 'stress-test this', "
                "or 'have your agents debate this' should trigger it."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "task": {
                        "type": "string",
                        "description": "The question, problem, decision, or task to swarm on. Be specific and self-contained -- include everything the swarm needs to reason about. Required.",
                    },
                    "mode": {
                        "type": "string",
                        "description": "Swarm pattern, one of: analyze | design | review | decide | research | brainstorm. Picks the default set of neuron lenses and how they reason. Default: analyze.",
                    },
                    "lenses": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional explicit list of perspectives/expert personas to use as neurons, e.g. ['security engineer','first-time user','CFO']. If omitted, the swarm auto-generates diverse lenses tailored to the task. When provided, these override the mode defaults.",
                    },
                    "neurons": {
                        "type": "integer",
                        "description": "Swarm size = how many neuron lenses to spin up. More neurons = more rigor (and more model calls). Default 6. Sensible range 2-12. Ignored when 'lenses' is supplied.",
                    },
                    "rounds": {
                        "type": "integer",
                        "description": "Fan-out rounds. 1 = each neuron answers once, then reconcile. 2 = neurons also see each other's first-round takes and refine before reconciling (deeper convergence, ~2x cost). Default 1. Max 3.",
                    },
                    "context": {
                        "type": "string",
                        "description": "Optional extra background, source material, constraints, or data the neurons should ground their analysis in.",
                    },
                    "output_format": {
                        "type": "string",
                        "description": "Shape of the final synthesis: report (sectioned prose, default) | decision (recommendation + rationale + risks) | bullets (tight bullets) | directive (concrete action steps).",
                    },
                    "max_parallel": {
                        "type": "integer",
                        "description": "Max neurons queried concurrently. Default 4. Set to 1 for fully sequential (gentler on model rate limits).",
                    },
                },
                "required": ["task"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # -- small helpers ---------------------------------------------------------
    @staticmethod
    def _as_int(v, default):
        try:
            return int(v)
        except Exception:
            return default

    def _llm(self, system, user, _fn):
        """One model turn via the brainstem's own call (tools disabled => no recursion)."""
        messages = [{"role": "system", "content": system},
                    {"role": "user", "content": user}]
        try:
            resp = _fn(messages, tools=None)
        except Exception as e:
            return None, "llm error: %s" % e
        try:
            resp = resp[0] if isinstance(resp, tuple) else resp  # (the answer, the name of the model)
            choice = (resp.get("choices") or [{}])[0]
            text = (choice.get("message", {}).get("content") or "").strip()
            return (text or None), (None if text else "empty response")
        except Exception as e:
            return None, "parse error: %s" % e

    def _plan_lenses(self, task, mode, context, n, _fn):
        """Ask the model for n task-tailored lenses; fall back to mode defaults."""
        sys_p = ("You design neuron-swarm lenses. Given a task, output exactly the requested "
                 "number of DISTINCT, specific expert perspectives that together cover it with "
                 "minimal overlap. Reply ONLY with a JSON array of short lens names (strings).")
        usr_p = "MODE: %s -- %s\nTASK:\n%s\n" % (mode, MODE_FRAMING.get(mode, ""), task)
        if context:
            usr_p += "\nCONTEXT:\n%s\n" % context[:2000]
        usr_p += "\nReturn exactly %d lenses as a JSON array of strings." % n
        text, _ = self._llm(sys_p, usr_p, _fn)
        lenses = []
        if text:
            m = re.search(r"\[.*\]", text, re.S)
            if m:
                try:
                    arr = json.loads(m.group(0))
                    lenses = [str(x).strip() for x in arr if str(x).strip()]
                except Exception:
                    lenses = []
            if not lenses:
                for line in text.splitlines():
                    s = re.sub(r'^[\s\-\*\d\.\)\"]+', '', line).strip().strip('",')
                    if s and len(s) < 80:
                        lenses.append(s)
        if len(lenses) < 2:
            lenses = list(DEFAULT_LENSES.get(mode, DEFAULT_LENSES["analyze"]))
        return lenses[:max(2, n)]

    def _neuron_take(self, lens, task, mode, context, _fn, peers=None):
        sys_p = ("You are the '%s' neuron in a swarm. Examine the task STRICTLY through your lens -- "
                 "surface what others would miss, name assumptions and risks, be concrete and specific, "
                 "and do not hedge or water it down. Goal of the swarm: %s Answer directly in 4-10 tight "
                 "sentences or bullets. Do NOT call tools." % (lens, MODE_FRAMING.get(mode, "")))
        usr_p = "TASK:\n%s\n" % task
        if context:
            usr_p += "\nCONTEXT:\n%s\n" % context[:3000]
        if peers:
            usr_p += ("\nOTHER NEURONS SAID (refine, challenge, or build on these -- add new signal, "
                      "don't just repeat):\n%s\n" % peers[:4000])
        usr_p += "\nYour take, as the '%s' neuron:" % lens
        text, err = self._llm(sys_p, usr_p, _fn)
        return {"lens": lens, "take": text, "error": err}

    def _fan_out(self, lenses, task, mode, context, _fn, max_parallel, peers_map=None):
        results = [None] * len(lenses)

        def work(i):
            peers = peers_map.get(i) if peers_map else None
            return i, self._neuron_take(lenses[i], task, mode, context, _fn, peers=peers)

        if max_parallel <= 1 or len(lenses) == 1:
            for i in range(len(lenses)):
                _, r = work(i)
                results[i] = r
        else:
            with ThreadPoolExecutor(max_workers=min(max_parallel, len(lenses))) as ex:
                futs = [ex.submit(work, i) for i in range(len(lenses))]
                for f in as_completed(futs):
                    try:
                        i, r = f.result()
                        results[i] = r
                    except Exception:
                        pass
        return [r for r in results if r]

    def _reconcile(self, task, mode, output_format, takes, _fn):
        blob = "\n\n".join("### %s\n%s" % (t["lens"], t["take"]) for t in takes if t.get("take"))
        fmt = {
            "decision": "Output a clear RECOMMENDATION first, then the rationale, the key trade-offs, dissent worth heeding, and the top risks.",
            "bullets": "Output a tight, well-organized set of bullets -- no fluff.",
            "directive": "Output concrete, ordered ACTION STEPS the user can take now, then a short 'watch out for' list.",
            "report": "Output a clean, sectioned synthesis: the convergent answer, the strongest supporting points, real tensions/dissent, and what to do next.",
        }.get(output_format, "Output a clean, sectioned synthesis.")
        sys_p = ("You are the RECONCILER of a neuron swarm. Several independent expert neurons each "
                 "examined the same task. Merge their takes into ONE converged answer: keep what is "
                 "strong, resolve conflicts on the merits, explicitly surface important dissent rather "
                 "than averaging it away, and drop the noise. Be decisive and useful. " + fmt)
        usr_p = "TASK:\n%s\n\nMODE: %s\n\nNEURON TAKES:\n%s\n\nNow produce the final synthesis." % (task, mode, blob)
        return self._llm(sys_p, usr_p, _fn)

    # -- the entry point -------------------------------------------------------
    def perform(self, task=None, mode="analyze", lenses=None, neurons=6, rounds=1,
                context="", output_format="report", max_parallel=4, **kwargs):
        global _SWARM_ACTIVE
        task = (task or kwargs.get("query") or "").strip()
        if not task:
            return ("NeuronSwarm needs a 'task' -- tell me what to swarm on "
                    "(a question, decision, design, or thing to review).")

        mode = (mode or "analyze").strip().lower()
        if mode not in DEFAULT_LENSES:
            mode = "analyze"
        output_format = (output_format or "report").strip().lower()
        neurons = max(2, min(12, self._as_int(neurons, 6)))
        rounds = max(1, min(3, self._as_int(rounds, 1)))
        max_parallel = max(1, min(8, self._as_int(max_parallel, 4)))
        context = context or ""

        _fn = _find_call_copilot()
        if _fn is None:
            # Graceful degradation: no in-process LLM found -- hand the host model a
            # directive so the user still gets a multi-lens answer (single pass).
            base = lenses if (isinstance(lenses, list) and lenses) else DEFAULT_LENSES.get(mode)
            return self._directive_fallback(task, mode, base, output_format, context)

        # Reentrancy guard (defensive -- neuron calls disable tools so they can't recurse)
        with _SWARM_LOCK:
            if _SWARM_ACTIVE > 0:
                return ("[neuron swarm already in progress -- answer this directly and concisely "
                        "without invoking another swarm]")
            _SWARM_ACTIVE += 1
        try:
            # 1) Decide the lenses (this warmup call also primes the auth token before fan-out)
            valid = [str(l).strip() for l in lenses if str(l).strip()] if isinstance(lenses, list) else []
            if len(valid) >= 2:
                lens_list = valid[:12]
            else:
                lens_list = self._plan_lenses(task, mode, context, neurons, _fn)

            # 2) Fan out, round by round
            peers_map = None
            takes = []
            for rnd in range(rounds):
                takes = self._fan_out(lens_list, task, mode, context, _fn, max_parallel, peers_map=peers_map)
                if rounds > 1 and rnd < rounds - 1:
                    all_blob = "\n\n".join("[%s] %s" % (t["lens"], t["take"]) for t in takes if t.get("take"))
                    peers_map = {i: all_blob for i in range(len(lens_list))}

            good = [t for t in takes if t.get("take")]
            if not good:
                return ("The neuron swarm could not get responses from the model (it may be rate-limited "
                        "or unauthenticated). Try again in a moment, or check /health.")

            # 3) Reconcile
            synthesis, _err = self._reconcile(task, mode, output_format, good, _fn)
            if not synthesis:
                dump = "\n\n".join("**%s**\n%s" % (t["lens"], t["take"]) for t in good)
                return "[neuron swarm: %d lenses, reconciler unavailable -- raw takes]\n\n%s" % (len(good), dump)

            header = ("[neuron swarm: %d lenses, mode=%s, %d round%s]\nLenses: %s\n\n"
                      % (len(good), mode, rounds, "s" if rounds > 1 else "", ", ".join(t["lens"] for t in good)))
            return header + synthesis
        finally:
            with _SWARM_LOCK:
                _SWARM_ACTIVE -= 1

    def _directive_fallback(self, task, mode, lenses, output_format, context):
        ls = ", ".join(lenses) if lenses else "several diverse expert perspectives"
        msg = ("NEURON-SWARM DIRECTIVE (this host has no in-process model call available, so run the "
               "swarm yourself in your reply): Examine the task below independently through each of "
               "these lenses -- %s -- giving each its own honest, specific take, THEN reconcile them "
               "into one converged answer that keeps the strong points, surfaces real dissent, and is "
               "decisive. Final shape: %s.\n\nMODE: %s\n\nTASK:\n%s" % (ls, output_format, mode, task))
        if context:
            msg += "\n\nCONTEXT:\n%s" % context
        return msg


# Optional manual smoke test:  python neuron_swarm_agent.py "your task here"
if __name__ == "__main__":
    _t = " ".join(sys.argv[1:]) or "Should I rewrite my landing page from scratch or iterate on it?"
    print(NeuronSwarmAgent().perform(task=_t, neurons=4, max_parallel=1))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
