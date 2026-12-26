---
name: "rar-cat-agent-skills-copilot-api-plugin-readiness"
description: "Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_api_plugin_readiness", "rar_sha256": "650658a15afdef914d5797059f2aecca121060498b049f6ab3dc8b6b031beac1", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Elliot Margot", "tags": ["api_plugin", "openapi", "declarative_agent", "microsoft_365_copilot", "actions", "authentication", "schema"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_api_plugin_readiness`. The original RAPP
agent is preserved byte-for-byte in `copilot_api_plugin_readiness_agent.py` and in the RCI capsule.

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
