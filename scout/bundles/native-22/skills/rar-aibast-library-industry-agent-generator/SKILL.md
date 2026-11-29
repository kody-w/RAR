---
name: "rar-aibast-library-industry-agent-generator"
description: "Generates a complete, constitution-compliant AIBAST industry solution agent from a one-pager brief, with its locked demo cases."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/industry_agent_generator", "rar_sha256": "42c39fbcfe30ee75bb2d22b38aebcd038f0b11ea9b6a336e8a3ab80e1a7660e3", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["meta", "generator", "scaffolding", "constitution", "agent_authoring"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/industry_agent_generator`. The original RAPP
agent is preserved byte-for-byte in `industry_agent_generator_agent.py` and in the RCI capsule.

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
