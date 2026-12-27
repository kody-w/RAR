---
name: "rar-aibast-library-ai-customer-assistant"
description: "Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ai_customer_assistant", "rar_sha256": "20044a481c2d0aa5a644d574a23bb01666a54f4cf547b947f5253710ab585d67", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["customer_service", "support", "knowledge_base", "escalation", "satisfaction"]}
---

Customer Escalations Agent — Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "environment": {
      "description": "Optional. Where it happens, and where it does not.",
      "type": "string"
    },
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
      "description": "The symptom \u2014 what was observed, not what you think caused it.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_customer_assistant_agent.py` and embedded as the fenced Python below (sha256 20044a481c2d0aa5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_customer_assistant_agent.py` first:

```bash
python3 ai_customer_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ai_customer_assistant_agent.py   # or on stdin
python3 ai_customer_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/ai_customer_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ai_customer_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/ai_customer_assistant/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Customer Escalations Agent — Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/ai_customer_assistant',
    "version": '3.1.0',
    "display_name": 'Customer Escalations Agent',
    "description": 'Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates.',
    "author": 'AIBAST',
    "tags": ['customer_service', 'support', 'knowledge_base', 'escalation', 'satisfaction'],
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
        "upstream_slug": 'ai-customer-assistant',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4858bd5fafa5141e',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py'},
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
_SPEC = {'archetype': 'diagnose', 'checks': ['The symptom is recorded separately from any theory about it.', 'A reliable reproduction exists.', 'Causation was demonstrated by toggling it, not inferred from correlation.', 'A regression check now covers the failure.'], 'confidence': 0.667, 'deliverable': 'A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'environment': 'Optional. Where it happens, and where it does not.', 'subject': 'The symptom — what was observed, not what you think caused it.'}, 'refined_by': 'rules', 'signals': ['tag:support'], 'steps': ['Separate the symptom from the theory. Write down only what was observed, with timestamps.', 'Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.', 'Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.', 'Bisect that gap, changing one variable at a time.', 'Confirm the cause by making the failure appear and disappear on demand.', 'Fix the cause, then add the check that would have caught it — otherwise it returns under a different symptom.'], 'subject_label': 'symptom to diagnose', 'verb': 'Diagnose'}


class AiCustomerAssistant(BasicAgent):
    """Diagnose agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AiCustomerAssistant'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'environment': {'description': 'Optional. Where it happens, and where it does not.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The symptom — what was observed, not what you think caused it.', 'type': 'string'}},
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
    print(AiCustomerAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
