---
name: "rar-cat-agent-skills-pptx-template-applier"
description: "Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pptx_template_applier", "rar_sha256": "63c99789634297ffacc4e1d09a3b0e9078c2f9052ecd6ffcdd5cb31b2b222dee", "source_kind": "rar-agent", "source_commit": "060b4f6fb65a5f7efa0ea8ab78b05bb9c6f6cabf", "version": "3.0.0", "author": "Manuela Pichler", "tags": ["powerpoint", "branding", "template", "slides", "design", "rebrand", "visual_qa"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/pptx_template_applier`. The original RAPP
agent is preserved byte-for-byte in `pptx_template_applier_agent.py` and in the RCI capsule.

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

PowerPoint Template Applier — Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#pptx-template-applier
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pptx_template_applier_agent.py` and embedded as the fenced Python below (sha256 63c99789634297ff…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pptx_template_applier_agent.py` first:

```bash
python3 pptx_template_applier_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pptx_template_applier_agent.py   # or on stdin
python3 pptx_template_applier_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pptx_template_applier_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pptx_template_applier_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pptx_template_applier/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
PowerPoint Template Applier — Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#pptx-template-applier
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pptx_template_applier',
    "version": '3.0.0',
    "display_name": 'PowerPoint Template Applier',
    "description": 'Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file.',
    "author": 'Manuela Pichler',
    "tags": ['powerpoint', 'branding', 'template', 'slides', 'design', 'rebrand', 'visual_qa'],
    "category": 'productivity',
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
        "upstream_slug": 'pptx-template-applier',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#pptx-template-applier',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '6798282c11512fe1',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.625, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint', 'tag:slides', 'word:deck'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PptxTemplateApplier(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PptxTemplateApplier'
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
    print(PptxTemplateApplier().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
