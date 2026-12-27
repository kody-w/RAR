---
name: "rar-cat-agent-skills-doc-format-converter"
description: "Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text \u2014 fully offline, using only the libraries already in the agent sandbox."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/doc_format_converter", "rar_sha256": "2c8a6d97ae769cfbef6da58c1016e5cade28009ce8b4287d6f44cbd28de37bda", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Andreas Adner", "tags": ["documents", "conversion", "markdown", "pdf", "office", "scripts"]}
---

Universal Document Converter — Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text — fully offline, using only the libraries already in the agent sandbox.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/doc-format-converter/
  Upstream author: Andreas Adner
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `doc_format_converter_agent.py` and embedded as the fenced Python below (sha256 2c8a6d97ae769cfb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `doc_format_converter_agent.py` first:

```bash
python3 doc_format_converter_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 doc_format_converter_agent.py   # or on stdin
python3 doc_format_converter_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/doc_format_converter_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/doc_format_converter_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/doc_format_converter/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Universal Document Converter — Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text — fully offline, using only the libraries already in the agent sandbox.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/doc-format-converter/
  Upstream author: Andreas Adner
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/doc_format_converter',
    "version": '3.0.3',
    "display_name": 'Universal Document Converter',
    "description": 'Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text — fully offline, using only the libraries already in the agent sandbox.',
    "author": 'Andreas Adner',
    "tags": ['documents', 'conversion', 'markdown', 'pdf', 'office', 'scripts'],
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
        "upstream_slug": 'doc-format-converter',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/doc-format-converter/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c44996c311b5ad25',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.375, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'word:document'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class DocFormatConverter(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DocFormatConverter'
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
    print(DocFormatConverter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
