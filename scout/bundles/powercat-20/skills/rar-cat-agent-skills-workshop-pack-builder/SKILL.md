---
name: "rar-cat-agent-skills-workshop-pack-builder"
description: "Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/workshop_pack_builder", "rar_sha256": "49ae27f02a0bd40028de89bfdeba8d338c217dd88baf19522b884b14def38b81", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Manuela Pichler", "tags": ["workshop", "training", "facilitation", "learning_design", "slide_deck", "exercises", "branding"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/workshop-pack-builder/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `workshop_pack_builder_agent.py` and embedded as the fenced Python below (sha256 49ae27f02a0bd400…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `workshop_pack_builder_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/workshop-pack-builder/
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/workshop_pack_builder',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/workshop-pack-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '5a8724fd295873f3',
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
