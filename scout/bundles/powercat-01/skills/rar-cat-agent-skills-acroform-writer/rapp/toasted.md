---
name: "rar-cat-agent-skills-acroform-writer"
description: "Fill an existing AcroForm PDF's real form fields from supplied data and flatten the result into a finished, non-editable PDF"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/acroform_writer", "rar_sha256": "0c3e422a12fd7c24d55ba41fe5014df696810093609dac0384f10ba54317d762", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Sandeep Angara", "tags": ["acroform", "pdf", "forms", "python", "documents"]}
---

AcroForm Writer — Fill an existing AcroForm PDF's real form fields from supplied data and flatten the result into a finished, non-editable PDF

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/acroform-writer/
  Upstream author: Sandeep Angara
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `acroform_writer_agent.py` and embedded as the fenced Python below (sha256 0c3e422a12fd7c24…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `acroform_writer_agent.py` first:

```bash
python3 acroform_writer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 acroform_writer_agent.py   # or on stdin
python3 acroform_writer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/acroform_writer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/acroform_writer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/acroform_writer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
AcroForm Writer — Fill an existing AcroForm PDF's real form fields from supplied data and flatten the result into a finished, non-editable PDF

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/acroform-writer/
  Upstream author: Sandeep Angara
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/acroform_writer',
    "version": '3.0.3',
    "display_name": 'AcroForm Writer',
    "description": "Fill an existing AcroForm PDF's real form fields from supplied data and flatten the result into a finished, non-editable PDF",
    "author": 'Sandeep Angara',
    "tags": ['acroform', 'pdf', 'forms', 'python', 'documents'],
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
        "upstream_slug": 'acroform-writer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/acroform-writer/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f66e4cec303f1aa0',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class AcroformWriter(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AcroformWriter'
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
    print(AcroformWriter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
