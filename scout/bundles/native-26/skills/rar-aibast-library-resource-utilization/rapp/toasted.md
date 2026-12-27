---
name: "rar-aibast-library-resource-utilization"
description: "Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/resource_utilization", "rar_sha256": "8c63b8f0c99102ca425666d25738122e767ba59098598e666dc7225ba0b9e055", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["utilization", "staffing", "capacity", "bench", "professional_services"]}
---

Resource Utilization Agent — Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/resource_utilization_stack/resource_utilization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `resource_utilization_agent.py` and embedded as the fenced Python below (sha256 8c63b8f0c99102ca…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `resource_utilization_agent.py` first:

```bash
python3 resource_utilization_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 resource_utilization_agent.py   # or on stdin
python3 resource_utilization_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/resource_utilization_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/resource_utilization_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/resource_utilization/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Resource Utilization Agent — Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/resource_utilization_stack/resource_utilization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/resource_utilization',
    "version": '3.1.0',
    "display_name": 'Resource Utilization Agent',
    "description": 'Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.',
    "author": 'AIBAST',
    "tags": ['utilization', 'staffing', 'capacity', 'bench', 'professional_services'],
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
        "upstream_slug": 'resource-utilization',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/resource_utilization_stack/resource_utilization_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '59f194d67c5839df',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/professional_services_stacks/resource_utilization_stack/resource_utilization_agent.py'},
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


class ResourceUtilization(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ResourceUtilization'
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
    print(ResourceUtilization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
