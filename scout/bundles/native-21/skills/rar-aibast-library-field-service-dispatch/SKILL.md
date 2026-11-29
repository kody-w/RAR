---
name: "rar-aibast-library-field-service-dispatch"
description: "Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/field_service_dispatch", "rar_sha256": "1feab4b29e5847490c557846095bb0ac107ee64c3058cd089090992a0c81b1cd", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["field_service", "dispatch", "routing", "technicians", "emergency", "energy"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/field_service_dispatch`. The original RAPP
agent is preserved byte-for-byte in `field_service_dispatch_agent.py` and in the RCI capsule.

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

Field Service Dispatch Agent — Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `field_service_dispatch_agent.py` and embedded as the fenced Python below (sha256 1feab4b29e584749…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `field_service_dispatch_agent.py` first:

```bash
python3 field_service_dispatch_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 field_service_dispatch_agent.py   # or on stdin
python3 field_service_dispatch_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/field_service_dispatch_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/field_service_dispatch_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/field_service_dispatch/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Field Service Dispatch Agent — Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/field_service_dispatch',
    "version": '3.2.0',
    "display_name": 'Field Service Dispatch Agent',
    "description": "Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…",
    "author": 'AIBAST',
    "tags": ['field_service', 'dispatch', 'routing', 'technicians', 'emergency', 'energy'],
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
        "upstream_slug": 'field-service-dispatch',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2b7c977dcb2573f4',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FieldServiceDispatch(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FieldServiceDispatch'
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
    print(FieldServiceDispatch().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
