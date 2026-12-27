---
name: "rar-kody-w-neuron-swarm"
description: "Run a NEURON SWARM on a task: fan it out across many independent expert 'neuron' lenses (each a distinct perspective), then reconcile every take into one converged, higher-confidence answer. Reach for this whenever the user wants real rigor -- a thorough multi-perspective ANALYSIS, a DESIGN with compared options, an adversarial REVIEW, a weighed DECISION, organized RESEARCH, or a wide BRAINSTORM -- anything that deserves more than a single pass. The swarm uses this brainstem's own language model, so it needs no API keys. Phrases like 'run a neuron swarm', 'get many perspectives', 'really think hard about this', 'stress-test this', or 'have your agents debate this' should trigger it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/neuron_swarm", "rar_sha256": "005dd703acaeb6853bbf55e8e4f95beaff3dc5dd49b7c30df6e3bf2da3333d46", "source_kind": "rar-agent", "source_commit": "3b8fcf543441e86929535720af957a0f31439653", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["swarm", "orchestration", "reasoning", "multi-agent", "analysis", "ensemble", "brainstem"]}
---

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
