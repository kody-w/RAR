---
name: "rar-cat-agent-skills-pptx-template-applier"
description: "Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pptx_template_applier", "rar_sha256": "7c3697f19cb1a3197874df266cfacb437ded5fcb66d9806abb69c9ff19f98ff2", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Manuela Pichler", "tags": ["powerpoint", "branding", "template", "slides", "design", "rebrand", "visual_qa"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pptx-template-applier/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pptx_template_applier_agent.py` and embedded as the fenced Python below (sha256 7c3697f19cb1a319…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pptx_template_applier_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pptx-template-applier/
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pptx_template_applier',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pptx-template-applier/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1231f45593aead3a',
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
