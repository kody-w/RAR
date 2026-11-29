---
name: "rar-aibast-library-workshop"
description: "Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/workshop", "rar_sha256": "15b4728a6b729dbd5fe1dedcb4736729f638d7218b6323983d606663b0ee1126", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["workshop", "personless_harness", "brainstem", "copilot_studio", "generic"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/workshop`. The original RAPP
agent is preserved byte-for-byte in `workshop_agent.py` and in the RCI capsule.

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

AIBAST Workshop Engine — Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/workshop_agent.py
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `workshop_agent.py` and embedded as the fenced Python below (sha256 15b4728a6b729dbd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `workshop_agent.py` first:

```bash
python3 workshop_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 workshop_agent.py   # or on stdin
python3 workshop_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/workshop_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/workshop_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/workshop/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
AIBAST Workshop Engine — Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/workshop_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/workshop',
    "version": '3.0.0',
    "display_name": 'AIBAST Workshop Engine',
    "description": 'Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence.',
    "author": 'AIBAST',
    "tags": ['workshop', 'personless_harness', 'brainstem', 'copilot_studio', 'generic'],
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
        "upstream_slug": 'workshop',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/templates/workshop_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'ed78e6e6fd8a8e75',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/templates/workshop_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class Workshop(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'Workshop'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(Workshop().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
