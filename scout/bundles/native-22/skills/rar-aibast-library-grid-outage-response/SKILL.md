---
name: "rar-aibast-library-grid-outage-response"
description: "Coordinate outage detection, crew dispatch and customer communication to restore power faster, protect vulnerable customers, and defend regulatory reliability performance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/grid_outage_response", "rar_sha256": "a51b3fd526875daa1138a2e5e288bb75a09dfbbf54c795acbc16cbe3b34fd70e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["energy", "utilities", "outage", "saidi", "saifi", "field_service", "reliability"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/grid_outage_response`. The original RAPP
agent is preserved byte-for-byte in `grid_outage_response_agent.py` and in the RCI capsule.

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
