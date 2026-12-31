---
name: "rar-cat-agent-skills-template-based-document-generation"
description: "Points to \"Template-Based Document Generation\" in \"CAT Agent Skills\" and doesn't do it itself: Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/template_based_document_generation", "rar_sha256": "03883a3b5745f1b49e5799b20a0b9225d9456df54f770cd3f589b61fad070b46", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "5.8.2", "author": "sgshaji", "tags": ["word", "docx", "templates", "documents", "automation", "python"]}
---

Template-Based Document Generation — Points to "Template-Based Document Generation" in "CAT Agent Skills" and doesn't do it itself: Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/template-based-document-generation/
  Upstream author: sgshaji
  Upstream version: 3.8.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `template_based_document_generation_agent.py` and embedded as the fenced Python below (sha256 03883a3b5745f1b4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `template_based_document_generation_agent.py` first:

```bash
python3 template_based_document_generation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 template_based_document_generation_agent.py   # or on stdin
python3 template_based_document_generation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/template_based_document_generation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/template_based_document_generation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/template_based_document_generation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Template-Based Document Generation — Points to "Template-Based Document Generation" in "CAT Agent Skills" and doesn't do it itself: Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/template-based-document-generation/
  Upstream author: sgshaji
  Upstream version: 3.8.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/template_based_document_generation',
    "version": '5.8.2',
    "display_name": 'Template-Based Document Generation',
    "description": 'Points to "Template-Based Document Generation" in "CAT Agent Skills" and doesn\'t do it itself: Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review.',
    "author": 'sgshaji',
    "tags": ['word', 'docx', 'templates', 'documents', 'automation', 'python'],
    "category": 'devtools',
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
        "upstream_slug": 'template-based-document-generation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/template-based-document-generation/',
        "upstream_version": '3.8.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c5ddb66ebbff4d18',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.625, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'tag:word', 'word:document'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class TemplateBasedDocumentGeneration(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'TemplateBasedDocumentGeneration'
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
    print(TemplateBasedDocumentGeneration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
