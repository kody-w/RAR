---
name: "rar-cat-agent-skills-template-based-document-generation"
description: "Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/template_based_document_generation", "rar_sha256": "f30c4c31c0fcff620c787b2b154aed9a0490182d48520c6c31a462e02ea3ebf5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "5.8.1", "author": "sgshaji", "tags": ["word", "docx", "templates", "documents", "automation", "python"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/template_based_document_generation`. The original RAPP
agent is preserved byte-for-byte in `template_based_document_generation_agent.py` and in the RCI capsule.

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
