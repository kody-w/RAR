---
name: "rar-cat-agent-skills-workshop-pack-builder"
description: "Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/workshop_pack_builder", "rar_sha256": "a6c782717cf457449e79df572d7b3a8b735f4a4a7f7559cb0a58ef5d2090205b", "source_kind": "rar-agent", "source_commit": "060b4f6fb65a5f7efa0ea8ab78b05bb9c6f6cabf", "version": "3.0.0", "author": "Manuela Pichler", "tags": ["workshop", "training", "facilitation", "learning_design", "slide_deck", "exercises", "branding"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/workshop_pack_builder`. The original RAPP
agent is preserved byte-for-byte in `workshop_pack_builder_agent.py` and in the RCI capsule.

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

Workshop Pack Builder — Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#workshop-pack-builder
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `workshop_pack_builder_agent.py` and embedded as the fenced Python below (sha256 a6c782717cf45744…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `workshop_pack_builder_agent.py` first:

```bash
python3 workshop_pack_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 workshop_pack_builder_agent.py   # or on stdin
python3 workshop_pack_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/workshop_pack_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/workshop_pack_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/workshop_pack_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Workshop Pack Builder — Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#workshop-pack-builder
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/workshop_pack_builder',
    "version": '3.0.0',
    "display_name": 'Workshop Pack Builder',
    "description": 'Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources.',
    "author": 'Manuela Pichler',
    "tags": ['workshop', 'training', 'facilitation', 'learning_design', 'slide_deck', 'exercises', 'branding'],
    "category": 'general',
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
        "upstream_slug": 'workshop-pack-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#workshop-pack-builder',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '74eac3ff3fce3fe0',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:deck'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WorkshopPackBuilder(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkshopPackBuilder'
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
    print(WorkshopPackBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
