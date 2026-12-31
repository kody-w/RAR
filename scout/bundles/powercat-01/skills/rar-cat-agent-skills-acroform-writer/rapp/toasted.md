---
name: "rar-cat-agent-skills-acroform-writer"
description: "Points to \"AcroForm Writer\" in \"CAT Agent Skills\" and doesn't do it itself: Fill an existing AcroForm PDF's real form fields from supplied data and flatten the result into a finished, non-editable PDF"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/acroform_writer", "rar_sha256": "124a2d644d3c61f6c3b1b21193f1ab8b5b886f979db45f58ab46219dd88476af", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Sandeep Angara", "tags": ["acroform", "pdf", "forms", "python", "documents"]}
---

AcroForm Writer — Points to "AcroForm Writer" in "CAT Agent Skills" and doesn't do it itself: Fill an existing AcroForm PDF's real form fields from supplied data and flatten the result into a finished, non-editable PDF

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `acroform_writer_agent.py` and embedded as the fenced Python below (sha256 124a2d644d3c61f6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `acroform_writer_agent.py` first:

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
AcroForm Writer — Points to "AcroForm Writer" in "CAT Agent Skills" and doesn't do it itself: Fill an existing AcroForm PDF's real form fields from supplied data and flatten the result into a finished, non-editable PDF

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'AcroForm Writer',
    "description": 'Points to "AcroForm Writer" in "CAT Agent Skills" and doesn\'t do it itself: Fill an existing AcroForm PDF\'s real form fields from supplied data and flatten the result into a finished, non-editable PDF',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AcroformWriter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
