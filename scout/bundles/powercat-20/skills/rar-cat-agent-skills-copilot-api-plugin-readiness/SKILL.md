---
name: "rar-cat-agent-skills-copilot-api-plugin-readiness"
description: "Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_api_plugin_readiness", "rar_sha256": "9174a9a8d42dcf3fd32bd227382c3affa3e86056320bf3957f16a4e9f58a9951", "source_kind": "rar-agent", "source_commit": "060b4f6fb65a5f7efa0ea8ab78b05bb9c6f6cabf", "version": "3.0.0", "author": "Elliot Margot", "tags": ["api_plugin", "openapi", "declarative_agent", "microsoft_365_copilot", "actions", "authentication", "schema"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#copilot-api-plugin-readiness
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_api_plugin_readiness_agent.py` and embedded as the fenced Python below (sha256 9174a9a8d42dcf3f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_api_plugin_readiness_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#copilot-api-plugin-readiness
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_api_plugin_readiness',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#copilot-api-plugin-readiness',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '95d8b7f742bde4ba',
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
