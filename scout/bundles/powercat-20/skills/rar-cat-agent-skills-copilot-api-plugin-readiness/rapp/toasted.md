---
name: "rar-cat-agent-skills-copilot-api-plugin-readiness"
description: "Points to \"Copilot API Plugin Readiness\" in \"CAT Agent Skills\" and doesn't do it itself: Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_api_plugin_readiness", "rar_sha256": "3dfb9ee44e926478eddfe22e3214b89d353b75406b7a143922aa070b8b7e51dc", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Elliot Margot", "tags": ["api_plugin", "openapi", "declarative_agent", "microsoft_365_copilot", "actions", "authentication", "schema"]}
---

Copilot API Plugin Readiness — Points to "Copilot API Plugin Readiness" in "CAT Agent Skills" and doesn't do it itself: Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_api_plugin_readiness_agent.py` and embedded as the fenced Python below (sha256 3dfb9ee44e926478…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_api_plugin_readiness_agent.py` first:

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
Copilot API Plugin Readiness — Points to "Copilot API Plugin Readiness" in "CAT Agent Skills" and doesn't do it itself: Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Copilot API Plugin Readiness',
    "description": 'Points to "Copilot API Plugin Readiness" in "CAT Agent Skills" and doesn\'t do it itself: Check an OpenAPI description and API plugin manifest against the constraints Microsoft documents for Microsoft 365 Copilot declarative agent actions: operation IDs that can never bind, unsupported schema shapes, supported authentication, confirmations and card actions. Ships a Python checker and returns a per-check verdict with the fix.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
