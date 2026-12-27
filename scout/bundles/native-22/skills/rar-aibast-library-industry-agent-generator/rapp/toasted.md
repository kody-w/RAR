---
name: "rar-aibast-library-industry-agent-generator"
description: "Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/industry_agent_generator", "rar_sha256": "42c39fbcfe30ee75bb2d22b38aebcd038f0b11ea9b6a336e8a3ab80e1a7660e3", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["meta", "generator", "scaffolding", "constitution", "agent_authoring"]}
---

Industry Agent Generator — Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/industry_agent_generator_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `industry_agent_generator_agent.py` and embedded as the fenced Python below (sha256 42c39fbcfe30ee75…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `industry_agent_generator_agent.py` first:

```bash
python3 industry_agent_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 industry_agent_generator_agent.py   # or on stdin
python3 industry_agent_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/industry_agent_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/industry_agent_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/industry_agent_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Industry Agent Generator — Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/industry_agent_generator_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/industry_agent_generator',
    "version": '3.0.0',
    "display_name": 'Industry Agent Generator',
    "description": 'Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases.',
    "author": 'AIBAST',
    "tags": ['meta', 'generator', 'scaffolding', 'constitution', 'agent_authoring'],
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
        "upstream_slug": 'industry-agent-generator',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/industry_agent_generator_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '82c7ccbdd4ad4655',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/templates/industry_agent_generator_agent.py'},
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


class IndustryAgentGenerator(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'IndustryAgentGenerator'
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
    print(IndustryAgentGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
