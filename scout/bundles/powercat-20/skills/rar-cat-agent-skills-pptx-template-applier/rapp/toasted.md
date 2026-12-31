---
name: "rar-cat-agent-skills-pptx-template-applier"
description: "Points to \"PowerPoint Template Applier\" in \"CAT Agent Skills\" and doesn't do it itself: Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pptx_template_applier", "rar_sha256": "aa28dab7a6a8dc908defcd7c448f78271de8d5306dd45802b7c47725a4240cc7", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Manuela Pichler", "tags": ["powerpoint", "branding", "template", "slides", "design", "rebrand", "visual_qa"]}
---

PowerPoint Template Applier — Points to "PowerPoint Template Applier" in "CAT Agent Skills" and doesn't do it itself: Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pptx_template_applier_agent.py` and embedded as the fenced Python below (sha256 aa28dab7a6a8dc90…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pptx_template_applier_agent.py` first:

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
PowerPoint Template Applier — Points to "PowerPoint Template Applier" in "CAT Agent Skills" and doesn't do it itself: Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'PowerPoint Template Applier',
    "description": 'Points to "PowerPoint Template Applier" in "CAT Agent Skills" and doesn\'t do it itself: Move an existing deck onto your brand template: every slide mapped to the right layout, theme colors and fonts applied, content and notes kept intact, and a visual check before you get the file.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
