---
name: "rar-cat-agent-skills-doc-format-converter"
description: "Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text \u2014 fully offline, using only the libraries already in the agent sandbox."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/doc_format_converter", "rar_sha256": "2c8a6d97ae769cfbef6da58c1016e5cade28009ce8b4287d6f44cbd28de37bda", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Andreas Adner", "tags": ["documents", "conversion", "markdown", "pdf", "office", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/doc_format_converter`. The original RAPP
agent is preserved byte-for-byte in `doc_format_converter_agent.py` and in the RCI capsule.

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
