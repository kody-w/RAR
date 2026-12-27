---
name: "rar-aibast-library-workshop"
description: "Discovers any packaged AIBAST solution, hot-loads and tests its business agent, prepares its Copilot Studio Draft, and validates the real Preview evidence."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/workshop", "rar_sha256": "15b4728a6b729dbd5fe1dedcb4736729f638d7218b6323983d606663b0ee1126", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["workshop", "personless_harness", "brainstem", "copilot_studio", "generic"]}
---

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
