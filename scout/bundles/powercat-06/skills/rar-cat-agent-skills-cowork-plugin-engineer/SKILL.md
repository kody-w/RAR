---
name: "rar-cat-agent-skills-cowork-plugin-engineer"
description: "Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_plugin_engineer", "rar_sha256": "373c8520f35831c16ddd52b1c9ab7d127314a108a159699f259b63d400535519", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.1.0", "author": "Srinivas Varukala", "tags": ["cowork", "plugins", "skills", "mcp", "oauth", "validation", "evaluations", "developer_tools"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#cowork-plugin-engineer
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cowork_plugin_engineer_agent.py` and embedded as the fenced Python below (sha256 373c8520f35831c1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cowork_plugin_engineer_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#cowork-plugin-engineer
  Upstream author: Srinivas Varukala
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/cowork_plugin_engineer',
    "version": '3.1.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#cowork-plugin-engineer',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '6c0e2fdb3b133562',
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
