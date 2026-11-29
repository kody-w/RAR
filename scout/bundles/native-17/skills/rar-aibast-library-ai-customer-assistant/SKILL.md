---
name: "rar-aibast-library-ai-customer-assistant"
description: "Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ai_customer_assistant", "rar_sha256": "20044a481c2d0aa5a644d574a23bb01666a54f4cf547b947f5253710ab585d67", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["customer_service", "support", "knowledge_base", "escalation", "satisfaction"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/ai_customer_assistant`. The original RAPP
agent is preserved byte-for-byte in `ai_customer_assistant_agent.py` and in the RCI capsule.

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
