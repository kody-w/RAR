---
name: "rar-cat-agent-skills-cowork-plugin-engineer"
description: "Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_plugin_engineer", "rar_sha256": "5de6abc7e24a624db6d46580f6df8f1b43ba11bd65cd5b8511d1f53216cee979", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Srinivas Varukala", "tags": ["cowork", "plugins", "skills", "mcp", "oauth", "validation", "evaluations", "developer_tools"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/cowork_plugin_engineer`. The original RAPP
agent is preserved byte-for-byte in `cowork_plugin_engineer_agent.py` and in the RCI capsule.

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
