---
name: "rar-cat-agent-skills-template-based-document-generation"
description: "Populate an existing Word template from supplied data while preserving branding, repeating table rows, and reporting missing values and changes for review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/template_based_document_generation", "rar_sha256": "9b59a07ed7400e0600cafa8841edca99719bc5a37b30c5ed535f4ddc81c8567d", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "5.8.0", "author": "sgshaji", "tags": ["word", "docx", "templates", "documents", "automation", "python"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#template-based-document-generation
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `template_based_document_generation_agent.py` and embedded as the fenced Python below (sha256 9b59a07ed7400e06…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `template_based_document_generation_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#template-based-document-generation
  Upstream author: sgshaji
  Upstream version: 3.8.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/template_based_document_generation',
    "version": '5.8.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#template-based-document-generation',
        "upstream_version": '3.8.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'bab9b65da5bfa1fe',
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
