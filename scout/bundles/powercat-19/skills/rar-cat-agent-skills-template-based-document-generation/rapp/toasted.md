---
name: "rar-cat-agent-skills-template-based-document-generation"
description: "Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/template_based_document_generation", "rar_sha256": "f30c4c31c0fcff620c787b2b154aed9a0490182d48520c6c31a462e02ea3ebf5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "5.8.1", "author": "sgshaji", "tags": ["word", "docx", "templates", "documents", "automation", "python"]}
---

Template-Based Document Generation — Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `template_based_document_generation_agent.py` and embedded as the fenced Python below (sha256 f30c4c31c0fcff62…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `template_based_document_generation_agent.py` first:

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
Template-Based Document Generation — Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '5.8.1',
    "display_name": 'Template-Based Document Generation',
    "description": 'Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(TemplateBasedDocumentGeneration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
