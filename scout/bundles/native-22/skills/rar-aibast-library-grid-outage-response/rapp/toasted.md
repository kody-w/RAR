---
name: "rar-aibast-library-grid-outage-response"
description: "Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/grid_outage_response", "rar_sha256": "a51b3fd526875daa1138a2e5e288bb75a09dfbbf54c795acbc16cbe3b34fd70e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["energy", "utilities", "outage", "saidi", "saifi", "field_service", "reliability"]}
---

Grid Outage Response Agent — Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_outage_response_stack/grid_outage_response_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `grid_outage_response_agent.py` and embedded as the fenced Python below (sha256 a51b3fd526875daa…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `grid_outage_response_agent.py` first:

```bash
python3 grid_outage_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 grid_outage_response_agent.py   # or on stdin
python3 grid_outage_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/grid_outage_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/grid_outage_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/grid_outage_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Grid Outage Response Agent — Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_outage_response_stack/grid_outage_response_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/grid_outage_response',
    "version": '3.0.0',
    "display_name": 'Grid Outage Response Agent',
    "description": 'Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance.',
    "author": 'AIBAST',
    "tags": ['energy', 'utilities', 'outage', 'saidi', 'saifi', 'field_service', 'reliability'],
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
        "upstream_slug": 'grid-outage-response',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_outage_response_stack/grid_outage_response_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'be87a549ac09840c',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/grid_outage_response_stack/grid_outage_response_agent.py'},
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


class GridOutageResponse(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GridOutageResponse'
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
    print(GridOutageResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
