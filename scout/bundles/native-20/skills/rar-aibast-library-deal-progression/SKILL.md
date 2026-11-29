---
name: "rar-aibast-library-deal-progression"
description: "Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_progression", "rar_sha256": "77ffd6e9bb5faba5901d0760262734b7970c1f5be045496f3b0063f98a68b75c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "deal_progression", "pipeline", "forecasting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/deal_progression`. The original RAPP
agent is preserved byte-for-byte in `deal_progression_agent.py` and in the RCI capsule.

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

Deal Progression Agent — Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "operation": {
      "description": "What to do: run, plan, checklist, describe.",
      "enum": [
        "run",
        "plan",
        "checklist",
        "describe"
      ],
      "type": "string"
    },
    "subject": {
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_progression_agent.py` and embedded as the fenced Python below (sha256 77ffd6e9bb5faba5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_progression_agent.py` first:

```bash
python3 deal_progression_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_progression_agent.py   # or on stdin
python3 deal_progression_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_progression_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_progression_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_progression/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Progression Agent — Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_progression',
    "version": '3.0.0',
    "display_name": 'Deal Progression Agent',
    "description": 'Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'deal_progression', 'pipeline', 'forecasting'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'deal-progression',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '3293c19fe46ed769',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


# The toasted capability, generated by @kody-w/skill_toaster_agent. A licensed
# recipe entry carries the upstream recipe verbatim (with attribution) in
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline', 'word:automate', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealProgression(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealProgression'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── helpers ─────────────────────────────────────────────────────────

    def _subject(self, kwargs):
        for key in ("subject", "input", "target", "topic"):
            value = str(kwargs.get(key) or "").strip()
            if value:
                return value
        return ""

    def _header(self, subject):
        label = subject or f"<no {_SPEC['subject_label']} supplied>"
        return f"{_SPEC['verb']}: {label}"

    def _context(self, kwargs):
        extras = []
        for key in _SPEC["params"]:
            if key == "subject":
                continue
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _plan(self, subject, kwargs):
        lines = [self._header(subject)]
        extras = self._context(kwargs)
        if extras:
            lines += ["", "Context:"] + [f"  {e}" for e in extras]
        lines += ["", "Procedure:"]
        lines += [f"  {i}. {step}" for i, step in enumerate(_SPEC["steps"], 1)]
        if not subject:
            lines += [
                "",
                f"Pass subject=\u0022...\u0022 to bind this procedure to a "
                f"specific {_SPEC['subject_label']}.",
            ]
        return lines

    def _checklist(self):
        return ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]]

    def _provenance(self):
        src = __manifest__["source"]
        lines = [
            f"{__manifest__['display_name']} (v{__manifest__['version']})",
            "",
            __manifest__["description"],
            "",
            f"Capability shape: {_SPEC['archetype']} "
            f"(confidence {_SPEC['confidence']})",
        ]
        platforms = __manifest__.get("platforms") or []
        if platforms:
            lines.append("Runs on:          " + ", ".join(platforms))
        lines += [
            "",
            f"Indexed from:     {src['source_name']}",
            f"Upstream entry:   {src['upstream_url']}",
            f"Upstream author:  {__manifest__['author']}",
            "",
            "RAR indexes this capability and implements its method; the "
            "upstream library remains the authority for its own instructions. "
            "Open the link above to get those from the source.",
        ]
        return lines

    # ── recipe entries: the upstream recipe, verbatim, deterministic ─────

    def _recipe_context(self, kwargs):
        extras = []
        subject = self._subject(kwargs)
        if subject:
            extras.append(f"subject: {subject}")
        for key in _SPEC["params"]:
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _recipe_prompt(self, kwargs):
        r = _SPEC["recipe"]
        lines = [r["prompt"]]
        extras = self._recipe_context(kwargs)
        if extras:
            lines += ["", "Context supplied by the caller:"] + [f"- {e}" for e in extras]
        return lines

    def _recipe_attribution(self):
        src = __manifest__["source"]
        r = _SPEC["recipe"]
        who = ", ".join(r.get("authors") or []) or __manifest__["author"]
        return [
            f"Recipe: {__manifest__['display_name']} — by {who}, {src['source_name']} "
            f"({src['license']}). Source: {src['upstream_url']}",
        ]

    def _perform_recipe(self, op, kwargs):
        r = _SPEC["recipe"]
        ref = _SPEC.get("refinement") or {}
        if op == "prompt":
            return "\n".join(self._recipe_prompt(kwargs) + [""] + self._recipe_attribution())
        if op == "plan":
            lines = [f"Steps for {__manifest__['display_name']} on {r['platform']}:"]
            lines += [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "checklist":
            lines = ["Before you run it:"] + [f"  [ ] {p}" for p in r["prerequisites"]]
            if r.get("expected_output"):
                lines += ["", "Done when:", f"  [ ] {r['expected_output']}"]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "describe":
            lines = self._provenance()
            if ref.get("when_to_use"):
                lines += ["", f"When to use: {ref['when_to_use']}"]
            if ref.get("example_request"):
                lines += [f"Ask for it like: {ref['example_request']}"]
            if ref.get("inputs"):
                lines += ["", "It will ask you for:"] + [f"  - {i['name']}: {i['description']}" for i in ref["inputs"]]
            if r.get("business_value"):
                lines += ["", f"Why it matters: {r['business_value']}"]
            return "\n".join(lines)
        if op == "run":
            lines = [f"{__manifest__['display_name']} — run on {r['platform']}", ""]
            if r.get("what_it_does"):
                lines += [r["what_it_does"], ""]
            lines += [f"Prompt (paste into {r['platform']}):", ""] + self._recipe_prompt(kwargs) + [""]
            lines += ["Procedure:"] + [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)] + [""]
            lines += ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]] + [""]
            lines += [f"Deliverable: {_SPEC['deliverable']}", ""]
            if r.get("tenant_caveat"):
                lines += [f"Verified upstream: {r['tenant_caveat']}", ""]
            return "\n".join(lines + self._recipe_attribution())
        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )

    # ── entry point ─────────────────────────────────────────────────────

    def perform(self, **kwargs):
        """Run the toasted capability. Always returns a string."""
        op = str(kwargs.get("operation") or "run").strip().lower()
        subject = self._subject(kwargs)

        if _SPEC.get("recipe"):
            return self._perform_recipe(op, kwargs)

        if op == "describe":
            return "\n".join(self._provenance())

        if op == "checklist":
            return "\n".join([self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._plan(subject, kwargs))

        if op == "run":
            lines = self._plan(subject, kwargs)
            lines += [""] + self._checklist()
            lines += ["", f"Deliverable: {_SPEC['deliverable']}"]
            lines += ["", f"Source: {__manifest__['source']['upstream_url']}"]
            return "\n".join(lines)

        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )


if __name__ == "__main__":
    print(DealProgression().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8V6adOjxpbmX9G8/cF2Uy6Q2ETduBGNWARILAIJgVw3bHaQ2Hdw+79Poncpu213z0RMxKgqogR58uznPCeV9euL07VxUb98eaHFHW2cXz69+EHj1UnZJkW+vO7aInPaYNU4adCsyqQM0iQPVpmTO1GQBXm7aovVIwjKlR84abPKij7Jo0+rJPfqwGmCVVjUgec07cor8jDxg9wLPq2c3F8lWVkXfbBqAydbga9+57VJn7TTZ6BFMDpZCSS+fPnpX59eAGn68uXXFy91GvDqhQWitLqI6qBpFj0/vaROHoGFcgLmLM9lUAPBGXjlB+Hq7en7JkjDT6t///fH4NRR88OXr/nq7fP1Zfmjd/mqjYFKBVA48FeeUzpuki46reh0cKZmVQdtV+fNylk1bQ0s/fy68xunolz9c1n7/lXI5yhov//6UgAVnMWnX19+WBU1kFd3y/fPC5fy+x8+p8UQ1N//8I1P07n3wGsXZkDrzz+/Pb+xBYTfSJNw9bOhccybLOBvECbA/Hf2LZ9X1d/Yvbnk51fi74vy0+qvOS/2/BPo+5oXLuD712yBD8DOl8/3Ism/f5OxxDd3QMS//+Hv2Hpx4D3SpGn/j/j+9Mo4DhwfeOvNJT98eobvXyvozbYPnn8vtgQJ839jCSB/F/fhqL/j/Yzsf2G9FE3zEcu/ZPdXG6B/rn76W9v+uw2fVuFXUCZp0oO8c9Pgy+rXZ4r89J3/7eV3//oNsP4f2RhFV3tPDj+Dsk/CoGl//vmn75rn6+/+9dN3XQmyGFTxz12d/hXPv/LrU84fPPhG9f0f9wL5l/yRF0O++qih1a9F+b/q3z6vTCdN/G/vmy+r31fi8oFWixHvQl9d8LtqbICuv/PjDy+/gWaTA2uWXgSWQf/4t39byYlXF00RtivDK7p2BQLcJlmwKH+Ok2YF/i5dow6AX5sEOPaNDuT/EuFF4yJc/fIfTuKCvvJjmri1U0/w0jCXGnlvY798Xp0Bm6JOoiR30pVOa9rXpc2CJgtElIAsqHvQltypDX4E1fvj8gV02tUv/5XVz89dn8vpl9dW+9rWdEZcWlrTpcHnRflrHORvqnpOvgrGwOsAw7TwgPQwAe33EzCqKdKlSy+GNo8kTVd+AppGW9TTkzdwxpeF2S+//AKsi7/mrz0YXb3CSAMDgg91Vj/+CMwI0ySK26954MXF6rtff/tu9Z+r/27Xk/kiQwPt/83VQEPJUJUVKJ1ugSEQBRA30Beerv71tzdnAjZ5UK9AYJIwCV43g9R7BP67Zw2B/nGDEys3WJBqQaWibkFjXyXt55UYrj70BUKXpaX1xwXAMz8og3zBswlwdYA5H57MixbgZZs04fRp1TXBU+ovIOhPFTNQw077y0pmNAA0RboAaP0GPGBzkSfA/R9xf30PmNTfNavdO4vPK2VJtlXp1E4Z186bjNB5jQsAmPftgLmzyoPha76A6BOxn5n/6h5ABDzjvYX0xyXmAKczUOZ+8y77SeMscHh+wmL9NW/estqpl1B4oMsDoVGX+Euv/8dbSjVx0aX+039A04XTWxT8t6g8c3CB8tXvsHxFPxX/2m2QNbb6/zJ+LGrR+73O7ekzx6445azbr+4CPNpF5uvUBGgX9q+l8W1UeG8H713xa/5W8P94pXw6+Y3mtdN0NfCJTutP/iDCwF0L32cCLglV10vqOl/z9/YLLFg9ew3wF6hWkM2LG94FLqvvmsagJJfnb1D8DFjtLz4ASbYqOzcFCRAGge863gNoVS9F9OZ/kI3BUlBDnHjxH6xaAe4g6ID/CiiRgLIALfrpOqUAZoL6Cesi+0aeLKPTq5uBtnFQB59XV1AHSy40oPjA/LPQAC9892S1ygLgY6Dih4eb2ClflSnqx7uCzhKL1xT5XQTeFr9l7lOXRX3A1fGdFvhyWDqnH4yvkf3Q8y1WQNlsqbXnpj+G+83W1e9x4h9f86eOH80alHC6QOzvnAMyrc6aZ+4tHagBXSQL3hIIZMITTT+/AuIr4n7o8mX1Op2/1kazOr69/z57B6Ynhl3+GJovq7hty+YLDEdJG3fuZ1DY8McO+A2Mnho3H5jkpoULL5bDrwvwf/wN3cb9+VmTPzctSJvmT2D2+h7+W2D6g8KvDn438w9Lb2n+ZbX+jHxGlqVj4i1V/I7ZX1ayeF7cpgff4v2WFEsnTSeAlx+w8k4C9AAqRQvxq0rNgk4DAMRnXwUR+Zp/5MRbxYC2nUcLJjbF7yr52UtAUF4D+NH+wVLeAtn+MmxFwXKmSRfFm+DlS96l6aeX3MmCvzzLLE0d5CkwfDnzAOeBaaVNgufTx+SyPPzxqPasJtAG/OLLUlSfVsuU+Wn1MTB+Wr2P8M8DVt6B09FPy7C6iASk4J8P2o9zoBu8gPNXO5WLqq8nnmVGeptd/6zEUktAYy9YgLr4KM5F4p+YgC9RFNR/ZqI+vzjpW4cAmbTAbvKBCg3Q0wdDzKcVCBaoN1BCoDN2YMOfxQA5dVB1AN/8xdxv/vtmVvFqy29PN7Svx8ZfX947xVsM3gY5QA7y/8dmQTgYpCQQCJ5fUwis/U8j3hs5aGVg5AD0JBmGPhFQrouHjuvgFLL2EZJANsSGRDGXpEjEW4e4GyAYjlFEiLoIQqAhtXWIrUviHuD3mnc/L6idLCqQjoMArijm4YAMJwJ0GyLOlgg328Ddkh5BhIRDeetvWx+gD77Z9WrH4rSPaXOx/828X19cAgOUAtaI9OuHgSHTITaYO44WNBOB7ebEyT1kKamflFPrt7zSSrtzIonHh8KUZhSTLes1dTpndl9EqanrUHKmopywQnXmCTyVTtzJ1C4cM1Y+5MqZpeFz7meQJGAUCUOJTo2+heMHS/Rd3gy0pkDVWK4FI9uh1EF97BsTn5XYTqzNHlMsfPSSDVQU3L3OSjwQwr2S5J1NnmwYYlnM4Kd2lLlLxZVmljHEXJ/qMvESJREHOfaw/NTYwjWjHlPO3zkvxk6PPs/Wp/IRXKrpap8oarBywjdGNBk4QjbRBxJJJavr6vjYyuiakjZqMmz70fUItkGgDEv7moKU0JeSBxRKLlung96dcVfR8hydwmOpy8Am8X6qOFKQiku2MaesHTWIEQuU2xgVGTbhLA93O+t3Q9uHltpuL8Yach2jOuPigDzS/QOpchLfe+7WCsZUAV5JSQyLtplGaNS5ZmRjZ+1LdodKGWUiIzLWktSbR1SwrzYVDVzG1FB+S8PcXMtkAFe3tULzhy5OD63GKrIB8UharVM6RaZbsGUjWLWjWYSxkboFKd3KDWslxwSu9AeaGnFrjVpo69UA4QxrT/zcyYPVT9UUTS5roXIw3i140mGEfUhG3fmUxIkM1vVkCh0JuyEago0EI8aIs9jf8iFUYBQsTah5MHU6ODgPQ92RF4PbhIcCN4MJTeyENET9utuoYyZkeiw1pn+sKBIfwzuKPRrFnY07b4gzj05QJ56JBglkgIl+uWZBn85nGH7MW3bst/TtyuHBeu2dcP3mYhRYkTziiIL4shUsMmzmEpzO73uaS7cirI7VXlCKKj0lU2jcNnjqCs72YIj8xSDT6WbS1sCdxNjq0tNoc8mOFg0yoIvp4aX+IIbDdBQpB1VZGI88jUzTtd/38wjDsKMEWr+GiAaGxjl4SOw5qUVaqWzb8KRWi7zpcWl85KxtdZe/SfxDZS2b5cem38yxfJpp2hntUtwd41E96N5Upo0X2d5p395uZUXyg9rsrxRdSnSA7o8RY7KiJYv2fs9495S4QhVO67OOkrN23R/zSbrTJSO0Icbm4/loRGZU8gaeNntr2F2MM3pVK/rq8FjFsOdrA9Pl8Uxv031uM1foeNVs99CzoW3V20uluC0hC85B2lv3UwMpRsorfXWR9X2Z2dUjaQhv3GjEaXfiMFtph8vusdls75yTHY2j02RTiG0Ou/JazoG4L60kuCameEDic2FPKSZTw3VTaGmsmX2B4wgrCR7nz5uMXEPrE7dLjG7Dbkj1SvtXmebVmTpI0lE9OhtGFiv0evEc+m67hr25Vb7Xy+x8ktb0cC0ZS9MEo+RujZrPHsaGnYOwJDXPyAUTKi+XDzF1R2LYnat4nCLuctpTzvkWEY+jiFmZYMr34/EQbIjrbBDYGmt4fKSYtTECG8+Mdsdp+BoXDrR23VzC48ZC7toF3oeQTI54OSgHsxOg2dMtHtoK0dSaAZXzkeHOwvY8iUcxWp/SzSUidky7y8622ipxZvYasq9Jzguu0km3j0dWMoTgsJkYc74Y/H3PoHcWKjbVvt4L7AFOBK4TKuZc7nvsoeyahs+u1TEGc7YbuQ+tDPhsONnrM51x+0FNtWZ9622KFLyDO/haejPijNg2o69At6gx75jm327ctqYLPLyyzmw611uDG+HW7Jj1unGFnZPvkFSm5s4jB2rviMZuVEdpty4GWChjgb1kFmGpBWgj/ixNM022dqb59KQ8psQr0Z55pCcAtWs7QWjxzlPHFsqJumVsIuOTjJJyNE1PKH3bJOkAAIHM8b1QwkzCZrMdXMlCh07ibnuFIJCexOVacJaAWyNfMUcEMc6XNIza2bUYCFd2vMiWsczivFN1XSmYkC1eZxnR/UY0i8qQa2+dFwfGiJhUpeikmwcvHdnAbBu+RM1jxuIQfD490MpH3e2pVWvboBpWpIR0FG4MSlMYwuOOFUmufg0UM7a1jbi+3YAH9rreGLeRZ/V8hPOL0I43qAvEql4TCsLGwUm+BPyOC6Rq3GHMQ7tSRZuSpZZDwuEgiyJdnezzw2EOyZ4TbuUV5FB53ReY1Mo4Ek2NHcYPDeHQ4OiPQYdaawj2bca5DlJ/1kiDz1zGI6oHcXDlrqpdRjkX8o4/cqMoRY+HappHbIC7fdytPTvVt9sgF0DT1kyotvq1EEskjK9V1D6Hh8Gh+V08WBossTOalKx0P4aIeoMccNBNtzu6pg0Awursp48Qu4hCZ9qFrYrH/HI4i9LhVuphyBsFxWldZNUqF2eX3TqODQvTU3k+TezuiG10DU/KE7tnDExKVLASY7BUOW3U6JMhqsoDC1qi6s+OeF8f0bqnkzVnylubtze8H+xOlrzxrLOOmC3ZcLs0umCMnQQlcR/rrm4vchWcE8eU03PHN0KTdQ9dT28bs0z4cfCc2MwufR3hngnyJD2xcHin7ZM8yfospz7ID9pbXwCQOskWLrmLZpwERDSlw7FeM4kYmQ6EXUqs37VZcUAbRgfIXDO1WDOXA8rR5abSu0t4M0pnMC50f3mYc6cQR21zB7Cm0NwmsrZeX80jZprabfCYvbEBY0y+m2ZbzNlTIau9cSPNKneVAy/cCGKz0/IhMSdG2BdHInHnrkwnat+e2BPDHTkOoyrpcUFbjYPXTcISMufIJ+WYQP2xJcZeY/swO0LC9dJz89RZ6j5FE3KMpqhkJG04EUQHHR3i0pTXAE6AhhcRIdnHUELjSfVymL7GLLpvigt/pmGJHs1boNC4SB/t2XlMQna09A1GQsEc83Qs7ad7DOuVLog6ArdyneqccFE6ZIvljrmlhVYQxdsJ3abuOTtJezEeTujE+UdyhxiYfvWTiBE6+X7BTg0mDeohFh9SyiEl5xTQTSMibUKCC07tuqwhaeMQ7czd6XLNZGm8oHInQ6cjZnBG1HWO3Bycs3yO1PMponUWn3aCUwRKderO4VwVkXi8btRauKmgY3UuUu/vDgBGoqGG2Kwfkie5oSOfg3xz0A/sie1PaGHebklFgZK/WQDawQBKPvArtGlKyNiHxW08HLxrzW0E9HQv01BStUOjC/IteSRbcEDCKiSTywuZ5TI6i3WKro0TAtt24KwRsfbTu7Y7uKmHkDuAoWdpgo0uJBjeJlmOf1jdYSpS2sYE+nTRnd5JxeTKV3dXt4VHbFzvd8jJ1pEy7A11007mVt+q+35/mKFCb3cb6MAcpPXWDIXYdD21uxv0es0xehICvac0f+yTKgFHYFLfDwIHHE4JcwTL9QPdEY3t7Yi1bvoiPboSd4y5qjOHIMDk8YyDFszQSolVKpZcEFM9sCplgYHOQ4ixwPIb/7jt5GtHy1FNwEGP72x7F45oZxbpIfdrpLo9Mkfsmo6dLUaBICY6iS5wWHkyVWKS90o58NhdIIv7Ffdtt+CDooqS7kHWMi6lvoMczUPHsRO2kelDbaE7/sqtkdjcwSdxryObKDpuNoM2UPjWoz1vFFlxtnSMJtFp6CUSKlWvuRyFiXQfyEH1j2t1Nq29dFGHwT3uEIw/6PGk3InDIDryA0xB0+luyOd61hzS2k/J6dDdu4hn5IPDUhSoCGbwYX1XnzLj3F707NF1Wivs7KI/No/LI52qBFFhSaYOfNVUA2JhamUdXfnRtw6hkIJvpmvKNFplNNfbKnVN0dTTfmIu5OFc3dgqn7s12tQ+oRgK0SPNQdM8gaksBVoneX5D02CSAETkDkEFtj4gKIaTW7zxQ8ZP7DWKWg85jgopJS2n7wpqfRmI+sw2p4yaNPqo6iz5aLuOqtb7G+06oyJkV1lXAna7kYtcZ6xdCJvriOIM0/BQpuqUmNI2Q2+Qc7oTJ0Lx7LAK5QiPqWPV9PTDOYXX+Ebwdd03Lkd6wx23DvvJU4Lb/Zaj/oW+7lnMgYjN0NaCxbbuOPD87K9Bl9V5P9GG3jLBGaqNcdQXelLH2wt1E2/J4XiF6JtaqTq+dRIvFBrKP3DnsitmSNIcwWNqRLu5G/PC7VjaAfiPyuHAXQx1cjeBArtSvk0LVKoyE3UzUr7ztCIn9wB1T4EfMziyMYrbUCkbCyGnWNiDdnJ1wwcr1iTpFa0QXB95SAcCrtE3iSN2EoyjFvjkqcS5GXRGmJwIfRDG6R7KpQEpJpPUhNHOMkTM/T6yjpM74/W+6fa9W6VOvPX3A35NYSEOyxK+qijmqPiOl2/DWTzpoRthYRh0+4ZUSRwcoA5d2/rEnbPMPEP5zMzxTZ7iYTZeVAJMDTcZdfazcM/mfiTI6TDN94vNwG2tgJFr3hrt1Gig0zaMsuHazVXdCfNg52U6GJFoRepOM2QbnKTR2EdHKfEsdj2iNGpEoSDzD7vjpbtGtzW33Tr7Rpchpw6u6vHq2xDbHMyoJnHRjnVtTSQw32y83uoTyJ2pk2DGlVQfoguX4cqEaUPX6GliRomzS6RRk0koGkjMPhAUJVfHA+HrmbhH4Xt+8hFFBiOQe4Pd8N7pzcxbAdsIrG7MIongvZJdeDdHOL+RBuRkZUiA2YSAb8NYze4ufsDWLhU9jsUJK6hepQU/SKzwfq/3BJsPRBOksiVkPbFuGS01bFMnanYIohzkqVIVJLYpmWKddtV6css7yTnrTredeLzJ5uAr8oFSy/SMJxat6j7iXUr0ppkqYnMXliTCWSaE1GTGTtuJWDq5hwIMctJxVrLOE33stL9bEny3IWWPULn1qKX6qnEU7PE4Dk5yxPa6DwUApk5H6rD7oPSGUI/d2SdNQLX2bigE5ojJJaXbYYOSSBicATpBJnVaU0jhpghrzI9HB9N3jkawQxbvSW2q29Jnen+/PvOJKRitZ9nC4U7WKum4pupvxqPSPoaNTVuOj6f8Bo+25Ta5sAe7vUxeTCTpqa8Fr3bvD/F0vcAK6CaXMednbGuptMwC30pG2GUxc2xFyrxzHN5rTMfLGsZdoATbIp4eFwWOJNycw/3gQ/vqmp83jLjFLiHhJQUy4zp1yUZs2lj4fXu09xNlJM0DrZlSw020Mf3Zp1rR72h3TvhrmDwukjgbfOMPPoXw8MYOxlF1D3f0wFGpDoeh5T+o5O60SQUb1QPgY0d2rCZR2ETxh6N33bRMsNUlZt+1gRCGd2ZzliUfvfiV2rhHC7r0Ta6Ih6vkBed7djhiMFuz12J/Pt49H2YwdRdYm2g+k0iGNXkMFXf3zMwdUrbx9Xoo5Wtt48yZci02VHpeOeNsYNUyhpxhmd5d19r+wpOowlt4GJFQPcnXY1De7DS+htNcMndIOCUImR+y5n43cwfX7SCkLWQ3jie89e93e7q3hTy4ELF+8B48mORlSyqYrp8F6EJVjcZvCfss1jW3f9ynQvCaoxOBU98kb5JJOd+hNYWjlBgf0E1+n/COnNj01iYn7zi3eHqsosmomom1EM7Com3X9prSEEQkCxlU4+fSEFLCuCPEJM33jRj7ZAfGkKt0Tli6QaNoNE/UVracWoFEOLv63XZmRFWb4ludN9O2vPF61+bMRErnWdtGxjSeNkkk39IROV5TjbUyqBMlx7o4EY6fZCZq7+NeZNXOlyPexycK6Sv6mBaeEol6x96wMNmg+9mw2CaOUl+Run5ET8i12TZ4uUYIDNgB6ffO1k+oud+Ga5q6cWYIDnuwyw5pGGT9I2u7LZlRQXGHm0a69hIv7iEzZA0LhgyoT9UxHHv6qOcUg5Pc7Hh0WTZbor9ttmcnw6uIaHc3VOpTnmlhyrjYRC1t7zNVeiWVK2qhWRG5xnvriGJKCbUGu+v5eTuPo63OZJYoUR+iKTfMs3aAKPROwiNm97PDbLUsVJgxDva+hNLmuksZ+hC5XXjuuM0g6OzuQl046CbcEAjdPfCOkFpi7TDceUS5Hrdks+XW4n6tI1vNSEJR4pSqnWsyPvdqLFo9vHN3fUz0Kgk3JnFVo7IPc7kTFAdl+tnneRycLyShotAjpgpGdztzexIqRKNKrql1UhqVDUIh9NAz0cEajW/3KY17Y5CRmEZbrnkUEsyc9zl88ymDwnckKRnlJUrhG7wbNDjSuGGzjom7R9P0P//58ulludp5u6D52yus5Rf0/2c/5L/+5v5+Sfu8mQkc/8tT1pe/V+Ffn15qLwEKvN5FNGkXvf+U/4ebiB8XFj/+8SaimV7/N8JyVTy279dSrRMt/+vuxd24C81yx/e8DfrTRcb7ZfzirbdL9uXGBWj0dmcHFEGXS7uX3/43dKCSPmgoAAA= -->
