---
name: "rar-cat-agent-skills-pptx-template-applier"
description: "Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pptx_template_applier", "rar_sha256": "7c3697f19cb1a3197874df266cfacb437ded5fcb66d9806abb69c9ff19f98ff2", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Manuela Pichler", "tags": ["powerpoint", "branding", "template", "slides", "design", "rebrand", "visual_qa"]}
---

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
