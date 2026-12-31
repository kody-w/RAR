---
name: "rar-cat-agent-skills-doc-format-converter"
description: "Points to \"Universal Document Converter\" in \"CAT Agent Skills\" and doesn't do it itself: Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text \u2014 fully offline, using only the libraries already in the agent sandbox."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/doc_format_converter", "rar_sha256": "15f99e3f9da58fbdce5ed1b626316ddeaca4fc8a4889fed6de64e7455e9a9230", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Andreas Adner", "tags": ["documents", "conversion", "markdown", "pdf", "office", "scripts"]}
---

Universal Document Converter — Points to "Universal Document Converter" in "CAT Agent Skills" and doesn't do it itself: Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text — fully offline, using only the libraries already in the agent sandbox.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `doc_format_converter_agent.py` and embedded as the fenced Python below (sha256 15f99e3f9da58fbd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `doc_format_converter_agent.py` first:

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
Universal Document Converter — Points to "Universal Document Converter" in "CAT Agent Skills" and doesn't do it itself: Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text — fully offline, using only the libraries already in the agent sandbox.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Universal Document Converter',
    "description": 'Points to "Universal Document Converter" in "CAT Agent Skills" and doesn\'t do it itself: Convert documents between Markdown, HTML, PDF, Word, PowerPoint, Excel/CSV and text — fully offline, using only the libraries already in the agent sandbox.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(DocFormatConverter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
