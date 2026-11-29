---
name: "rar-aibast-library-fraud-detection-alert"
description: "Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fraud_detection_alert", "rar_sha256": "4bd0f42a9ec37606c684b3a3bfe8dfc8e68a58b72329fca93152517f9f259880", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["fraud", "detection", "alerts", "transactions", "investigation", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/fraud_detection_alert`. The original RAPP
agent is preserved byte-for-byte in `fraud_detection_alert_agent.py` and in the RCI capsule.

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

Fraud Detection and Alert Agent — Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/fraud_detection_alert_stack/fraud_detection_alert_agent.py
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fraud_detection_alert_agent.py` and embedded as the fenced Python below (sha256 4bd0f42a9ec37606…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fraud_detection_alert_agent.py` first:

```bash
python3 fraud_detection_alert_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fraud_detection_alert_agent.py   # or on stdin
python3 fraud_detection_alert_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/fraud_detection_alert_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fraud_detection_alert_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/fraud_detection_alert/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Fraud Detection and Alert Agent — Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/fraud_detection_alert_stack/fraud_detection_alert_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/fraud_detection_alert',
    "version": '3.0.0',
    "display_name": 'Fraud Detection and Alert Agent',
    "description": 'Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention.',
    "author": 'AIBAST',
    "tags": ['fraud', 'detection', 'alerts', 'transactions', 'investigation', 'financial_services'],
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
        "upstream_slug": 'fraud-detection-alert',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/fraud_detection_alert_stack/fraud_detection_alert_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '9a6eb5bad9a0b897',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/fraud_detection_alert_stack/fraud_detection_alert_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class FraudDetectionAlert(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FraudDetectionAlert'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(FraudDetectionAlert().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
