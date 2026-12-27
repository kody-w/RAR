---
name: "rar-cat-agent-skills-cowork-plugin-engineer"
description: "Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_plugin_engineer", "rar_sha256": "5de6abc7e24a624db6d46580f6df8f1b43ba11bd65cd5b8511d1f53216cee979", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Srinivas Varukala", "tags": ["cowork", "plugins", "skills", "mcp", "oauth", "validation", "evaluations", "developer_tools"]}
---

Copilot Cowork Plugin Engineer — Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-plugin-engineer/
  Upstream author: Srinivas Varukala
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cowork_plugin_engineer_agent.py` and embedded as the fenced Python below (sha256 5de6abc7e24a624d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cowork_plugin_engineer_agent.py` first:

```bash
python3 cowork_plugin_engineer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cowork_plugin_engineer_agent.py   # or on stdin
python3 cowork_plugin_engineer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/cowork_plugin_engineer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cowork_plugin_engineer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/cowork_plugin_engineer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Cowork Plugin Engineer — Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-plugin-engineer/
  Upstream author: Srinivas Varukala
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/cowork_plugin_engineer',
    "version": '3.1.1',
    "display_name": 'Copilot Cowork Plugin Engineer',
    "description": 'Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails.',
    "author": 'Srinivas Varukala',
    "tags": ['cowork', 'plugins', 'skills', 'mcp', 'oauth', 'validation', 'evaluations', 'developer_tools'],
    "category": 'integrations',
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
        "upstream_slug": 'cowork-plugin-engineer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/cowork-plugin-engineer/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd0ff4d81d8397551',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.375, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:validation', 'word:validate'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CoworkPluginEngineer(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CoworkPluginEngineer'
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
    print(CoworkPluginEngineer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
