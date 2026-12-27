---
name: "rar-cat-agent-skills-workshop-pack-builder"
description: "Turn your decks, documents and URLs into a ready-to-run workshop on any topic: agenda, slide deck, facilitator guide and participant workbook, all grounded in your sources."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/workshop_pack_builder", "rar_sha256": "49ae27f02a0bd40028de89bfdeba8d338c217dd88baf19522b884b14def38b81", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Manuela Pichler", "tags": ["workshop", "training", "facilitation", "learning_design", "slide_deck", "exercises", "branding"]}
---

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
