---
name: "rar-aibast-library-fraud-detection-alert"
description: "Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fraud_detection_alert", "rar_sha256": "4bd0f42a9ec37606c684b3a3bfe8dfc8e68a58b72329fca93152517f9f259880", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["fraud", "detection", "alerts", "transactions", "investigation", "financial_services"]}
---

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
