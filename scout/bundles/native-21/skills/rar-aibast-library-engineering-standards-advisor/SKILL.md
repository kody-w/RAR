---
name: "rar-aibast-library-engineering-standards-advisor"
description: "Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/engineering_standards_advisor", "rar_sha256": "168ad6aa8e94fcfd6eddce8b31ac3efdce9366aaa64f4a7890b3bc61b88c3a55", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["energy", "utilities", "engineering_standards", "distribution_design", "knowledge_management", "field_operations"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/engineering_standards_advisor`. The original RAPP
agent is preserved byte-for-byte in `engineering_standards_advisor_agent.py` and in the RCI capsule.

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

Engineering Standards Agent — Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engineering_standards_advisor_agent.py` and embedded as the fenced Python below (sha256 168ad6aa8e94fcfd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engineering_standards_advisor_agent.py` first:

```bash
python3 engineering_standards_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 engineering_standards_advisor_agent.py   # or on stdin
python3 engineering_standards_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/engineering_standards_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/engineering_standards_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/engineering_standards_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Engineering Standards Agent — Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/engineering_standards_advisor',
    "version": '3.0.0',
    "display_name": 'Engineering Standards Agent',
    "description": 'Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.',
    "author": 'AIBAST',
    "tags": ['energy', 'utilities', 'engineering_standards', 'distribution_design', 'knowledge_management', 'field_operations'],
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
        "upstream_slug": 'engineering-standards-advisor',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '8d68eee5e213a614',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EngineeringStandardsAdvisor(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EngineeringStandardsAdvisor'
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
    print(EngineeringStandardsAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
