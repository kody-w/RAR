---
name: "rar-cat-agent-skills-acroform-writer"
description: "Fill an existing AcroForm PDF's real form fields from supplied data and flatten the result into a finished, non-editable PDF"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/acroform_writer", "rar_sha256": "0c3e422a12fd7c24d55ba41fe5014df696810093609dac0384f10ba54317d762", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Sandeep Angara", "tags": ["acroform", "pdf", "forms", "python", "documents"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/acroform_writer`. The original RAPP
agent is preserved byte-for-byte in `acroform_writer_agent.py` and in the RCI capsule.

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
