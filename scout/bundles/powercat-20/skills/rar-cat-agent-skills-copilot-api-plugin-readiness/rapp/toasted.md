---
name: "rar-cat-agent-skills-copilot-api-plugin-readiness"
description: "Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_api_plugin_readiness", "rar_sha256": "650658a15afdef914d5797059f2aecca121060498b049f6ab3dc8b6b031beac1", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Elliot Margot", "tags": ["api_plugin", "openapi", "declarative_agent", "microsoft_365_copilot", "actions", "authentication", "schema"]}
---

Copilot API Plugin Readiness — Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-api-plugin-readiness/
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_api_plugin_readiness_agent.py` and embedded as the fenced Python below (sha256 650658a15afdef91…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_api_plugin_readiness_agent.py` first:

```bash
python3 copilot_api_plugin_readiness_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_api_plugin_readiness_agent.py   # or on stdin
python3 copilot_api_plugin_readiness_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_api_plugin_readiness_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_api_plugin_readiness_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_api_plugin_readiness/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot API Plugin Readiness — Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-api-plugin-readiness/
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_api_plugin_readiness',
    "version": '3.0.1',
    "display_name": 'Copilot API Plugin Readiness',
    "description": 'Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix.',
    "author": 'Elliot Margot',
    "tags": ['api_plugin', 'openapi', 'declarative_agent', 'microsoft_365_copilot', 'actions', 'authentication', 'schema'],
    "category": 'general',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'copilot-api-plugin-readiness',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-api-plugin-readiness/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '30f69cc8f0081629',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.667, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CopilotApiPluginReadiness(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotApiPluginReadiness'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(CopilotApiPluginReadiness().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
